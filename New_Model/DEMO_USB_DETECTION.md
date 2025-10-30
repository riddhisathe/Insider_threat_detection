# USB Detection Demo - What You'll See

## ✅ System is Ready!

### Your Current Setup:
- **Your IP:** 172.16.111.80
- **Current Drives:** C:\ (NTFS)
- **psutil:** Installed ✅

---

## 🎯 How to Test USB Detection

### Step 1: Run the Monitor
```bash
python usb_monitor.py
```

### Step 2: What You'll See
```
============================================================
USB INSERTION MONITOR
============================================================
Your IP: 172.16.111.80

Monitoring USB devices...
Insert a USB drive to test detection
Press Ctrl+C to stop

Current drives: C:\
```

### Step 3: Insert USB Drive
**When you plug in a USB drive, you'll see:**
```
[15:30:45] USB INSERTED!
  Device: E:\
  Mount: E:\
  Type: NTFS
  Total USB insertions: 1
```

### Step 4: Remove USB Drive
**When you unplug it:**
```
[15:31:20] USB REMOVED!
  Device: E:\
```

---

## 📊 What Happens Behind the Scenes

### Detection Process:
1. Monitor scans drives every 1 second
2. Compares current drives with previous scan
3. Detects new drives = USB inserted
4. Detects missing drives = USB removed
5. Logs to file: `data/usb_log.txt`

### Log File Format:
```
2025-10-09T15:30:45,usb_insert,E:\,E:\
2025-10-09T15:31:20,usb_remove,E:\,
```

---

## 🧪 Test Scenarios

### Scenario 1: Single USB Insertion
```
Action: Insert USB once
Detection: Immediate
Risk: LOW (normal behavior)
```

### Scenario 2: Multiple Insertions
```
Action: Insert USB 3 times in 5 minutes
Detection: All 3 detected
Risk: MEDIUM-HIGH (suspicious pattern)
Log shows:
  15:30 - USB insert
  15:32 - USB insert
  15:34 - USB insert
```

### Scenario 3: Off-Hours Activity
```
Action: Insert USB at 11 PM
Detection: Immediate
Risk: HIGH (off-hours + USB usage)
```

---

## 🎓 For Your Demo

### Live Demonstration:

**What to Show:**
1. Open terminal
2. Run: `python usb_monitor.py`
3. Show monitoring message
4. Insert USB drive
5. Point to detection message
6. Remove USB
7. Point to removal message
8. Stop with Ctrl+C
9. Show log file: `data/usb_log.txt`

**What to Say:**
- "The system monitors drives in real-time"
- "When I insert USB, it detects instantly"
- "All events are logged with timestamps"
- "This data feeds into the ML model"
- "Model analyzes patterns for threats"

---

## 📈 Integration with Dashboard

### Complete Workflow:

**Step 1: Collect Logs**
```bash
python usb_monitor.py
# Insert USB multiple times
# Ctrl+C to stop
```

**Step 2: Convert to CSV**
The log is already in CSV format at `data/usb_log.txt`

**Step 3: Upload to Dashboard**
```bash
python dashboard_app.py
# Open: http://localhost:5000
# Upload: data/usb_log.txt (rename to .csv)
# View analysis
```

**Step 4: See Results**
- Dashboard shows USB usage count
- Risk score calculated
- Explanation provided

---

## 🎯 Real Example

### Your Activity:
```
15:30 - USB inserted (E:\)
15:31 - USB removed
15:32 - USB inserted (E:\)
15:33 - USB removed
15:34 - USB inserted (E:\)
15:35 - USB removed
```

### Model Analysis:
```
USB Usage Count: 3
Time Window: 5 minutes
Time of Day: 15:30 (work hours)

Risk Score: 0.42 (MEDIUM)
Risk Level: Medium
Reason: "Excessive USB usage (3 times in 5 minutes)"
```

---

## ✅ Verification

### System Check:
- ✅ psutil installed
- ✅ Your IP detected: 172.16.111.80
- ✅ Current drives detected: C:\
- ✅ Monitor script ready
- ✅ Log directory exists

### Ready to Test:
```bash
python usb_monitor.py
```

**Then insert a USB drive!**

---

## 🔍 Troubleshooting

### If USB Not Detected:
1. Check if drive appears in File Explorer
2. Try different USB port
3. Check if drive is formatted
4. Restart monitor script

### If Script Crashes:
```bash
# Reinstall psutil
pip install --upgrade psutil

# Run again
python usb_monitor.py
```

---

## 📝 Summary

**Your System:**
- IP: 172.16.111.80
- Drives: C:\
- Status: Ready ✅

**To Test:**
1. Run: `python usb_monitor.py`
2. Insert USB
3. Watch detection
4. Remove USB
5. Watch removal
6. Stop with Ctrl+C

**Result:**
- Instant USB detection ✅
- Logged to file ✅
- Ready for ML analysis ✅

---

**Start testing now:** `python usb_monitor.py`

**Then insert a USB drive to see it work! 🎉**
