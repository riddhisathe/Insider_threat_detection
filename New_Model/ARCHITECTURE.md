# System Architecture - Insider Threat Detection Module

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    COGNITIVE CYBER DEFENSE SYSTEM                │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐          │
│  │   Insider    │  │   Phishing   │  │   Network    │          │
│  │   Threat     │  │  Detection   │  │   Anomaly    │          │
│  │  Detection   │  │    Module    │  │   Detection  │          │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘          │
│         │                  │                  │                   │
│         └──────────────────┴──────────────────┘                  │
│                            │                                      │
│                   ┌────────▼────────┐                           │
│                   │  Fusion Engine  │                           │
│                   │  (Future Work)  │                           │
│                   └────────┬────────┘                           │
│                            │                                      │
│                   ┌────────▼────────┐                           │
│                   │ Admin Dashboard │                           │
│                   └─────────────────┘                           │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📊 Insider Threat Detection Module Architecture

### Data Flow Pipeline

```
┌─────────────┐
│  Raw Logs   │  (CSV/JSONL)
│  5,471      │  - timestamp, event_type, process_name
│  Events     │  - file_path, bytes_transferred, dest_ip
└──────┬──────┘  - outcome, protocol, etc.
       │
       ▼
┌─────────────────────────────────────┐
│  Feature Engineering                │
│  (feature_engineering.py)           │
│                                     │
│  • Temporal aggregation (daily)    │
│  • Behavioral metrics extraction   │
│  • Off-hours detection             │
│  • Anomaly indicators              │
└──────┬──────────────────────────────┘
       │
       ▼
┌─────────────────────────────────────┐
│  Behavioral Features                │
│  60 Records × 15 Features           │
│                                     │
│  • FileAccessFrequency             │
│  • NetworkActivityVolume           │
│  • USBUsageCount                   │
│  • FailedLoginAttempts             │
│  • DataTransferSize                │
│  • OffHoursActivity                │
│  • PrivilegeEscalations            │
│  • TimeOnSensitiveFiles            │
│  • ForeignIPConnections            │
│  • ... and 6 more                  │
└──────┬──────────────────────────────┘
       │
       ├─────────────┬─────────────┐
       │             │             │
       ▼             ▼             ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│ Isolation   │ │    LSTM     │ │   Random    │
│   Forest    │ │ Autoencoder │ │   Forest    │
│             │ │             │ │  (Optional) │
│ Unsupervised│ │ Deep Learn  │ │ Supervised  │
│   30%       │ │    40%      │ │    30%      │
└──────┬──────┘ └──────┬──────┘ └──────┬──────┘
       │               │               │
       └───────────────┴───────────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Ensemble Fusion │
              │  Weighted Avg   │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │  Risk Scores    │
              │    (0 - 1)      │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ Risk Classifier │
              │ Low/Med/High/   │
              │    Critical     │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │ SHAP Explainer  │
              │ Feature Contrib │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │  REST API       │
              │  Flask (5001)   │
              └────────┬────────┘
                       │
                       ▼
              ┌─────────────────┐
              │   Dashboard     │
              │  (Future Work)  │
              └─────────────────┘
```

---

## 🧠 Model Architecture Details

### 1. Isolation Forest
```
Input: [60 × 15] Feature Matrix
       ↓
StandardScaler (normalize)
       ↓
IsolationForest(n_estimators=100, contamination=0.02)
       ↓
Anomaly Scores (0-1)
```

**Purpose:** Detect outliers in behavioral patterns
**Type:** Unsupervised
**Output:** Anomaly probability per record

---

### 2. LSTM Autoencoder
```
Input: [Sequences × 10 × 15]
       ↓
┌─────────────────┐
│    ENCODER      │
│  LSTM(64) →     │
│  LSTM(32)       │
└────────┬────────┘
         │ Latent Space
┌────────▼────────┐
│    DECODER      │
│  RepeatVector   │
│  LSTM(32) →     │
│  LSTM(64) →     │
│  Dense(15)      │
└────────┬────────┘
         │
Reconstruction Error (MSE)
         ↓
Anomaly Scores (0-1)
```

**Purpose:** Learn temporal patterns, detect sequence anomalies
**Type:** Unsupervised Deep Learning
**Output:** Reconstruction error as anomaly score

---

### 3. Ensemble Model
```
IF_Score (0.3) ──┐
                 ├──> Weighted Average ──> Final Score (0-1)
LSTM_Score (0.4) ┘

Final Score ──> Classifier ──> Risk Level
                                 │
                    ┌────────────┼────────────┐
                    │            │            │
                 Low(0-0.3)  Med(0.3-0.5)  High(0.5-0.7)  Critical(0.7-1.0)
```

