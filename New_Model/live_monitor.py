"""Real-time Windows system log monitor"""
import win32evtlog
import win32evtlogutil
import win32con
import socket
import psutil
import time
import json
import os
from datetime import datetime
import threading

class WindowsLogMonitor:
    def __init__(self, output_file='data/live_logs.csv'):
        self.output_file = output_file
        self.employee_ip = self.get_local_ip()
        self.events = []
        self.running = False
        
    def get_local_ip(self):
        """Get local IP address"""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "127.0.0.1"
    
    def monitor_usb(self):
        """Monitor USB device insertions"""
        print("[USB Monitor] Started")
        previous_devices = set(psutil.disk_partitions())
        
        while self.running:
            try:
                current_devices = set(psutil.disk_partitions())
                new_devices = current_devices - previous_devices
                removed_devices = previous_devices - current_devices
                
                for device in new_devices:
                    if 'removable' in device.opts.lower():
                        event = {
                            'timestamp': datetime.now().isoformat(),
                            'employee_ip': self.employee_ip,
                            'event_type': 'usb_insert',
                            'device': device.device,
                            'mountpoint': device.mountpoint
                        }
                        self.log_event(event)
                        print(f"[USB] Inserted: {device.device} at {device.mountpoint}")
                
                for device in removed_devices:
                    if 'removable' in device.opts.lower():
                        event = {
                            'timestamp': datetime.now().isoformat(),
                            'employee_ip': self.employee_ip,
                            'event_type': 'usb_remove',
                            'device': device.device
                        }
                        self.log_event(event)
                        print(f"[USB] Removed: {device.device}")
                
                previous_devices = current_devices
                time.sleep(2)
            except Exception as e:
                print(f"[USB Monitor Error] {e}")
                time.sleep(5)
    
    def monitor_security_logs(self):
        """Monitor Windows Security logs for login attempts"""
        print("[Security Monitor] Started")
        server = 'localhost'
        logtype = 'Security'
        
        try:
            hand = win32evtlog.OpenEventLog(server, logtype)
            flags = win32evtlog.EVENTLOG_BACKWARDS_READ | win32evtlog.EVENTLOG_SEQUENTIAL_READ
            
            while self.running:
                try:
                    events = win32evtlog.ReadEventLog(hand, flags, 0)
                    
                    for event in events:
                        # Event ID 4624 = Successful login
                        # Event ID 4625 = Failed login
                        if event.EventID in [4624, 4625]:
                            event_data = {
                                'timestamp': event.TimeGenerated.isoformat(),
                                'employee_ip': self.employee_ip,
                                'event_type': 'login_success' if event.EventID == 4624 else 'login_failed',
                                'outcome': 'success' if event.EventID == 4624 else 'wrong_password'
                            }
                            self.log_event(event_data)
                            print(f"[Login] {event_data['event_type']} at {event_data['timestamp']}")
                    
                    time.sleep(5)
                except Exception as e:
                    time.sleep(5)
        except Exception as e:
            print(f"[Security Monitor] Cannot access Security logs (need admin): {e}")
    
    def monitor_processes(self):
        """Monitor running processes"""
        print("[Process Monitor] Started")
        previous_pids = set(psutil.pids())
        
        while self.running:
            try:
                current_pids = set(psutil.pids())
                new_pids = current_pids - previous_pids
                
                for pid in new_pids:
                    try:
                        proc = psutil.Process(pid)
                        event = {
                            'timestamp': datetime.now().isoformat(),
                            'employee_ip': self.employee_ip,
                            'event_type': 'process_start',
                            'process_name': proc.name(),
                            'pid': pid
                        }
                        self.log_event(event)
                        print(f"[Process] Started: {proc.name()} (PID: {pid})")
                    except:
                        pass
                
                previous_pids = current_pids
                time.sleep(3)
            except Exception as e:
                print(f"[Process Monitor Error] {e}")
                time.sleep(5)
    
    def monitor_network(self):
        """Monitor network connections"""
        print("[Network Monitor] Started")
        
        while self.running:
            try:
                connections = psutil.net_connections(kind='inet')
                for conn in connections:
                    if conn.status == 'ESTABLISHED' and conn.raddr:
                        event = {
                            'timestamp': datetime.now().isoformat(),
                            'employee_ip': self.employee_ip,
                            'event_type': 'network_conn',
                            'dest_ip': conn.raddr.ip,
                            'dest_port': conn.raddr.port,
                            'protocol': 'TCP'
                        }
                        self.log_event(event)
                
                time.sleep(10)
            except Exception as e:
                time.sleep(10)
    
    def log_event(self, event):
        """Log event to file"""
        self.events.append(event)
        
        # Write to CSV
        if not os.path.exists(self.output_file):
            with open(self.output_file, 'w') as f:
                f.write('timestamp,employee_ip,event_type,process_name,device,dest_ip,dest_port,protocol,outcome\n')
        
        with open(self.output_file, 'a') as f:
            line = f"{event.get('timestamp','')},{event.get('employee_ip','')},{event.get('event_type','')},{event.get('process_name','')},{event.get('device','')},{event.get('dest_ip','')},{event.get('dest_port','')},{event.get('protocol','')},{event.get('outcome','')}\n"
            f.write(line)
    
    def start(self):
        """Start all monitors"""
        self.running = True
        print("=" * 60)
        print("LIVE SYSTEM MONITOR STARTED")
        print("=" * 60)
        print(f"Your IP: {self.employee_ip}")
        print(f"Logging to: {self.output_file}")
        print("\nMonitoring:")
        print("  - USB insertions/removals")
        print("  - Process starts")
        print("  - Network connections")
        print("  - Login attempts (if admin)")
        print("\nPress Ctrl+C to stop\n")
        
        # Start monitors in separate threads
        threads = [
            threading.Thread(target=self.monitor_usb, daemon=True),
            threading.Thread(target=self.monitor_processes, daemon=True),
            threading.Thread(target=self.monitor_network, daemon=True),
            threading.Thread(target=self.monitor_security_logs, daemon=True)
        ]
        
        for t in threads:
            t.start()
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\nStopping monitors...")
            self.running = False
            time.sleep(2)
            print(f"\nTotal events logged: {len(self.events)}")
            print(f"Log file: {self.output_file}")
            print("\nYou can now upload this file to the dashboard for analysis!")

if __name__ == '__main__':
    monitor = WindowsLogMonitor()
    monitor.start()
