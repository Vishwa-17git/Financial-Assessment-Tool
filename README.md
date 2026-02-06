# Financial Health Assessment Tool

A complete, production-ready solution for SME financial analysis with AI-powered insights.

## 📋 Structure

```
├── backend/                # FastAPI server
│   ├── app.py             # Main application
│   ├── config.py          # Configuration management
│   ├── models.py          # SQLAlchemy ORM models
│   ├── services/          # Business logic services
│   │   ├── ai_service.py         # OpenAI GPT integration
│   │   ├── calculator.py         # Financial ratio calculations
│   │   ├── risk_engine.py        # Risk detection
│   │   ├── data_processor.py     # File parsing & validation
│   │   ├── encryption.py         # Data encryption
│   │   └── benchmarking.py       # Industry benchmarking
│   ├── api/               # API endpoints
│   ├── database/          # DB migrations
│   └── requirements.txt    # Python dependencies
│
├── frontend/              # React TypeScript application
│   ├── src/
│   │   ├── components/    # React components
│   │   │   ├── Dashboard.tsx
│   │   │   ├── Upload.tsx
│   │   │   └── Reports.tsx
│   │   ├── context/       # Context API (Auth, Company)
│   │   ├── services/      # API client
│   │   └── pages/         # Page components
│   ├── package.json
│   └── tsconfig.json
│
├── docs/                  # Documentation
│   ├── SOLUTION_DESIGN.md # Complete design document
│   ├── API_SPEC.md        # API specification
│   └── DATABASE.md        # Schema documentation
│
└── README.md
```

## 🚀 Quick Start

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your secrets

# Run database migrations
alembic upgrade head

# Start server
uvicorn app:app --reload
```

Server runs on `http://localhost:8000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend runs on `http://localhost:3000`

## 🔧 Configuration

### Environment Variables (Backend)

See `backend/.env.example` for all required environment variables:

- `DATABASE_URL`: PostgreSQL connection string
- `OPENAI_API_KEY`: Your OpenAI API key (for GPT-5 / gpt-4)
- `ENCRYPTION_MASTER_KEY`: 32-byte base64-encoded key for data encryption
- `JWT_SECRET_KEY`: Secret for JWT token signing

### Database

This tool uses **PostgreSQL** with the following models:

- `users`: SME owners, accountants, investors
- `companies`: Business profiles
- `financial_uploads`: Uploaded bank statements, GST returns, balance sheets
- `financial_metrics`: Calculated ratios and metrics
- `health_scores`: Composite health scores (calculated daily)
- `risk_flags`: Detected financial risks
- `reports`: Generated investor-ready reports
- `benchmarks`: Industry benchmark data

Create database:
```sql
createdb financial_health
```

## 📊 Core Features

### 1. Financial Health Score (0-100)
- Composites: Liquidity, Profitability, Solvency, Efficiency, Growth, Compliance
- Weighted calculation with industry normalization
- Risk classification: Low / Medium / High

### 2. Risk Detection
- Cash flow crisis detection
- Debt spiral pattern recognition
- GST/tax under-reporting
- Inventory and receivables risk
- Customer concentration risk

### 3. AI-Powered Insights
- Plain English explanations (no jargon)
- Regional language support (Hindi, Tamil, etc.)
- Prioritized recommendations with projected impact
- Industry-specific contextualization

### 4. Working Capital Optimization
- DSO, DIO, DPO analysis
- Cash conversion cycle optimization
- Specific action items with timelines

### 5. Industry Benchmarking
- Compare against peer cohort
- Percentile ranking
- Identify strengths and weaknesses

### 6. Investor-Ready Reports
- Executive summaries
- Detailed financial analysis
- Risk mitigation roadmaps
- 12-month forecasts

## 🔐 Security

