"""Real-time system monitor with database integration"""
import time
import socket
import psutil
import wmi
import mysql.connector
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import sys
import os
import requests
import ctypes

class DatabaseManager:
    def __init__(self, config):
        self.config = config
        self.conn = None
        
    def connect(self):
        try:
            self.conn = mysql.connector.connect(**self.config)
            return True
        except Exception as e:
            print(f"[ERROR] Database connection failed: {e}")
            return False
    
    def log_activity(self, ip, event_type, **kwargs):
        try:
            if not self.conn or not self.conn.is_connected():
                self.connect()
            
            cursor = self.conn.cursor()
            query = """INSERT INTO user_activity 
                       (IPAddress, Timestamp, EventType, ProcessName, FileName, FilePath, 
                        BytesTransferred, DestIP, DestPort, Outcome)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            
            values = (
                ip, datetime.now(), event_type,
                kwargs.get('process_name'), kwargs.get('file_name'),
                kwargs.get('file_path'), kwargs.get('bytes_transferred', 0),
                kwargs.get('dest_ip'), kwargs.get('dest_port'),
                kwargs.get('outcome', 'success')
            )
            
            cursor.execute(query, values)
            self.conn.commit()
            cursor.close()
        except Exception as e:
            print(f"[WARNING] Failed to log activity: {e}")
            self.connect()
    
    def create_alert(self, ip, event_type, severity, description, **kwargs):
        try:
            if not self.conn or not self.conn.is_connected():
                self.connect()
            
            cursor = self.conn.cursor()
            query = """INSERT INTO alert_logs 
                       (IPAddress, Timestamp, EventType, Severity, Description, DeviceName, FileName)
                       VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            
            values = (
                ip, datetime.now(), event_type, severity, description,
                kwargs.get('device_name'), kwargs.get('file_name')
            )
            
            cursor.execute(query, values)
            alert_id = cursor.lastrowid
            self.conn.commit()
            cursor.close()
            
            # Trigger real-time alert via API
            try:
                requests.post('http://localhost:5000/api/trigger_alert', 
                             json={'alert_id': alert_id}, timeout=1)
            except:
                pass
            
            return alert_id
        except Exception as e:
            print(f"[ERROR] Failed to create alert: {e}")
            self.connect()
            return None

class FileAccessMonitor(FileSystemEventHandler):
    def __init__(self, db, ip, restricted_paths):
        self.db = db
        self.ip = ip
        self.restricted_paths = restricted_paths
    
    def on_modified(self, event):
        if not event.is_directory:
            self.check_file_access(event.src_path, 'file_modify')
    
    def on_created(self, event):
        if not event.is_directory:
            self.check_file_access(event.src_path, 'file_create')
    
    def on_deleted(self, event):
        if not event.is_directory:
            self.check_file_access(event.src_path, 'file_delete')
    
    def check_file_access(self, file_path, event_type):
        # Log activity
        self.db.log_activity(self.ip, event_type, 
                            file_path=file_path, 
                            file_name=os.path.basename(file_path))
        
        # Check if restricted
        for restricted in self.restricted_paths:
            if restricted.lower() in file_path.lower():
                self.db.create_alert(
                    self.ip, 'restricted_file_access', 'High',
                    f'Attempted access to restricted file: {file_path}',
                    file_name=os.path.basename(file_path)
                )
                print(f"[ALERT] Restricted file access: {file_path}")
                break

