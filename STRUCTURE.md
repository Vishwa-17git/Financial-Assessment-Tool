# Project Structure & File Guide

## 📁 Directory Layout

```
Financial-Health-Assessment-Tool/
│
├── 📄 README.md                           # Main project README
├── 📄 HACKATHON_README.md                 # Judges' guide for hackathon
├── 📄 SOLUTION_DESIGN.md                  # Complete architecture (70+ pages)
├── 📄 Makefile                            # Development commands
├── 📄 setup.py                            # Setup script
├── 📄 docker-compose.yml                  # Docker stack definition
├── .gitignore                             # Git ignore rules
│
│
├── 📂 backend/                            # FastAPI Backend
│   ├── 📄 app.py                          # Main FastAPI application
│   ├── 📄 config.py                       # Configuration management
│   ├── 📄 models.py                       # SQLAlchemy ORM models (14 tables)
│   ├── 📄 requirements.txt                # Python dependencies
│   ├── 📄 .env.example                    # Environment template
│   ├── 📄 Dockerfile                      # Docker image for backend
│   │
│   ├── 📂 services/                       # Business logic layer
│   │   ├── 📄 ai_service.py              # OpenAI GPT-5 integration
│   │   ├── 📄 calculator.py              # Financial ratio calculations
│   │   ├── 📄 risk_engine.py             # Risk detection logic (9 types)
│   │   ├── 📄 data_processor.py          # File parsing & validation
│   │   ├── 📄 encryption.py              # Data encryption (Fernet)
│   │   └── 📄 benchmarking.py            # Industry benchmarking engine
│   │
│   ├── 📂 api/                            # API Endpoints (to be created)
│   │   ├── 📄 auth.py                    # Login, register, refresh token
│   │   ├── 📄 company.py                 # Company profile endpoints
│   │   ├── 📄 upload.py                  # File upload & validation
│   │   ├── 📄 analysis.py                # Analysis results
│   │   ├── 📄 reports.py                 # Report generation
│   │   └── 📄 forecast.py                # Forecasting endpoints
│   │
│   ├── 📂 database/                       # Database layer
│   │   ├── 📄 init_db.py                 # Database initialization
│   │   ├── 📂 migrations/                # Alembic migrations (to be created)
│   │   └── 📂 seeds/                     # Benchmark data seeds
│   │
│   └── 📂 utils/                          # Utilities (to be created)
│       ├── 📄 validators.py              # Input validation
│       ├── 📄 logger.py                  # Logging setup
│       └── 📄 constants.py               # Constants & thresholds
│
│
├── 📂 frontend/                           # React TypeScript Frontend
│   ├── 📄 package.json                   # NPM dependencies
│   ├── 📄 Dockerfile                     # Docker image for frontend
│   ├── 📄 tsconfig.json                  # TypeScript config
│   ├── 📄 tailwind.config.js             # Tailwind CSS config
│   │
│   └── 📂 src/
│       ├── 📂 components/                # React components
│       │   ├── 📄 Dashboard.tsx          # Main dashboard
│       │   ├── 📄 Upload.tsx             # File upload (to be created)
│       │   ├── 📄 Reports.tsx            # Report display (to be created)
│       │   ├── 📄 RiskMatrix.tsx         # Risk visualization (to be created)
│       │   └── 📄 Metrics.tsx            # Metrics display (to be created)
│       │
│       ├── 📂 pages/                     # Page components (to be created)
│       │   ├── 📄 HomePage.tsx
│       │   ├── 📄 DashboardPage.tsx
│       │   ├── 📄 ReportsPage.tsx
│       │   └── 📄 SettingsPage.tsx
│       │
│       ├── 📂 context/                   # React Context API
│       │   ├── 📄 AuthContext.tsx        # Authentication context
│       │   └── 📄 CompanyContext.tsx     # Company data context (to be created)
│       │
│       ├── 📂 services/                  # API client & utilities
│       │   ├── 📄 api.ts                 # Axios API client with JWT
│       │   ├── 📄 reportGenerator.ts     # PDF/Excel export (to be created)
│       │   └── 📄 translator.ts          # Language translation (to be created)
│       │
│       ├── 📂 utils/                     # Utility functions (to be created)
│       │   ├── 📄 formatters.ts          # Number, currency formatting
│       │   ├── 📄 validators.ts          # Input validation
│       │   └── 📄 constants.ts           # UI constants, colors, thresholds
│       │
│       ├── 📂 styles/                    # Global styles (to be created)
│       │   └── 📄 globals.css
│       │
│       └── 📄 App.tsx                    # Root component (to be created)
│
│
├── 📂 docs/                               # Documentation
│   ├── 📄 SOLUTION_DESIGN.md             # Complete architecture
│   ├── 📄 API_SPEC.md                    # REST API documentation
│   ├── 📄 DEPLOYMENT.md                  # Production deployment guide
│   └── 📄 DATABASE.md                    # Database schema docs (to be created)
│
│
└── 📂 scripts/                            # Utility scripts (to be created)
    ├── 📄 seed_data.py                   # Load sample SME data
    ├── 📄 backup_database.sh             # Database backup
    └── 📄 generate_sample_report.py      # Generate sample report
```

