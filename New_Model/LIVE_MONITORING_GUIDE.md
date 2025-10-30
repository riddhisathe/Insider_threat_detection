# Live System Monitoring Guide

## 🎯 Can the Model Detect Your System Logs?

**YES!** The model can detect:
- ✅ USB insertions/removals
- ✅ Process starts
- ✅ Network connections
- ✅ Login attempts
- ✅ File operations
- ✅ Any Windows system events

---

## 🚀 Quick Test: USB Detection

### Test USB Insertion Detection

**Step 1: Start USB Monitor**
```bash
python usb_monitor.py
```

**Step 2: Insert USB Drive**
- Plug in any USB drive
- Watch the monitor detect it instantly!

**Expected Output:**
```
============================================================
USB INSERTION MONITOR
============================================================
Your IP: 192.168.1.100

Monitoring USB devices...
Insert a USB drive to test detection
Press Ctrl+C to stop

[14:30:45] USB INSERTED!
  Device: E:\
  Mount: E:\
  Type: NTFS
  Total USB insertions: 1
```

**Step 3: Remove USB**
- Unplug the USB drive
- Monitor detects removal

---

## 📊 Full System Monitoring

### Start Live Monitor
```bash
python live_monitor.py
```

**Monitors:**
- 🔴 USB insertions/removals
- 🔴 Process starts (every program you open)
- 🔴 Network connections
- 🔴 Login attempts (requires admin)

**Output File:** `data/live_logs.csv`

---

## 🔄 Complete Workflow

### 1. Collect Your System Logs
```bash
# Run for 1 hour to collect your activity
python live_monitor.py

# Do your normal work:
# - Open programs
# - Insert USB drives
# - Browse internet
# - Copy files

# Press Ctrl+C to stop
```

### 2. Analyze Your Logs
```bash
# Start dashboard
python dashboard_app.py

# Open browser: http://localhost:5000
# Click "Upload & Analyze"
# Select: data/live_logs.csv
# Watch your activity being analyzed!
```

### 3. View Results
- Dashboard shows YOUR risk score
- See what activities were flagged
- Understand your behavior patterns

---

## 🧪 Test Scenarios

### Scenario 1: Normal USB Usage
```
1. Start monitor: python usb_monitor.py
2. Insert USB once
3. Copy a small file
4. Remove USB
5. Result: LOW RISK (normal behavior)
```

### Scenario 2: Suspicious USB Activity
```
1. Start monitor: python live_monitor.py
2. Insert USB 5+ times in 10 minutes
3. Copy large files (>1GB)
4. Do this at night (off-hours)
5. Result: HIGH RISK (suspicious pattern)
```

### Scenario 3: Failed Login Attempts
```
1. Start monitor (as admin)
2. Try wrong password 3+ times
3. Eventually login correctly
4. Result: MEDIUM-HIGH RISK (potential breach attempt)
```

---

## 📋 What Gets Detected

### USB Events
```
Event: usb_insert
Detected: Immediately when USB plugged in
Logged: Device name, mount point, timestamp
Risk Factor: Multiple insertions = suspicious
```

### Process Events
```
Event: process_start
Detected: When you open any program
Logged: Process name, PID, timestamp
Risk Factor: Unusual processes = suspicious
```

### Network Events
```
Event: network_conn
Detected: When connecting to internet
Logged: Destination IP, port, protocol
Risk Factor: Foreign IPs = suspicious
```

### Login Events
```
Event: login_failed / login_success
Detected: Login attempts (requires admin)
Logged: Timestamp, outcome
Risk Factor: Multiple failures = suspicious
```

---

## 🎯 Real Example

### Your Activity:
```
08:00 - Login success
08:05 - Open Chrome (process_start)
08:10 - Connect to google.com (network_conn)
08:15 - Insert USB (usb_insert)
08:16 - Copy files to USB
08:20 - Remove USB (usb_remove)
08:25 - Logout
```

### Model Analysis:
```
✅ Normal working hours (8 AM)
✅ Single USB insertion
✅ Known websites
✅ Normal file operations

Risk Score: 0.25 (LOW)
Risk Level: Low
```

