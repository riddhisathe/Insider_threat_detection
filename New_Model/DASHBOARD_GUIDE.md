# Admin Dashboard Guide

## 🚀 Quick Start

### Start the Dashboard
```bash
# Option 1: Double-click
start_dashboard.bat

# Option 2: Command line
python dashboard_app.py
```

**Dashboard URL:** http://localhost:5000

---

## 📊 Dashboard Features

### 1. Real-Time Statistics
- **High-Risk Threats:** Count of Critical + High risk instances
- **Medium Risk:** Count of medium risk instances
- **Low Risk:** Count of low risk instances
- **Total Records:** Total monitored employee-days

### 2. Alert Banner
- Displays when HIGH-RISK threats are detected
- Shows count of pending threats (not yet reviewed)
- Updates automatically every 30 seconds
- Pulses to grab attention

### 3. Search & Filter
- **Search by Employee ID:** Type employee ID and click Search
- **Records per page:** Choose 10, 20, 50, or 100 records
- **Pagination:** Navigate through pages
- **Real-time filtering:** Results update instantly

### 4. Threat Table
Displays all detected threats with:
- Employee ID
- Date
- Risk Score (0-1)
- Risk Level (Low/Medium/High/Critical)
- Failed Login Attempts
- USB Usage Count
- Off-Hours Activity Count
- Admin Feedback Status

### 5. Admin Actions

#### View Details Button
- Click "Details" to see full threat analysis
- Shows:
  - Why it's flagged as a threat
  - All behavioral metrics
  - Specific suspicious activities
  - Data transfer volumes
  - Network activity

#### Feedback Buttons
- **Malicious:** Mark as intentional malicious activity
- **Negligent:** Mark as unintentional/careless behavior
- Feedback is saved and displayed in table
- Helps train future models

### 6. File Upload & Analysis
- Click "📤 Upload & Analyze"
- Supports: **CSV, JSON, XML**
- Automatically:
  - Parses file
  - Extracts features
  - Runs ML models
  - Generates risk scores
  - Updates dashboard
- Shows analysis summary

---

## 🔍 Threat Details Modal

### What You See:
1. **Employee Information**
   - Employee ID
   - Date of suspicious activity
   - Risk score
   - Risk level

2. **Threat Explanation**
   - Clear reasons why flagged
   - Examples:
     - "Multiple failed login attempts (7)"
     - "Excessive USB usage (19 times)"
     - "High off-hours activity (35 events)"
     - "Large data transfer (69.45 GB)"

3. **Behavioral Metrics**
   - Failed Logins
   - USB Usage
   - Off-Hours Events
   - Data Transfer (GB)
   - Files Accessed
   - Network Activity (MB)
   - Privilege Escalations
   - Foreign IP Connections

---

## 📤 File Upload Formats

### CSV Format
```csv
timestamp,employee_ip,event_type,process_name,bytes_transferred,...
2025-07-01T08:00:00,10.0.5.17,login_success,,,0,...
```

### JSON Format
```json
[
  {
    "timestamp": "2025-07-01T08:00:00",
    "employee_ip": "10.0.5.17",
    "event_type": "login_success",
    "bytes_transferred": 0
  }
]
```

### XML Format
```xml
<records>
  <record>
    <timestamp>2025-07-01T08:00:00</timestamp>
    <employee_ip>10.0.5.17</employee_ip>
    <event_type>login_success</event_type>
    <bytes_transferred>0</bytes_transferred>
  </record>
</records>
```

---

## 🎯 Workflow Example

### Scenario: New Threat Detected

1. **Alert Appears**
   - Red banner shows "⚠️ 1 HIGH-RISK THREATS DETECTED!"

2. **Review Threat**
   - See employee 10.0.5.17 on July 28
   - Risk Score: 0.571 (High)
   - Failed Logins: 6
   - USB Usage: 19
   - Off-Hours: 35 events

3. **View Details**
   - Click "Details" button
   - See explanation:
     - "Multiple failed login attempts (6)"
     - "Excessive USB usage (19 times)"
     - "High off-hours activity (35 events)"
     - "Large data transfer (69.45 GB)"

4. **Investigate**
   - Check if employee was working late (legitimate)
   - Or if this is data exfiltration (malicious)

5. **Provide Feedback**
   - If malicious: Click "Malicious" button
   - If negligent: Click "Negligent" button
   - Feedback saved and displayed

6. **Take Action**
   - Contact employee
   - Disable USB access
   - Reset credentials
   - Escalate to security team

---

## 🔄 Auto-Refresh

- **Alerts:** Refresh every 30 seconds
- **Manual Refresh:** Click "🔄 Refresh" button
- **After Upload:** Dashboard updates automatically

---

## 📊 Dashboard Statistics

