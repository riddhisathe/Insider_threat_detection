# 📁 Complete File Index
## Real-time Insider Threat Detection System

---

## 🎯 QUICK START FILES (Start Here!)

| File | Purpose | Priority |
|------|---------|----------|
| `README_REALTIME_SYSTEM.md` | Complete project documentation | ⭐⭐⭐ |
| `QUICK_REFERENCE.md` | Quick reference card | ⭐⭐⭐ |
| `SETUP_GUIDE.md` | Installation instructions | ⭐⭐⭐ |
| `start_system.bat` | Launch all components | ⭐⭐⭐ |
| `test_system.py` | Verify system setup | ⭐⭐⭐ |

---

## 🚀 CORE SYSTEM COMPONENTS

### Real-time Monitoring
| File | Description | Lines |
|------|-------------|-------|
| `realtime_monitor.py` | Main monitoring service (USB, files, network) | ~200 |
| `behavioral_detector.py` | ML-based anomaly detection | ~180 |
| `realtime_dashboard.py` | Flask web dashboard with WebSocket | ~150 |

### Database
| File | Description |
|------|-------------|
| `database_schema.sql` | MySQL schema with 6 tables |

### Automation
| File | Description |
|------|-------------|
| `start_system.bat` | Start all components |
| `setup_autostart.bat` | Configure Windows autostart |
| `test_system.py` | System verification script |

---

## 🌐 WEB INTERFACE

### Templates
| File | Description |
|------|-------------|
| `templates/login.html` | Authentication page |
| `templates/realtime_dashboard.html` | Main dashboard with WebSocket |
| `templates/dashboard.html` | Original dashboard (legacy) |

### Static Assets
| Directory | Contents |
|-----------|----------|
| `static/css/` | Stylesheets |
| `static/js/` | JavaScript files |

---

## 📚 DOCUMENTATION (11 Files)

### Primary Documentation
| File | Purpose | Pages |
|------|---------|-------|
| `README_REALTIME_SYSTEM.md` | Complete system documentation | ~15 |
| `SETUP_GUIDE.md` | Installation and configuration | ~10 |
| `QUICK_REFERENCE.md` | Quick reference card | ~5 |
| `PROJECT_SUMMARY.md` | Project deliverables summary | ~8 |
| `PRESENTATION_GUIDE.md` | Presentation slides and script | ~12 |

### Technical Documentation
| File | Purpose |
|------|---------|
| `ARCHITECTURE.md` | System architecture details |
| `DASHBOARD_GUIDE.md` | Dashboard usage guide |
| `IMPLEMENTATION_SUMMARY.md` | Implementation details |

### Status Reports
| File | Purpose |
|------|---------|
| `FINAL_SYSTEM_STATUS.md` | Final project status |
| `PROJECT_STATUS.md` | Development status |
| `TASK_COMPLETION_REPORT.md` | Task completion summary |

---

## 🤖 MACHINE LEARNING

### Model Training
| File | Description |
|------|-------------|
| `train_pipeline.py` | Main training pipeline |
| `src/models/isolation_forest_model.py` | Isolation Forest implementation |
| `src/models/lstm_autoencoder.py` | LSTM Autoencoder implementation |
| `src/models/ensemble_model.py` | Ensemble model combining IF + LSTM |

### Feature Engineering
| File | Description |
|------|-------------|
| `src/preprocessing/feature_engineering.py` | Extract behavioral features |

### Explainability
| File | Description |
|------|-------------|
| `src/explainability/shap_explainer.py` | SHAP-based explanations |

### Trained Models
| File | Description | Size |
|------|-------------|------|
| `models/isolation_forest.pkl` | Trained Isolation Forest | ~50KB |
| `models/lstm_autoencoder_model.h5` | Trained LSTM model | ~500KB |
| `models/lstm_autoencoder_scaler_mean.npy` | Scaler parameters | ~1KB |
| `models/lstm_autoencoder_scaler_scale.npy` | Scaler parameters | ~1KB |
| `models/lstm_autoencoder_threshold.npy` | Anomaly threshold | ~1KB |

---

## 📊 DATA FILES

### Raw Data
| File | Description | Records |
|------|-------------|---------|
| `data/raw/insider_threat_dataset.csv` | Original dataset | 5,471 |
| `data/raw/insider_threat_dataset.jsonl` | JSONL format | 5,471 |