**Purpose:** Combine multiple detection methods
**Type:** Ensemble
**Output:** Unified risk score + classification

---

## 🔌 API Architecture

### REST Endpoints

```
┌─────────────────────────────────────────┐
│         Flask API (Port 5001)           │
├─────────────────────────────────────────┤
│                                         │
│  GET  /health                           │
│       └─> Health check                  │
│                                         │
│  POST /upload_logs                      │
│       ├─> file: CSV/JSONL              │
│       ├─> organization_id: string      │
│       └─> Save to data/raw/            │
│                                         │
│  POST /analyze_logs                     │
│       ├─> organization_id: string      │
│       ├─> Load logs                    │
│       ├─> Extract features             │
│       ├─> Run models                   │
│       └─> Return risk scores           │
│                                         │
│  GET  /get_alerts                       │
│       ├─> organization_id: string      │
│       ├─> threshold: float             │
│       └─> Return high-risk users       │
│                                         │
│  GET  /employee_profile                 │
│       ├─> employee_id: string          │
│       └─> Return detailed profile      │
│                                         │
└─────────────────────────────────────────┘
```

---

## 📦 Component Diagram

```
┌─────────────────────────────────────────────────────────┐
│                    INSIDER THREAT MODULE                 │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌────────────────────────────────────────────────┐    │
│  │         Data Layer (data/)                     │    │
│  │  ┌──────────┐           ┌──────────┐          │    │
│  │  │   Raw    │           │ Processed│          │    │
│  │  │  Logs    │  ──────>  │ Features │          │    │
│  │  └──────────┘           └──────────┘          │    │
│  └────────────────────────────────────────────────┘    │
│                        │                                │
│  ┌────────────────────▼────────────────────────────┐   │
│  │    Preprocessing Layer (src/preprocessing/)     │   │
│  │  • BehavioralFeatureExtractor                   │   │
│  │  • Temporal aggregation                         │   │
│  │  • Feature engineering                          │   │
│  └────────────────────┬────────────────────────────┘   │
│                       │                                │
│  ┌────────────────────▼────────────────────────────┐   │
│  │       Model Layer (src/models/)                 │   │
│  │  ┌──────────────┐  ┌──────────────┐            │   │
│  │  │ Isolation    │  │    LSTM      │            │   │
│  │  │   Forest     │  │ Autoencoder  │            │   │
│  │  └──────┬───────┘  └──────┬───────┘            │   │
│  │         └──────────────────┘                    │   │
│  │                 │                               │   │
│  │         ┌───────▼────────┐                      │   │
│  │         │    Ensemble    │                      │   │
│  │         │     Model      │                      │   │
│  │         └───────┬────────┘                      │   │
│  └─────────────────┼─────────────────────────────┘    │
│                    │                                   │
│  ┌─────────────────▼─────────────────────────────┐    │
│  │  Explainability Layer (src/explainability/)   │    │
│  │  • SHAP Explainer                             │    │
│  │  • Feature importance                         │    │
│  │  • Human-readable explanations                │    │
│  └─────────────────┬─────────────────────────────┘    │
│                    │                                   │
│  ┌─────────────────▼─────────────────────────────┐    │
│  │         API Layer (src/api/)                  │    │
│  │  • Flask REST API                             │    │
│  │  • JSON request/response                      │    │
│  │  • Multi-organization support                 │    │
│  └───────────────────────────────────────────────┘    │
│                                                        │
└────────────────────────────────────────────────────────┘
```

---

## 🔄 Training Pipeline Flow

```
START
  │
  ▼
┌─────────────────────┐
│ Load Raw Logs       │
│ (5,471 events)      │
└──────┬──────────────┘
       │
       ▼
┌─────────────────────┐
│ Extract Features    │
│ (60 records)        │
└──────┬──────────────┘
       │
       ├──────────────────┐
       │                  │
       ▼                  ▼
┌─────────────┐    ┌─────────────┐
│ Train IF    │    │ Train LSTM  │
│ (30 sec)    │    │ (30 epochs) │
└──────┬──────┘    └──────┬──────┘
       │                  │
       └──────────┬───────┘
                  │
                  ▼
         ┌─────────────────┐
         │ Compute Ensemble│
         │    Scores       │
         └────────┬────────┘
                  │
                  ▼
         ┌─────────────────┐
         │ Classify Risk   │
         │    Levels       │
         └────────┬────────┘
                  │
                  ▼
         ┌─────────────────┐
         │  Save Models    │
         │  Save Results   │
         └────────┬────────┘
                  │
                  ▼
                 END
```