### Current System Results
- **Total Records:** 60 employee-days
- **High-Risk:** 14 instances (23.3%)
- **Medium-Risk:** 40 instances (66.7%)
- **Low-Risk:** 6 instances (10.0%)

### Risk Score Distribution
- **Mean:** 0.424
- **Median:** 0.401
- **Max:** 0.662 (July 6, 2025)

---

## 🎨 Color Coding

### Risk Levels
- 🔴 **Critical:** Red (score ≥ 0.7)
- 🟠 **High:** Orange (0.5 ≤ score < 0.7)
- 🟡 **Medium:** Yellow (0.3 ≤ score < 0.5)
- 🟢 **Low:** Green (score < 0.3)

### Feedback Status
- 🔴 **Malicious:** Red background
- 🟠 **Negligent:** Orange background
- 🔵 **Pending:** Blue background

---

## 🔧 Customization

### Change Risk Thresholds
Edit `src/models/ensemble_model.py`:
```python
def classify_risk(self, scores):
    if score >= 0.8:  # More strict
        risk_levels.append('Critical')
```

### Change Records Per Page Default
Edit `dashboard.html`:
```html
<option value="20" selected>20 per page</option>
<!-- Change to -->
<option value="50" selected>50 per page</option>
```

### Change Alert Refresh Rate
Edit `dashboard.html`:
```javascript
setInterval(loadAlerts, 30000); // 30 seconds
// Change to
setInterval(loadAlerts, 10000); // 10 seconds
```

---

## 📁 Data Storage

### Feedback Storage
- Location: `data/feedback/admin_feedback.json`
- Format:
```json
{
  "10.0.5.17_2025-07-28": {
    "type": "Malicious",
    "timestamp": "2025-10-09T14:30:00",
    "admin": "admin"
  }
}
```

### Uploaded Files
- Location: `data/uploads/`
- Analysis Results: `data/processed/analysis_YYYYMMDD_HHMMSS.csv`

---

## 🆘 Troubleshooting

### Dashboard Won't Start
```bash
# Check if port 5000 is in use
netstat -ano | findstr :5000

# Kill process if needed
taskkill /PID <PID> /F

# Restart dashboard
python dashboard_app.py
```

### Models Not Loading
```bash
# Train models first
python train_pipeline.py

# Then start dashboard
python dashboard_app.py
```

### File Upload Fails
- Check file format (CSV, JSON, XML only)
- Ensure file has required columns
- Check file size (max 100MB)
- Verify file encoding (UTF-8)

### No Threats Showing
```bash
# Check if risk assessment exists
dir data\processed\risk_assessment.csv

# If missing, run training
python train_pipeline.py
```

---

## 🎓 For Demonstration

### Show These Features:
1. **Real-time alerts** - Upload a file and watch alerts appear
2. **Search functionality** - Search by employee ID
3. **Threat details** - Click Details to show explanation
4. **Feedback system** - Mark threats as Malicious/Negligent
5. **Multi-format support** - Upload CSV, JSON, or XML
6. **Pagination** - Change records per page
7. **Auto-refresh** - Watch alert count update

### Demo Script:
1. Start dashboard: `python dashboard_app.py`
2. Open browser: http://localhost:5000
3. Show statistics cards
4. Click on a high-risk threat
5. View detailed explanation
6. Submit feedback (Malicious)
7. Upload a new file
8. Watch dashboard update

---

## 📊 API Endpoints (For Integration)

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Dashboard page |
| `/api/threats` | GET | Get threats (paginated) |
| `/api/threat_details/<id>/<date>` | GET | Get threat details |
| `/api/feedback` | POST | Submit admin feedback |
| `/api/upload` | POST | Upload & analyze file |
| `/api/alerts` | GET | Get high-risk alerts |

---

## ✅ Features Checklist

- ✅ Real-time alert banner
- ✅ Admin feedback (Malicious/Negligent)
- ✅ Feedback saved to JSON
- ✅ 20 records per page (configurable)
- ✅ Search by Employee ID
- ✅ Configurable records per page (10/20/50/100)
- ✅ File upload (CSV/JSON/XML)
- ✅ Automatic analysis
- ✅ Threat details modal
- ✅ Explanation of why threat detected
- ✅ Behavioral metrics display
- ✅ Pagination
- ✅ Auto-refresh alerts
- ✅ Color-coded risk levels
- ✅ Responsive design

---

## 🚀 Next Steps

1. **Start Dashboard:** `python dashboard_app.py`
2. **Open Browser:** http://localhost:5000
3. **Review Threats:** Check high-risk instances
4. **Provide Feedback:** Mark as Malicious/Negligent
5. **Upload Files:** Test with different formats
6. **Monitor Alerts:** Watch for new threats

---

**Dashboard is ready to use! 🎉**