### Processed Data
| File | Description | Records |
|------|-------------|---------|
| `data/processed/cleaned_insider_threat_dataset.csv` | Cleaned data | 5,471 |
| `data/processed/behavioral_features.csv` | Extracted features | 60 |
| `data/processed/risk_assessment.csv` | Risk scores | 60 |

### Test Data
| File | Description |
|------|-------------|
| `data/simulated_usb_events.csv` | Simulated USB events |
| `data/device_events.csv` | Device connection logs |
| `data/device_connections.txt` | Device connection text log |

---

## 🔧 UTILITY SCRIPTS

### Data Generation
| File | Description |
|------|-------------|
| `insider_threat_generator.py` | Generate synthetic dataset |
| `simulate_usb_events.py` | Generate USB event data |

### Testing
| File | Description |
|------|-------------|
| `test_system.py` | System verification |
| `test_api.py` | API endpoint testing |
| `test_phone_detection.py` | Phone detection testing |

### Monitoring (Legacy)
| File | Description | Status |
|------|-------------|--------|
| `usb_monitor.py` | Basic USB monitor | Legacy |
| `advanced_device_monitor.py` | Advanced device monitor | Legacy |
| `mobile_usb_monitor.py` | Mobile phone monitor | Legacy |
| `live_monitor.py` | Live monitoring script | Legacy |

---

## 🎨 DASHBOARD APPLICATIONS

| File | Description | Status |
|------|-------------|--------|
| `realtime_dashboard.py` | Real-time dashboard (WebSocket) | ✅ Current |
| `dashboard_app.py` | Original dashboard | Legacy |
| `src/api/flask_api.py` | REST API endpoints | Legacy |

---

## 📦 CONFIGURATION FILES

| File | Description |
|------|-------------|
| `requirements_realtime.txt` | Real-time system dependencies |
| `requirements.txt` | Original project dependencies |
| `database_schema.sql` | MySQL database schema |

---

## 🚀 BATCH FILES (Windows)

| File | Description |
|------|-------------|
| `start_system.bat` | Start all components |
| `setup_autostart.bat` | Configure autostart |
| `start_dashboard.bat` | Start dashboard only |
| `RUN_USB_MONITOR.bat` | Run USB monitor |
| `RUN_PHONE_DETECTOR.bat` | Run phone detector |

---

## 📖 LEGACY DOCUMENTATION

| File | Description |
|------|-------------|
| `README.md` | Original project README |
| `START_HERE.md` | Original quick start |
| `QUICKSTART.md` | Original quickstart guide |
| `DASHBOARD_SUMMARY.md` | Dashboard feature summary |
| `DEMO_USB_DETECTION.md` | USB detection demo |
| `DETECTION_SUCCESS.md` | Detection success report |
| `PHONE_DETECTION_SOLUTION.md` | Phone detection solution |
| `MOBILE_PHONE_DETECTION.md` | Mobile phone detection guide |
| `HOW_TO_RUN_USB_MONITOR.md` | USB monitor instructions |
| `LIVE_MONITORING_GUIDE.md` | Live monitoring guide |
| `LIVE_MONITORING_SUMMARY.md` | Live monitoring summary |
| `TEST_RESULTS.md` | Test results report |

---

## 📂 DIRECTORY STRUCTURE

```
New_Model/
├── 📁 data/                          # Data files
│   ├── raw/                          # Original datasets
│   ├── processed/                    # Processed features
│   ├── uploads/                      # User uploads
│   └── feedback/                     # Admin feedback
│
├── 📁 models/                        # Trained ML models
│   ├── isolation_forest.pkl
│   ├── lstm_autoencoder_model.h5
│   └── scaler files
│
├── 📁 src/                           # Source code
│   ├── models/                       # ML model implementations
│   ├── preprocessing/                # Feature engineering
│   ├── explainability/               # SHAP explanations
│   └── api/                          # REST API
│
├── 📁 templates/                     # HTML templates
│   ├── login.html
│   ├── realtime_dashboard.html
│   └── dashboard.html
│
├── 📁 static/                        # Static assets
│   ├── css/
│   └── js/
│
├── 📁 logs/                          # Application logs
│
├── 🐍 Core Components (3 files)
│   ├── realtime_monitor.py
│   ├── behavioral_detector.py
│   └── realtime_dashboard.py
│
├── 🗄️ Database
│   └── database_schema.sql
│
├── 🚀 Automation (3 files)
│   ├── start_system.bat
│   ├── setup_autostart.bat
│   └── test_system.py
│
├── 📚 Documentation (11 files)
│   ├── README_REALTIME_SYSTEM.md
│   ├── SETUP_GUIDE.md
│   ├── QUICK_REFERENCE.md
│   ├── PROJECT_SUMMARY.md
│   ├── PRESENTATION_GUIDE.md
│   └── ... (6 more)
│
└── 🔧 Utilities & Legacy (20+ files)
```