---

## 🌐 Deployment Architecture (Future)

```
┌─────────────────────────────────────────────────────────┐
│                    PRODUCTION DEPLOYMENT                 │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌────────────┐      ┌────────────┐      ┌──────────┐  │
│  │   Nginx    │ ───> │   Flask    │ ───> │  Models  │  │
│  │ (Reverse   │      │    API     │      │  (Disk)  │  │
│  │  Proxy)    │      │ (Gunicorn) │      └──────────┘  │
│  └────────────┘      └────────────┘                     │
│                             │                            │
│                             ▼                            │
│                      ┌────────────┐                      │
│                      │ PostgreSQL │                      │
│                      │  Database  │                      │
│                      └────────────┘                      │
│                                                          │
│  ┌────────────────────────────────────────────────┐     │
│  │           Docker Containers                    │     │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐    │     │
│  │  │ Insider  │  │ Phishing │  │ Network  │    │     │
│  │  │ Threat   │  │ Detection│  │ Anomaly  │    │     │
│  │  └──────────┘  └──────────┘  └──────────┘    │     │
│  └────────────────────────────────────────────────┘     │
│                             │                            │
│                             ▼                            │
│                      ┌────────────┐                      │
│                      │  RabbitMQ  │                      │
│                      │   (Queue)  │                      │
│                      └────────────┘                      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 📊 Data Schema

### Behavioral Features Schema
```
EmployeeID              : string
Date                    : date
Department              : string
LoginTime               : time
LogoutTime              : time
AccessedFiles           : int
FileAccessFrequency     : float
AccessLevel             : string
NetworkActivityVolume   : int (bytes)
USBUsageCount           : int
FailedLoginAttempts     : int
DeviceType              : string
RemoteAccess            : bool
EmailActivityCount      : int
DataTransferSize        : int (bytes)
TimeOnSensitiveFiles    : int
OffHoursActivity        : int
PrivilegeEscalations    : int
ConfigChanges           : int
TotalEvents             : int
UniqueProcesses         : int
ForeignIPConnections    : int
AnomalyScore            : float (0-1)
RiskLevel               : enum (Low/Medium/High/Critical)
```

---

## 🔐 Security Considerations

### Current Implementation
- ✅ No hardcoded credentials
- ✅ Input validation in API
- ✅ Error handling
- ✅ Stateless API design

### Future Enhancements
- 🔲 JWT authentication
- 🔲 Role-based access control (RBAC)
- 🔲 API rate limiting
- 🔲 HTTPS/TLS encryption
- 🔲 Audit logging
- 🔲 Data encryption at rest
- 🔲 Input sanitization
- 🔲 CORS configuration

---

## 📈 Scalability Design

### Current Capacity
- Single-threaded Flask
- In-memory processing
- File-based storage
- Suitable for: 1-10 organizations, <100K events/day

### Scaling Strategy
1. **Horizontal Scaling:** Multiple Flask instances + load balancer
2. **Database:** PostgreSQL with connection pooling
3. **Caching:** Redis for frequent queries
4. **Async Processing:** Celery + RabbitMQ for batch jobs
5. **Microservices:** Separate containers per module
6. **Kubernetes:** Orchestration for auto-scaling

---

## 🎯 Integration Points

### Input Interfaces
- CSV file upload
- JSONL streaming
- REST API (POST /upload_logs)
- Future: Kafka consumer, Syslog listener

### Output Interfaces
- REST API (JSON responses)
- CSV export
- Future: Webhook notifications, SIEM integration, Email alerts

### Inter-Module Communication
- REST API calls
- Message queue (RabbitMQ)
- Shared database
- Event bus (future)

---

## ✅ Architecture Strengths

1. **Modularity:** Clear separation of concerns
2. **Scalability:** Stateless API, containerizable
3. **Extensibility:** Easy to add new models/features
4. **Maintainability:** Clean code, documented
5. **Interoperability:** REST API, standard formats
6. **Explainability:** SHAP integration
7. **Flexibility:** Configurable thresholds, weights

---

## 📝 Architecture Decisions

| Decision | Rationale |
|----------|-----------|
| Flask over FastAPI | Simplicity, wide adoption, easier integration |
| TensorFlow over PyTorch | Better production support, TF Serving |
| Ensemble over single model | Higher accuracy, robustness |
| SHAP over LIME | Better for tree-based models, faster |
| CSV over database (initial) | Simplicity, portability, no setup |
| REST over GraphQL | Simpler, more standard for microservices |

---

This architecture is designed for **enterprise-grade deployment** with **scalability**, **modularity**, and **explainability** as core principles.
