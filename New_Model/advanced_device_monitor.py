"""Advanced device monitor - Detects phones via WMI (Windows Management Instrumentation)"""
import time
from datetime import datetime
import os

try:
    import wmi
    WMI_AVAILABLE = True
except ImportError:
    WMI_AVAILABLE = False
    print("Installing WMI module...")
    os.system("pip install wmi pywin32")
    try:
        import wmi
        WMI_AVAILABLE = True
    except:
        print("WMI not available. Install with: pip install wmi pywin32")

def monitor_devices():
    if not WMI_AVAILABLE:
        print("ERROR: WMI module required for phone detection")
        print("Install: pip install wmi pywin32")
        return
    
    print("=" * 70)
    print("ADVANCED DEVICE MONITOR - Detects Phones & USB Devices")
    print("=" * 70)
    print("This monitor detects:")
    print("  - USB flash drives")
    print("  - Mobile phones (MTP/PTP mode)")
    print("  - External storage")
    print("  - ANY USB device connection")
    print()
    print("Monitoring started... Connect your phone now!")
    print("Press Ctrl+C to stop")
    print("=" * 70)
    print()
    
    c = wmi.WMI()
    
    # Get initial devices
    previous_devices = set()
    for device in c.Win32_PnPEntity():
        if device.DeviceID:
            previous_devices.add(device.DeviceID)
    
    print(f"Currently monitoring {len(previous_devices)} devices")
    print("Waiting for new device connections...\n")
    
    os.makedirs('data', exist_ok=True)
    connection_count = 0
    
    try:
        while True:
            current_devices = set()
            for device in c.Win32_PnPEntity():
                if device.DeviceID:
                    current_devices.add(device.DeviceID)
            
            # Check for new devices
            new_devices = current_devices - previous_devices
            removed_devices = previous_devices - current_devices
            
            for device_id in new_devices:
                # Get device details
                for device in c.Win32_PnPEntity():
                    if device.DeviceID == device_id:
                        device_name = device.Name or "Unknown Device"
                        device_type = "UNKNOWN"
                        
                        # Identify device type
                        if device_name and any(x in device_name.upper() for x in ['PHONE', 'ANDROID', 'IPHONE', 'SAMSUNG', 'XIAOMI', 'OPPO', 'VIVO', 'REALME', 'ONEPLUS', 'NOKIA', 'MOTOROLA', 'HUAWEI']):
                            device_type = "MOBILE PHONE"
                        elif 'USB' in device_name.upper() and 'STORAGE' in device_name.upper():
                            device_type = "USB STORAGE"
                        elif 'MASS STORAGE' in device_name.upper():
                            device_type = "USB DRIVE"
                        elif 'MTP' in device_name.upper() or 'PORTABLE' in device_name.upper():
                            device_type = "MOBILE DEVICE (MTP)"
                        elif 'MIDI' in device_name.upper() or 'COMPOSITE' in device_name.upper():
                            # Skip sub-devices (MIDI, Composite)
                            continue
                        elif 'USB' in device_name.upper():
                            device_type = "USB DEVICE"
                        
                        connection_count += 1
                        
                        print("=" * 70)
                        print(f"[{datetime.now().strftime('%H:%M:%S')}] ✓ {device_type} DETECTED!")
                        print("=" * 70)
                        print(f"  Device Name: {device_name}")
                        print(f"  Device ID:   {device_id[:50]}...")
                        print(f"  Status:      {device.Status or 'OK'}")
                        print(f"  Total:       {connection_count} connections detected")
                        print("=" * 70)
                        print()
                        
                        # Log to file
                        with open('data/device_connections.txt', 'a') as f:
                            f.write(f"{datetime.now().isoformat()},{device_type},connect,{device_name}\n")
                        
                        # Log for ML model
                        with open('data/device_events.csv', 'a') as f:
                            if os.path.getsize('data/device_events.csv') == 0:
                                f.write('timestamp,employee_ip,event_type,device_name,device_type\n')
                            f.write(f"{datetime.now().isoformat()},LOCAL,usb_insert,{device_name},{device_type}\n")
                        
                        break
            
            for device_id in removed_devices:
                print(f"[{datetime.now().strftime('%H:%M:%S')}] ✗ Device disconnected")
                with open('data/device_connections.txt', 'a') as f:
                    f.write(f"{datetime.now().isoformat()},DEVICE,disconnect,{device_id[:30]}\n")
            
            previous_devices = current_devices
            time.sleep(2)  # Check every 2 seconds
            
    except KeyboardInterrupt:
        print("\n" + "=" * 70)
        print("MONITORING STOPPED")
        print("=" * 70)
        print(f"Total device connections detected: {connection_count}")
        print(f"Logs saved to:")
        print(f"  - data/device_connections.txt")
        print(f"  - data/device_events.csv (ready for ML model)")
        print("=" * 70)

if __name__ == "__main__":
    monitor_devices()
