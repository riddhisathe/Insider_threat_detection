"""Enhanced monitor for USB drives AND mobile phones"""
import psutil
import time
from datetime import datetime
import socket
import os

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

print("=" * 70)
print("ENHANCED USB & MOBILE DEVICE MONITOR")
print("=" * 70)
print(f"Your IP: {get_local_ip()}")
print("\nThis monitor detects:")
print("  - USB drives")
print("  - Mobile phones (when in File Transfer mode)")
print("  - External hard drives")
print("  - Any storage device")
print("\nFor mobile phones:")
print("  1. Connect USB cable")
print("  2. On phone: Swipe down notification")
print("  3. Tap 'USB' and select 'File Transfer' or 'MTP'")
print("\nPress Ctrl+C to stop\n")

print("Current connected drives:")
initial_devices = psutil.disk_partitions()
for d in initial_devices:
    print(f"  {d.device} -> {d.mountpoint} ({d.fstype})")
print()

previous_devices = set(initial_devices)
connection_count = 0

os.makedirs('data', exist_ok=True)

try:
    print("Monitoring started... waiting for device connections...\n")
    
    while True:
        current_devices = set(psutil.disk_partitions())
        new_devices = current_devices - previous_devices
        removed_devices = previous_devices - current_devices
        
        # New device connected
        for device in new_devices:
            connection_count += 1
            
            # Determine device type
            if 'removable' in device.opts.lower():
                device_type = "USB/MOBILE"
            elif device.fstype in ['FAT32', 'exFAT', 'NTFS'] and device.device != 'C:\\':
                device_type = "EXTERNAL STORAGE"
            else:
                device_type = "DEVICE"
            
            print("=" * 70)
            print(f"[{datetime.now().strftime('%H:%M:%S')}] ✅ {device_type} CONNECTED!")
            print("=" * 70)
            print(f"  Device:     {device.device}")
            print(f"  Mount:      {device.mountpoint}")
            print(f"  Type:       {device.fstype}")
            print(f"  Options:    {device.opts}")
            print(f"  Total:      {connection_count} connections detected")
            print("=" * 70)
            print()
            
            # Log to file
            with open('data/usb_log.txt', 'a') as f:
                f.write(f"{datetime.now().isoformat()},{device_type},connect,{device.device},{device.mountpoint},{device.fstype}\n")
            
            # Create event for ML model
            event = {
                'timestamp': datetime.now().isoformat(),
                'employee_ip': get_local_ip(),
                'event_type': 'usb_insert',
                'device': device.device,
                'mountpoint': device.mountpoint,
                'fstype': device.fstype
            }
            
            # Log in CSV format for model
            with open('data/device_events.csv', 'a') as f:
                if os.path.getsize('data/device_events.csv') == 0:
                    f.write('timestamp,employee_ip,event_type,device,mountpoint,fstype\n')
                f.write(f"{event['timestamp']},{event['employee_ip']},{event['event_type']},{event['device']},{event['mountpoint']},{event['fstype']}\n")
        
        # Device disconnected
        for device in removed_devices:
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] ❌ DEVICE DISCONNECTED!")
            print(f"  Device: {device.device}")
            print()
            
            with open('data/usb_log.txt', 'a') as f:
                f.write(f"{datetime.now().isoformat()},DEVICE,disconnect,{device.device}\n")
        
        previous_devices = current_devices
        time.sleep(1)
        
except KeyboardInterrupt:
    print("\n" + "=" * 70)
    print("MONITORING STOPPED")
    print("=" * 70)
    print(f"Total device connections detected: {connection_count}")
    print(f"Logs saved to:")
    print(f"  - data/usb_log.txt")
    print(f"  - data/device_events.csv (ready for ML model)")
    print("\nYou can now upload device_events.csv to the dashboard!")
    print("=" * 70)