### Suspicious Activity:
```
23:00 - Login success (OFF-HOURS!)
23:05 - Insert USB (usb_insert)
23:06 - Insert USB again (usb_insert) 
23:07 - Insert USB again (usb_insert)
23:10 - Large data transfer (5 GB)
23:15 - Connect to unknown IP
23:20 - Remove USB
```

### Model Analysis:
```
⚠️ Off-hours activity (11 PM)
⚠️ Multiple USB insertions (3 times)
⚠️ Large data transfer (5 GB)
⚠️ Unknown IP connection

Risk Score: 0.68 (HIGH)
Risk Level: High
Reason: "Excessive USB usage (3 times), 
         High off-hours activity (6 events),
         Large data transfer (5.00 GB)"
```

---

## 🔧 Installation Requirements

### Install Required Packages
```bash
pip install psutil pywin32
```

### For Full Monitoring (Optional)
```bash
# Run as Administrator for login monitoring
# Right-click Command Prompt → Run as Administrator
python live_monitor.py
```

---

## 📊 Log File Format

### Generated CSV Format
```csv
timestamp,employee_ip,event_type,process_name,device,dest_ip,dest_port,protocol,outcome
2025-10-09T14:30:00,192.168.1.100,usb_insert,,E:\,,,,
2025-10-09T14:31:00,192.168.1.100,process_start,chrome.exe,,,,,
2025-10-09T14:32:00,192.168.1.100,network_conn,,,8.8.8.8,443,TCP,
```

**This format is compatible with the dashboard upload!**

---

## 🎓 For Demonstration

### Live Demo Script:

**Part 1: Show USB Detection**
```
1. Open terminal: python usb_monitor.py
2. Insert USB drive
3. Show detection message
4. Remove USB
5. Show removal message
```

**Part 2: Collect Real Logs**
```
1. Start: python live_monitor.py
2. Do activities for 5 minutes:
   - Open programs
   - Insert USB
   - Browse websites
3. Stop with Ctrl+C
4. Show log file: data/live_logs.csv
```

**Part 3: Analyze in Dashboard**
```
1. Start dashboard: python dashboard_app.py
2. Open: http://localhost:5000
3. Upload: data/live_logs.csv
4. Show YOUR risk score
5. Click Details to see what was detected
```

---

## ⚠️ Important Notes

### Permissions
- **USB/Process/Network:** No admin needed ✅
- **Login Events:** Requires admin rights ⚠️

### Privacy
- All logs stay LOCAL on your computer
- No data sent to internet
- You control what to analyze

### Performance
- Minimal CPU usage (<1%)
- Runs in background
- Can run 24/7

---

## 🔍 Troubleshooting

### USB Not Detected?
```bash
# Check if psutil can see drives
python -c "import psutil; print(psutil.disk_partitions())"
```

### No Events Logged?
```bash
# Check if file is being created
dir data\live_logs.csv

# Check file permissions
# Make sure data\ folder exists
```

### Monitor Crashes?
```bash
# Install dependencies
pip install psutil pywin32

# Run with error details
python live_monitor.py
```

---

## ✅ Quick Test Checklist

- [ ] Install psutil: `pip install psutil`
- [ ] Run USB monitor: `python usb_monitor.py`
- [ ] Insert USB drive
- [ ] See detection message
- [ ] Check log file: `data/usb_log.txt`
- [ ] Run full monitor: `python live_monitor.py`
- [ ] Do some activities (5 min)
- [ ] Stop with Ctrl+C
- [ ] Upload to dashboard
- [ ] View your risk score

---

## 🎯 Answer to Your Question

### "Can the model detect my system logs?"
**YES!** ✅
- Run `live_monitor.py` to collect logs
- Upload to dashboard
- Model analyzes YOUR activity

### "If I insert pendrive, will it detect?"
**YES!** ✅
- Run `usb_monitor.py`
- Insert USB
- Instant detection
- Logged to file
- Analyzed by model

---

## 🚀 Try It Now!

```bash
# Quick test (30 seconds)
python usb_monitor.py
# Insert USB and watch!

# Full monitoring (5 minutes)
python live_monitor.py
# Do your work, then Ctrl+C

# Analyze
python dashboard_app.py
# Upload data/live_logs.csv
```

**Your system is now being monitored! 🎉**
