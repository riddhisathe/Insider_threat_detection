"""Simulate USB insertion events for testing"""
from datetime import datetime
import os
import time

print("=" * 60)
print("USB EVENT SIMULATOR")
print("=" * 60)
print("This simulates USB insertions for testing the ML model")
print()

# Create data directory
os.makedirs('data', exist_ok=True)

# Simulate USB events
events = [
    {'time': '08:30:00', 'type': 'usb_insert', 'device': 'E:\\', 'mount': 'E:\\'},
    {'time': '08:35:00', 'type': 'usb_remove', 'device': 'E:\\', 'mount': 'E:\\'},
    {'time': '14:20:00', 'type': 'usb_insert', 'device': 'F:\\', 'mount': 'F:\\'},
    {'time': '14:25:00', 'type': 'usb_remove', 'device': 'F:\\', 'mount': 'F:\\'},
    {'time': '23:00:00', 'type': 'usb_insert', 'device': 'E:\\', 'mount': 'E:\\'},  # Off-hours!
    {'time': '23:01:00', 'type': 'usb_insert', 'device': 'F:\\', 'mount': 'F:\\'},  # Multiple!
    {'time': '23:02:00', 'type': 'usb_insert', 'device': 'G:\\', 'mount': 'G:\\'},  # Suspicious!
    {'time': '23:10:00', 'type': 'usb_remove', 'device': 'E:\\', 'mount': 'E:\\'},
]

print("Generating simulated USB events...\n")

# Write to CSV format for model
with open('data/simulated_usb_events.csv', 'w') as f:
    f.write('timestamp,employee_ip,event_type,device,mountpoint,fstype\n')
    
    for event in events:
        timestamp = f"2025-10-09T{event['time']}"
        line = f"{timestamp},172.16.111.80,{event['type']},{event['device']},{event['mount']},NTFS\n"
        f.write(line)
        print(f"[OK] {event['time']} - {event['type']} - {event['device']}")
        time.sleep(0.2)

print("\n" + "=" * 60)
print("SIMULATION COMPLETE!")
print("=" * 60)
print(f"File created: data/simulated_usb_events.csv")
print(f"Total events: {len(events)}")
print()
print("This file contains:")
print("  - Normal USB usage (morning)")
print("  - Suspicious pattern (3 USBs at 11 PM!)")
print()
print("You can upload this to the dashboard to see how")
print("the model detects suspicious USB activity!")
print("=" * 60)
