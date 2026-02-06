# 🚀 Getting Started: Complete Setup & Run Guide

**Choose your path below:**

---

## ⚡ FASTEST PATH: Run in 60 Seconds (Docker)

### Prerequisites
- Docker Desktop installed
- 4GB RAM available
- Internet connection

### Run It
```bash
# Windows
quickstart.bat

# macOS / Linux
bash quickstart.sh

# (wait 30 seconds for services to start)

# Then open browser:
http://localhost:3000
```

### What Starts
- PostgreSQL on localhost:5432
- FastAPI backend on localhost:8000
- React frontend on localhost:3000

### Stop It
```bash
# Press Ctrl+C in terminal
# Or: docker-compose down
```

---

## 🛠️ DEVELOPMENT PATH: Full Setup (For Implementing Endpoints)

### 1. Clone & Install

```bash
# Backend setup
cd backend
python -m venv venv

# Activate venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt

# Frontend setup
cd ../frontend
npm install
```

### 2. Configure Environment

```bash
cd backend
cp .env.example .env

# Edit .env with your settings:
# - DATABASE_URL=postgresql://user:password@localhost:5432/financial_health
# - OPENAI_API_KEY=sk-...
# - JWT_SECRET_KEY=your-secret-key
# - ENCRYPTION_KEY=your-key
```

### 3. Create Database

```bash
cd backend

# Create PostgreSQL database (requires PostgreSQL running locally)
createdb financial_health

# Run migrations (using init_db.py)
python database/init_db.py
```

### 4. Start Backend

```bash
cd backend
uvicorn app:app --reload --host 0.0.0.0 --port 8000

# Opens at http://localhost:8000
# API docs at http://localhost:8000/docs (Swagger UI)
```

### 5. Start Frontend (new terminal)

```bash
cd frontend
npm run dev

# Opens at http://localhost:3000
```

---

## 📁 Project Structure Quick Reference

```
Financial-Health-Assessment-Tool/
├── backend/                          # Python FastAPI application
│   ├── app.py                       # Main FastAPI app
│   ├── config.py                    # Configuration & secrets
│   ├── models.py                    # SQLAlchemy ORM models (14 tables)
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment variables template
│   │
│   ├── services/                    # Business logic layer
│   │   ├── ai_service.py           # OpenAI/GPT integration with safety
│   │   ├── calculator.py            # Financial ratio calculations
│   │   ├── risk_engine.py           # Risk detection & analysis
│   │   ├── data_processor.py        # CSV/XLSX/PDF parsing
│   │   ├── encryption.py            # Data security & encryption
│   │   └── benchmarking.py          # Industry benchmarking
│   │
│   ├── api/                         # (To be implemented) API endpoints
│   │   ├── auth.py                  # Login, register, refresh
│   │   ├── companies.py             # Company CRUD
│   │   ├── uploads.py               # File upload handling
│   │   └── analysis.py              # Health score, metrics, risks
│   │
│   ├── database/
│   │   └── init_db.py              # Database initialization & seeding
│   │
│   └── Dockerfile                   # Container image
│
├── frontend/                         # React + TypeScript application
│   ├── src/
│   │   ├── components/
│   │   │   ├── Dashboard.tsx        # Main analytics dashboard
│   │   │   ├── Upload.tsx           # (To be implemented)
│   │   │   ├── Reports.tsx          # (To be implemented)
│   │   │   └── Settings.tsx         # (To be implemented)
│   │   │
│   │   ├── context/
│   │   │   └── AuthContext.tsx      # JWT authentication state
│   │   │
│   │   ├── services/
│   │   │   └── api.ts              # Axios client with JWT interceptor
│   │   │
│   │   └── App.tsx                  # Main React app
│   │
│   ├── package.json                 # NPM dependencies
│   ├── Dockerfile                   # Container image
│   └── tsconfig.json               # TypeScript configuration
│
├── docker-compose.yml               # Complete stack (DB + API + Frontend)
├── Makefile                         # Development commands (20+)
├── setup.py                         # Interactive setup script
├── quickstart.sh                    # macOS/Linux: One-command startup
├── quickstart.bat                   # Windows: One-command startup
│
├── JUDGES_GUIDE.md                  # ⭐ START HERE (judges read this)
├── HACKATHON_README.md              # Features & business overview
├── SOLUTION_DESIGN.md               # 70+ page architecture document
├── README.md                         # Project overview
├── STRUCTURE.md                     # File organization guide
│
└── docs/
    ├── API_SPEC.md                  # Complete REST API specification
    └── DEPLOYMENT.md                # AWS/GCP deployment guide
```

---

## 🎯 Key Files by Use Case

### "I want to understand the design"
1. Read: `JUDGES_GUIDE.md` (this explains the win)
2. Read: `SOLUTION_DESIGN.md` (70+ page architecture)
3. Scan: `STRUCTURE.md` (where everything lives)

