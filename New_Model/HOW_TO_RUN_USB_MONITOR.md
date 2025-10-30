# How to Run USB Monitor - Step by Step

## 📋 Simple Steps

### Step 1: Open Command Prompt
1. Press `Windows Key + R`
2. Type: `cmd`
3. Press `Enter`

**OR**

1. Click Start Menu
2. Type: `cmd`
3. Click on "Command Prompt"

---

### Step 2: Navigate to Project Folder
In the command prompt, type:
```
cd c:\Users\sathe\OneDrive\Desktop\New_Model
```
Press `Enter`

---

### Step 3: Run USB Monitor
Type:
```
python usb_monitor.py
```
Press `Enter`

---

### Step 4: Monitor is Running!
You'll see:
```
============================================================
USB INSERTION MONITOR
============================================================
Your IP: 172.16.111.80

Monitoring USB devices...
Insert a USB drive to test detection
Press Ctrl+C to stop
```

---

### Step 5: Insert USB Drive
1. Take any USB drive/pendrive
2. Plug it into your computer's USB port
3. **Watch the screen!**

You'll see:
```
[15:30:45] USB INSERTED!
  Device: E:\
  Mount: E:\
  Type: NTFS
  Total USB insertions: 1
```

---

### Step 6: Remove USB Drive
1. Safely remove USB
2. Unplug it

You'll see:
```
[15:31:20] USB REMOVED!
  Device: E:\
```

---

### Step 7: Stop Monitor
Press `Ctrl + C` on your keyboard

You'll see:
```
Stopped. Total USB insertions detected: 1
Log saved to: data/usb_log.txt
```

---

## 🎯 Complete Command Sequence

Just copy and paste these commands one by one:

```cmd
cd c:\Users\sathe\OneDrive\Desktop\New_Model
python usb_monitor.py
```

Then insert USB drive and watch!

---

## 🖼️ Visual Guide

### What Your Screen Should Look Like:

**Command Prompt:**
```
C:\Users\sathe> cd c:\Users\sathe\OneDrive\Desktop\New_Model

C:\Users\sathe\OneDrive\Desktop\New_Model> python usb_monitor.py
============================================================
USB INSERTION MONITOR
============================================================
Your IP: 172.16.111.80

Monitoring USB devices...
Insert a USB drive to test detection
Press Ctrl+C to stop

[Now insert USB drive...]

[15:30:45] USB INSERTED!
  Device: E:\
  Mount: E:\
  Type: NTFS
  Total USB insertions: 1

[Now remove USB drive...]

[15:31:20] USB REMOVED!
  Device: E:\

[Press Ctrl+C to stop]

Stopped. Total USB insertions detected: 1
Log saved to: data/usb_log.txt

C:\Users\sathe\OneDrive\Desktop\New_Model>
```

---

## ⚠️ Troubleshooting

### Problem: "python is not recognized"
**Solution:**
```cmd
py usb_monitor.py
```
(Use `py` instead of `python`)

### Problem: "No module named 'psutil'"
**Solution:**
```cmd
pip install psutil
```
Then run again:
```cmd
python usb_monitor.py
```

### Problem: USB not detected
**Solution:**
- Make sure USB drive appears in File Explorer
- Try different USB port
- Wait 2-3 seconds after inserting

---

## 🎓 For Your Demo

### What to Do:
1. Open Command Prompt
2. Run: `cd c:\Users\sathe\OneDrive\Desktop\New_Model`
3. Run: `python usb_monitor.py`
4. Show the monitoring screen
5. Insert USB drive
6. Point to detection message
7. Remove USB
8. Point to removal message
9. Press Ctrl+C
10. Show log file

### What to Say:
- "This monitors USB devices in real-time"
- "When I insert USB, it detects instantly"
- "All events are logged with timestamps"
- "This data feeds into our ML model"
- "Model analyzes patterns for threats"

---

## 📁 Where is the Log File?

After running, check:
```
c:\Users\sathe\OneDrive\Desktop\New_Model\data\usb_log.txt
```

Open it with Notepad to see all USB events!

---

## ✅ Quick Test Checklist

- [ ] Open Command Prompt
- [ ] Navigate to project folder
- [ ] Run `python usb_monitor.py`
- [ ] See monitoring message
- [ ] Insert USB drive
- [ ] See detection message
- [ ] Remove USB drive
- [ ] See removal message
- [ ] Press Ctrl+C to stop
- [ ] Check log file

---

## 🚀 Alternative: Double-Click Method

### Create a Shortcut:
1. Right-click on `usb_monitor.py`
2. Select "Open with" → "Python"

**OR**

1. Create a `.bat` file with:
```batch
@echo off
cd c:\Users\sathe\OneDrive\Desktop\New_Model
python usb_monitor.py
pause
```
2. Save as `run_usb_monitor.bat`
3. Double-click to run!

---

## 📞 Need Help?

If stuck, just:
1. Open Command Prompt
2. Type: `cd c:\Users\sathe\OneDrive\Desktop\New_Model`
3. Type: `python usb_monitor.py`
4. Insert USB
5. Watch it work!

**That's it! 🎉**