## 📋 File Descriptions

### Core Application Files

**Backend:**
- `app.py` - FastAPI instance, middleware setup, error handling
- `config.py` - Configuration management with Pydantic
- `models.py` - SQLAlchemy ORM (14 tables for complete financial tracking)

**Frontend:**
- `Dashboard.tsx` - Main analytics dashboard with health score visualization
- `AuthContext.tsx` - JWT authentication state management
- `api.ts` - Axios client with JWT interceptors

### Business Logic (Services)

**AI & Insights:**
- `ai_service.py` - OpenAI GPT integration with prompt engineering + hallucination prevention
- `calculator.py` - Financial ratio calculations (Current, Debt-to-Equity, DSO, etc.)

**Risk Detection:**
- `risk_engine.py` - Detects 9+ risk types (cash flow, debt spiral, tax exposure, etc.)

**Data Processing:**
- `data_processor.py` - Parses CSV/XLSX/PDF, validates schema, extracts metrics

**Security:**
- `encryption.py` - Fernet encryption at rest, PBKDF2 key derivation

**Benchmarking:**
- `benchmarking.py` - Compares company against industry peers

## 🔌 API Endpoints (To Be Created)

See `docs/API_SPEC.md` for full specification. Key endpoints:

```
POST   /api/auth/login               # User authentication
POST   /api/auth/register            # User registration
POST   /api/company                  # Create company profile
POST   /api/upload                   # Upload financial file
GET    /api/health-score/{id}        # Get health score
GET    /api/metrics/{id}             # Get financial metrics
GET    /api/risks/{id}               # Get detected risks
GET    /api/benchmarks/{id}          # Get industry comparison
POST   /api/report/{id}              # Generate investor report
GET    /api/forecast/{id}            # Get financial forecast
```

## 🔐 Database Schema (14 Tables)

See `models.py` for ORM definitions:
1. `users` - Users (SME owner, accountant, investor, admin)
2. `companies` - Business profiles
3. `financial_uploads` - Uploaded files (encrypted)
4. `financial_metrics` - Calculated ratios
5. `health_scores` - Composite health scores
6. `risk_flags` - Detected risks
7. `reports` - Generated reports
8. `forecasts` - Financial projections
9. `benchmarks` - Industry benchmark data
10+ More supporting tables

## 📝 Configuration Files

- `.env.example` - Template for environment variables
- `docker-compose.yml` - Complete stack (DB, Backend, Frontend)
- `Makefile` - Development commands (make backend-dev, etc.)
- `tsconfig.json` - TypeScript compiler configuration
- `tailwind.config.js` - Tailwind CSS theming

## 🚀 Quick Navigation by Task

**To understand the project:**
1. Read `SOLUTION_DESIGN.md` (complete architecture)
2. Then `HACKATHON_README.md` (judges' guide)

**To set up locally:**
1. Follow steps in `README.md`
2. Or run `quickstart.sh` for Docker

**To make API calls:**
1. See `docs/API_SPEC.md`
2. Check `frontend/src/services/api.ts` for client implementation

**To understand business logic:**
1. Start with `backend/services/calculator.py` (financial ratios)
2. Then `backend/services/risk_engine.py` (risk detection)
3. Then `backend/services/ai_service.py` (AI integration)

**To understand security:**
1. Read Security section in `SOLUTION_DESIGN.md`
2. Check `backend/services/encryption.py`
3. Review Middleware setup in `app.py`

---

**Total Lines of Code (Provided):**
- Backend: ~2,000 lines (services, models, config)
- Frontend: ~500 lines (components, context, API)
- Documentation: ~70,000 words (architectural guidance)
- Configuration: Docker, Makefile, .env, etc.

**Ready to extend with:**
- API endpoints (`api/` folder)
- Additional React components (`components/` folder)
- Database migrations (`database/migrations/`)
- Custom business logic

---

For detailed documentation, see **SOLUTION_DESIGN.md** (the complete system design).
