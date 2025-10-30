"""Simple USB insertion monitor"""
import psutil
import time
from datetime import datetime
import socket

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

print("=" * 60)
print("USB INSERTION MONITOR")
print("=" * 60)
print(f"Your IP: {get_local_ip()}")
print("\nMonitoring USB/Mobile devices...")
print("Insert USB drive or connect mobile phone")
print("For mobile: Enable 'File Transfer' mode after connecting")
print("Press Ctrl+C to stop\n")

print("Current drives:")
for d in psutil.disk_partitions():
    print(f"  {d.device} - {d.mountpoint}")
print()

previous_devices = set(psutil.disk_partitions())
usb_count = 0

try:
    while True:
        current_devices = set(psutil.disk_partitions())
        new_devices = current_devices - previous_devices
        removed_devices = previous_devices - current_devices
        
        for device in new_devices:
            # Detect ANY new drive (USB, mobile, etc.)
            usb_count += 1
            device_type = "MOBILE/USB" if 'removable' in device.opts.lower() else "DEVICE"
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] {device_type} CONNECTED!")
            print(f"  Device: {device.device}")
            print(f"  Mount: {device.mountpoint}")
            print(f"  Type: {device.fstype}")
            print(f"  Options: {device.opts}")
            print(f"  Total connections: {usb_count}")
            
            # Log to file
            import os
            os.makedirs('data', exist_ok=True)
            with open('data/usb_log.txt', 'a') as f:
                f.write(f"{datetime.now().isoformat()},device_connect,{device.device},{device.mountpoint},{device.fstype}\n")
        
        for device in removed_devices:
            print(f"\n[{datetime.now().strftime('%H:%M:%S')}] DEVICE DISCONNECTED!")
            print(f"  Device: {device.device}")
            
            import os
            os.makedirs('data', exist_ok=True)
            with open('data/usb_log.txt', 'a') as f:
                f.write(f"{datetime.now().isoformat()},device_disconnect,{device.device}\n")
        
        previous_devices = current_devices
        time.sleep(1)
        
except KeyboardInterrupt:
    print(f"\n\nStopped. Total USB insertions detected: {usb_count}")
    print("Log saved to: data/usb_log.txt")