- **Encryption at rest**: Fernet (256-bit symmetric)
- **Encryption in transit**: TLS 1.3
- **Authentication**: JWT with refresh tokens
- **Authorization**: Role-based access control (RBAC)
- **Audit logging**: All data access tracked
- **Data retention**: 7-year policy (India GST compliance)
- **PII protection**: PAN, GSTIN stored encrypted

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## 📈 How to Use (SME Owner Perspective)

1. **Register**: Create account with email
2. **Add Company**: Enter basic business info
3. **Upload Financials**: 
   - Bank statements (CSV/XLSX, last 6 months)
   - GST returns (PDF/XLSX, last 6 months)
   - Balance sheet (optional)
4. **Get Analysis**: System calculates score, detects risks, generates insights
5. **Download Report**: Investor-ready PDF for banks/investors

## 🌍 Multilingual Support

Supported languages:
- 🇬🇧 English
- 🇮🇳 Hindi (हिन्दी)
- 🇮🇳 Tamil (தமிழ்)
- 🇮🇳 Gujarati (ગુજરાતી)
- 🇮🇳 Kannada (ಕನ್ನಡ)
- 🇮🇳 Telugu (తెలుగు)

Enable in settings → Language Preference

## 🏗️ Architecture Highlights

1. **Modular Backend**: Services separated by concern (AI, calculations, risk, processing)
2. **Async Processing**: Large file uploads don't block other users
3. **Stateless APIs**: Easy horizontal scaling
4. **Component-Based Frontend**: Reusable React components
5. **Type Safety**: TypeScript + Pydantic validation
6. **Encryption First**: Financial data never stored in plaintext

## 📊 Sample API Workflow

```
1. POST /api/auth/login
   → Get JWT token

2. POST /api/company
   → Create company profile

3. POST /api/upload
   → Upload bank statement (encrypted)
   
4. GET /api/analysis/{company_id}
   → Triggers background job:
      - Parse file → Extract data
      - Calculate metrics → health_scores
      - Detect risks → risk_flags
      - Generate insights → AI explanations
      
5. GET /api/health-score/{company_id}
   → Returns: {score: 68, risk_level: "medium", components: {...}}
   
6. GET /api/report/{company_id}
   → Get investor-ready report (PDF/XLSX)
```

## 🚦 Status Codes

- `200 OK`: Success
- `201 Created`: Resource created
- `400 Bad Request`: Invalid input
- `401 Unauthorized`: Missing/invalid token
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## 📚 Documentation Files

- **SOLUTION_DESIGN.md**: Complete architecture + feature details
- **API_SPEC.md**: OpenAPI specification (auto-generated from FastAPI)
- **DATABASE.md**: Schema documentation with relationships

## 🔄 CI/CD (Optional)

To add GitHub Actions for automated testing/deployment:

```yaml
# .github/workflows/test.yml
name: Tests
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run backend tests
        run: cd backend && pytest
```

## 🎯 Performance Benchmarks

- File upload + analysis: < 10 seconds for 6-month bank statement
- Report generation: < 5 seconds
- Health score calculation: < 2 seconds
- API response time: < 500ms (p95)

## 🆘 Troubleshooting

### Database Connection Error
```bash
# Check PostgreSQL is running
psql -U postgres -c "SELECT 1"

# Check DATABASE_URL in .env
DATABASE_URL=postgresql://user:password@localhost:5432/financial_health
```

### JWT Token Expired
- Frontend automatically refreshes token using refresh token
- If both expired, user redirected to login

### File Upload Fails
- Check file size < 50 MB
- Check format: CSV, XLSX, or PDF
- Verify column names match expected schema

## 📝 License

This is a hackathon project. Use and modify as needed.

## 🤝 Contributing

For the hackathon:
1. Fork the repo
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📞 Support

For hackathon judges:
- Complete solution design: See `SOLUTION_DESIGN.md`
- Live demo: Run both backend + frontend locally
- Example data: See `backend/database/seeds/sample_data.py` (optional)

---

**Built for the Financial Health Assessment Hackathon**
**Production-ready in 48 hours** ⚡
#   F i n a n c i a l - A s s e s s m e n t - T o o l  
 