### "I want to see it running"
1. Run: `bash quickstart.sh` (or `quickstart.bat`)
2. Open: http://localhost:3000 (React frontend)
3. Explore: http://localhost:8000/docs (API documentation)

### "I want to implement more features"
1. Review: `backend/models.py` (database schema)
2. Review: `backend/services/` (business logic)
3. Create: `backend/api/auth.py` (start with auth endpoints)
4. Check: `docs/API_SPEC.md` (what endpoints should do)

### "I want to understand the financial logic"
1. Read: `backend/services/calculator.py` (ratio calculations)
2. Read: `backend/services/risk_engine.py` (risk detection)
3. Reference: `SOLUTION_DESIGN.md` section 3 (features explained)

### "I want to understand the AI integration"
1. Read: `backend/services/ai_service.py` (GPT prompts)
2. Read: `SOLUTION_DESIGN.md` section 4 (prompt engineering + hallucination prevention)

### "I want to understand security"
1. Read: `backend/services/encryption.py` (encryption implementation)
2. Read: `backend/models.py` (encrypted fields)
3. Read: `SOLUTION_DESIGN.md` section 5 (security strategy)

### "I want to deploy"
1. Read: `docs/DEPLOYMENT.md` (AWS/GCP instructions)
2. Run: Docker setup locally first
3. Check: Environment variables in `.env`

---

## 📊 What Each Service Does

### `calculator.py`
**Purpose:** Calculate all financial metrics
**Key Methods:**
- `calculate_liquidity_ratios()` - Current ratio, quick ratio
- `calculate_profitability_ratios()` - Margins, ROA, ROE
- `calculate_solvency_ratios()` - Debt to equity, interest coverage
- `calculate_efficiency_ratios()` - DSO, DIO, DPO, cash cycle
- `calculate_growth_metrics()` - YoY revenue & profit growth
- `calculate_health_score()` - Weighted score (0-100)

**Example:**
```python
from services.calculator import HealthScoreCalculator

metrics = {...}  # Financial data
calculator = HealthScoreCalculator(metrics)
score = calculator.calculate_overall_score()
# Returns: 58 (0-100 scale)
```

### `risk_engine.py`
**Purpose:** Detect 9+ financial risks
**Risks Detected:**
- Cash flow gap (insufficient liquidity)
- Debt spiral (debt growing faster than profit)
- GST/tax exposure (underpayment risk)
- Inventory risk (slow-moving stock)
- Customer concentration (top 3 customers >50%)
- Collection delay (slow receivables)
- Growth stagnation
- Seasonality stress
- Regulatory exposure

**Example:**
```python
from services.risk_engine import RiskEngine

risks = risk_engine.detect_risks(
    metrics=financial_metrics,
    benchmarks=industry_benchmarks
)
# Returns: [RiskFlag(...), RiskFlag(...), ...]
```

### `ai_service.py`
**Purpose:** AI-powered explanations & recommendations
**Key Methods:**
- `explain_health_score()` - Tell story of score
- `contextualize_risks()` - Add industry context
- `generate_recommendations()` - Actionable next steps
- `translate_insight()` - Regional languages (Hindi, Tamil)
- `validate_output()` - Prevent hallucinations

**Example:**
```python
from services.ai_service import AIService

ai = AIService()
explanation = ai.explain_health_score(
    score=58,
    metrics=financial_metrics,
    language="hi"  # Hindi
)
# Returns: "राज जी, आपका बिजनेस ठीक बढ़ रहा है पर..."
```

### `data_processor.py`
**Purpose:** Parse uploaded files
**Key Methods:**
- `process_csv()` - CSV bank statements
- `process_xlsx()` - Excel spreadsheets
- `extract_tables_from_pdf()` - PDF statements
- `validate_bank_statement()` - Check data quality
- `validate_gst_return()` - GST return format
- `extract_financial_metrics()` - Parse into metrics

**Example:**
```python
from services.data_processor import DataProcessor

processor = DataProcessor()
metrics = processor.process_csv("bank_statement.csv")
# Returns: FinancialMetrics object
```

### `encryption.py`
**Purpose:** Encrypt all sensitive data
**Key Methods:**
- `encrypt_field()` - PAN, GSTIN, bank account
- `decrypt_field()` - With audit logging
- `encrypt_file()` - Entire file encryption
- `decrypt_file()` - Access control checked

**Example:**
```python
from services.encryption import EncryptionService

enc = EncryptionService()
encrypted = enc.encrypt_field("3452 3452 3452 3452")  # Account
# Stored as: encrypted bytes
# Decrypted only on authorized access
```

### `benchmarking.py`
**Purpose:** Industry comparison
**Key Methods:**
- `get_benchmark_for_company()` - Industry-specific data
- `compare_metrics()` - Against peer companies
- `get_peer_percentile()` - Where company ranks