---

## 📊 FILE STATISTICS

### By Category
| Category | Files | Lines of Code |
|----------|-------|---------------|
| Core Components | 3 | ~530 |
| ML Models | 4 | ~600 |
| Documentation | 20+ | N/A |
| Web Templates | 3 | ~800 |
| Utilities | 10+ | ~500 |
| Configuration | 3 | ~200 |
| **TOTAL** | **40+** | **~2,630** |

### By Language
| Language | Files | Percentage |
|----------|-------|------------|
| Python | 25 | 60% |
| Markdown | 20 | 30% |
| HTML | 3 | 5% |
| SQL | 1 | 2% |
| Batch | 5 | 3% |

---

## 🎯 FILES BY USE CASE

### For Installation
1. `SETUP_GUIDE.md` - Read installation instructions
2. `requirements_realtime.txt` - Install dependencies
3. `database_schema.sql` - Setup database
4. `start_system.bat` - Start system
5. `test_system.py` - Verify installation

### For Development
1. `realtime_monitor.py` - Monitoring logic
2. `behavioral_detector.py` - ML detection logic
3. `realtime_dashboard.py` - Dashboard logic
4. `database_schema.sql` - Database schema
5. `src/models/` - ML model implementations

### For Presentation
1. `PRESENTATION_GUIDE.md` - Presentation script
2. `PROJECT_SUMMARY.md` - Project overview
3. `README_REALTIME_SYSTEM.md` - Technical details
4. Live demo with `start_system.bat`

### For Documentation
1. `README_REALTIME_SYSTEM.md` - Complete documentation
2. `ARCHITECTURE.md` - System architecture
3. `DASHBOARD_GUIDE.md` - Dashboard usage
4. `QUICK_REFERENCE.md` - Quick reference

---

## 🔍 FINDING FILES QUICKLY

### Need to...
**Install the system?**
→ `SETUP_GUIDE.md`

**Start the system?**
→ `start_system.bat`

**Understand the architecture?**
→ `README_REALTIME_SYSTEM.md` or `ARCHITECTURE.md`

**Prepare presentation?**
→ `PRESENTATION_GUIDE.md`

**Modify monitoring logic?**
→ `realtime_monitor.py`

**Change ML model?**
→ `behavioral_detector.py` or `src/models/`

**Update dashboard?**
→ `realtime_dashboard.py` or `templates/realtime_dashboard.html`

**Add database tables?**
→ `database_schema.sql`

**Test the system?**
→ `test_system.py`

**Configure autostart?**
→ `setup_autostart.bat`

---

## ⭐ MOST IMPORTANT FILES (Top 10)

1. **`README_REALTIME_SYSTEM.md`** - Complete documentation
2. **`realtime_monitor.py`** - Core monitoring service
3. **`behavioral_detector.py`** - ML detection engine
4. **`realtime_dashboard.py`** - Web dashboard
5. **`database_schema.sql`** - Database schema
6. **`start_system.bat`** - System launcher
7. **`SETUP_GUIDE.md`** - Installation guide
8. **`QUICK_REFERENCE.md`** - Quick reference
9. **`PRESENTATION_GUIDE.md`** - Presentation script
10. **`test_system.py`** - System verification

---

## 🗑️ LEGACY FILES (Can be Archived)

These files are from earlier development phases and are superseded by the real-time system:

- `usb_monitor.py` → Replaced by `realtime_monitor.py`
- `advanced_device_monitor.py` → Integrated into `realtime_monitor.py`
- `mobile_usb_monitor.py` → Integrated into `realtime_monitor.py`
- `dashboard_app.py` → Replaced by `realtime_dashboard.py`
- `templates/dashboard.html` → Replaced by `realtime_dashboard.html`
- Various `*_SUMMARY.md` files → Consolidated into main docs