class RealtimeMonitor:
    def __init__(self, db_config):
        self.db = DatabaseManager(db_config)
        self.db.connect()
        self.ip = self.get_local_ip()
        self.wmi_client = wmi.WMI()
        self.previous_devices = set()
        self.restricted_paths = self.load_restricted_paths()
        
    def get_local_ip(self):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "127.0.0.1"
    
    def load_restricted_paths(self):
        try:
            cursor = self.db.conn.cursor()
            cursor.execute("SELECT FilePath FROM restricted_files")
            paths = [row[0] for row in cursor.fetchall()]
            cursor.close()
            return paths
        except:
            return []
    
    def monitor_usb(self, show_popup=True):
        """Monitor USB device connections - only external storage and phones"""
        current_devices = set()
        for device in self.wmi_client.Win32_PnPEntity():
            if device.DeviceID and device.Name:
                name_upper = device.Name.upper()
                # Only detect storage devices and phones
                if any(x in name_upper for x in ['MASS STORAGE', 'DISK DRIVE', 'PHONE', 'ANDROID', 'ONEPLUS', 'SAMSUNG', 'APPLE', 'IPHONE']):
                    # Skip built-in devices
                    skip_keywords = ['MICROSOFT', 'INTEL', 'AMD', 'REALTEK', 'GENERIC', 'HOST CONTROLLER', 
                                   'ROOT HUB', 'COMPOSITE', 'WEBCAM', 'CAMERA', 'MICROPHONE', 'AUDIO', 
                                   'BLUETOOTH', 'KEYBOARD', 'MOUSE', 'INPUT DEVICE']
                    if not any(x in name_upper for x in skip_keywords):
                        current_devices.add((device.DeviceID, device.Name))
        
        new_devices = current_devices - self.previous_devices
        
        for device_id, device_name in new_devices:
            
            # Log activity
            self.db.log_activity(self.ip, 'usb_insert', process_name=device_name)
            
            # Create alert
            self.db.create_alert(
                self.ip, 'usb_connection', 'Medium',
                f'USB device connected: {device_name}',
                device_name=device_name
            )
            
            print(f"[ALERT] USB Connected: {device_name}")
            
            # Show Windows notification only for new connections
            if show_popup:
                try:
                    ctypes.windll.user32.MessageBoxW(0, f"USB Device Connected:\n{device_name}", "Security Alert", 0x30)
                except:
                    pass
        
        self.previous_devices = current_devices
    
    def monitor_network(self):
        """Monitor network connections"""
        connections = psutil.net_connections(kind='inet')
        for conn in connections:
            if conn.status == 'ESTABLISHED' and conn.raddr:
                # Check for foreign IPs
                if not conn.raddr.ip.startswith(('192.168', '10.', '172.')):
                    self.db.log_activity(
                        self.ip, 'network_conn',
                        dest_ip=conn.raddr.ip,
                        dest_port=conn.raddr.port
                    )
    
    def start(self):
        print("="*70)
        print("REAL-TIME INSIDER THREAT MONITOR")
        print("="*70)
        print(f"Your IP: {self.ip}")
        print(f"Database: Connected")
        print(f"Monitoring:")
        print("  - USB device connections")
        print("  - File access (restricted paths)")
        print("  - Network activity")
        print("\nPress Ctrl+C to stop")
        print("="*70)
        
        # Detect already connected devices (no popup)
        print("\n[INFO] Scanning for already connected devices...")
        self.monitor_usb(show_popup=False)
        print(f"[INFO] Found {len(self.previous_devices)} USB devices\n")
        
        # Start file system monitor
        observer = Observer()
        handler = FileAccessMonitor(self.db, self.ip, self.restricted_paths)
        
        # Monitor common directories
        paths_to_monitor = ['C:\\Users', 'C:\\confidential', 'C:\\sensitive']
        for path in paths_to_monitor:
            if os.path.exists(path):
                observer.schedule(handler, path, recursive=True)
        
        observer.start()
        
        try:
            while True:
                self.monitor_usb()
                self.monitor_network()
                time.sleep(2)
        except KeyboardInterrupt:
            observer.stop()
            print("\n[STOPPED] Monitor stopped")
        
        observer.join()

if __name__ == "__main__":
    import sys
    import getpass
    
    if len(sys.argv) > 1:
        mysql_password = sys.argv[1]
    else:
        print("Enter MySQL credentials:")
        mysql_password = getpass.getpass('MySQL root password: ')
    
    db_config = {
        'host': 'localhost',
        'user': 'root',
        'password': mysql_password,
        'database': 'InsiderThreatDB'
    }
    
    monitor = RealtimeMonitor(db_config)
    monitor.start()