**Example:**
```python
from services.benchmarking import BenchmarkingService

bench = BenchmarkingService()
percentile = bench.get_peer_percentile(
    industry="NIC 2733",  # Electrical equipment
    metric="current_ratio",
    value=1.8
)
# Returns: 72 (better than 72% of peers)
```

---

## 🔐 Database Schema at a Glance

| Table | Purpose | Key Fields |
|-------|---------|-----------|
| `users` | SME owners, accountants, investors | email, password_hash, role |
| `companies` | SME businesses | company_name, industry_code, gstin, pan |
| `financial_uploads` | Uploaded files | filename, file_type, status, error_messages |
| `financial_metrics` | Calculated ratios | liquidity, profitability, solvency, efficiency |
| `health_scores` | Overall assessment | score (0-100), component scores, risk_level |
| `risk_flags` | Detected issues | risk_type, severity, metric_value, threshold |
| `reports` | Generated output | report_type, content (JSON), generated_at |
| `forecasts` | Predictions | forecast_type, projected_values (JSON) |
| `benchmarks` | Industry data | industry_code, metric_values (JSON), revenue_bracket |

---

## 🧪 Testing the API

### Using Swagger UI (Auto-generated)
```
http://localhost:8000/docs
```
Click any endpoint to test it interactively.

### Using curl
```bash
# Get health status
curl http://localhost:8000/health

# Login (once auth endpoints are implemented)
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password"}'
```

### Using Postman
1. Download Postman
2. Import: `docs/API_SPEC.md` as OpenAPI spec
3. Test each endpoint

---

## 🐛 Troubleshooting

### Docker containers won't start
```bash
# Check what's wrong
docker-compose logs

# Clean slate
docker-compose down --volumes
bash quickstart.sh
```

### Port already in use
```bash
# Change ports in docker-compose.yml:
# Change 3000:3000 to 3001:3000 for frontend
# Change 8000:8000 to 8001:8000 for backend
# etc.
```

### Database connection error
```bash
# Make sure PostgreSQL is running and accessible
# Check your .env file DATABASE_URL is correct
# Run migrations:
cd backend
python database/init_db.py
```

### OpenAI API key issue
```bash
# Get from: https://platform.openai.com/api-keys
# Add to .env:
OPENAI_API_KEY=sk-...
```

### Frontend shows blank page
```bash
# Check console (F12) for errors
# Restart frontend:
cd frontend
npm run dev
```

---

## 📚 Next Steps by Role

### **If you're a Judge**
1. Read: `JUDGES_GUIDE.md`
2. Run: `bash quickstart.sh`
3. Test: Upload CSV file at http://localhost:3000
4. Review: Backend code in `backend/services/`
5. Evaluate: Against innovation, feasibility, impact criteria

### **If you're a Developer (Continuing)**
1. Read: `SOLUTION_DESIGN.md` (understand vision)
2. Review: `backend/models.py` (data structure)
3. Implement: `backend/api/auth.py` (start here)
4. Reference: `docs/API_SPEC.md` (API contracts)
5. Test: Using `http://localhost:8000/docs` Swagger UI
6. Build: React pages (Upload, Reports, Settings)

### **If you're Deploying**
1. Read: `docs/DEPLOYMENT.md`
2. Prepare: Cloud account (AWS/GCP/Azure)
3. Set up: Database (managed PostgreSQL)
4. Deploy: Backend (container)
5. Deploy: Frontend (CDN)
6. Configure: Environment variables
7. Test: Live endpoints

### **If you're Extending Features**
1. Understand: Current architecture in `SOLUTION_DESIGN.md` #2
2. Design: New feature using same patterns
3. Create: SQLAlchemy model if needed (`models.py`)
4. Implement: Service logic (`services/`)
5. Create: API endpoint (`api/`)
6. Test: Via Swagger UI
7. Update: `docs/API_SPEC.md` with endpoint

---

## ✅ Verification Checklist

After setup, verify everything works:

```bash
# 1. Backend runs
curl http://localhost:8000/health
# Should return: {"status":"ok"}

# 2. API docs available
# Open browser: http://localhost:8000/docs
# Should show Swagger UI with endpoints

# 3. Frontend loads
# Open browser: http://localhost:3000
# Should show React app (login page)

# 4. Database connected
# Check: backend logs for "Database connected"

# 5. Services available
# Import in Python: from services.calculator import HealthScoreCalculator
# Should work without error
```

---

## 📞 Common Commands

```bash
# Start everything (Docker)
bash quickstart.sh

# Stop everything
docker-compose down

# View logs
docker-compose logs -f

# Restart a service
docker-compose restart backend
docker-compose restart frontend
docker-compose restart db

# Reset database
docker-compose down -v
docker-compose up db

# Run tests (once implemented)
cd backend && pytest
cd frontend && npm test

# Format code
cd backend && black .
cd frontend && npm run format
```

---

**All set!** Start with `bash quickstart.sh` and enjoy. 🚀

For questions, see JUDGES_GUIDE.md (overview) or SOLUTION_DESIGN.md (deep dive).