---

## 📦 DELIVERABLE PACKAGE

### For Submission
Include these files:
```
New_Model/
├── Core Components (3)
│   ├── realtime_monitor.py
│   ├── behavioral_detector.py
│   └── realtime_dashboard.py
│
├── Database
│   └── database_schema.sql
│
├── Web Interface
│   └── templates/
│       ├── login.html
│       └── realtime_dashboard.html
│
├── ML Models
│   └── src/models/ (all files)
│
├── Documentation
│   ├── README_REALTIME_SYSTEM.md
│   ├── SETUP_GUIDE.md
│   ├── QUICK_REFERENCE.md
│   ├── PROJECT_SUMMARY.md
│   └── PRESENTATION_GUIDE.md
│
├── Automation
│   ├── start_system.bat
│   ├── setup_autostart.bat
│   └── test_system.py
│
├── Configuration
│   ├── requirements_realtime.txt
│   └── database_schema.sql
│
└── Data (sample)
    └── data/raw/insider_threat_dataset.csv
```

**Total Size**: ~50 MB (with models and data)

---

## 🎓 FOR ACADEMIC SUBMISSION

### Required Files
1. **Source Code**: All `.py` files in root and `src/`
2. **Documentation**: All `.md` files
3. **Database**: `database_schema.sql`
4. **Configuration**: `requirements_realtime.txt`
5. **Web Interface**: `templates/` folder
6. **Models**: `models/` folder (or training scripts)

### Optional Files
- Sample data: `data/raw/insider_threat_dataset.csv`
- Test scripts: `test_*.py`
- Batch files: `*.bat`

---

## 📝 FILE NAMING CONVENTIONS

- **`realtime_*.py`** - Real-time system components
- **`*_monitor.py`** - Monitoring scripts
- **`*_detector.py`** - Detection scripts
- **`*_dashboard.py`** - Dashboard applications
- **`test_*.py`** - Testing scripts
- **`*.bat`** - Windows batch files
- **`*_GUIDE.md`** - User guides
- **`*_SUMMARY.md`** - Summary documents
- **`README*.md`** - Main documentation

---

## 🔄 VERSION HISTORY

### v1.0 (Current) - Real-time System
- Real-time monitoring with WebSocket
- ML-based behavioral detection
- Production-ready dashboard
- Complete documentation

### v0.9 - Dashboard Development
- Flask dashboard with feedback system
- File upload and analysis
- Search and pagination

### v0.8 - USB Detection
- Advanced device monitoring
- Phone detection via WMI
- Device whitelisting

### v0.7 - ML Pipeline
- Isolation Forest training
- LSTM Autoencoder
- Ensemble model

### v0.6 - Data Generation
- Synthetic dataset creation
- Feature engineering
- Data preprocessing

---

## ✅ FILE CHECKLIST

### Before Submission
- [ ] All Python files have docstrings
- [ ] All batch files have correct paths
- [ ] All documentation is up-to-date
- [ ] Database schema is tested
- [ ] Requirements file is complete
- [ ] Test scripts pass
- [ ] README is comprehensive
- [ ] Presentation guide is ready

### Before Presentation
- [ ] System tested and working
- [ ] Demo files prepared
- [ ] Backup screenshots ready
- [ ] Presentation guide reviewed
- [ ] Q&A preparation done

---

## 📞 QUICK HELP

**Can't find a file?**
- Use Windows search: `Win + S`
- Search by extension: `*.py`, `*.md`, `*.bat`

**Need to edit a file?**
- Python: Use VS Code, PyCharm, or Notepad++
- Markdown: Use VS Code or any text editor
- SQL: Use MySQL Workbench or text editor

**Need to run a file?**
- Python: `python filename.py`
- Batch: Double-click or `filename.bat`
- SQL: `mysql -u root -p < filename.sql`

---

**Total Project Files**: 40+  
**Total Lines of Code**: ~2,630  
**Total Documentation Pages**: ~100  
**Project Status**: ✅ Complete & Production-Ready

---

**Last Updated**: January 2025  
**Version**: 1.0  
**Project**: Cognitive Cyber Defense System - Insider Threat Detection
