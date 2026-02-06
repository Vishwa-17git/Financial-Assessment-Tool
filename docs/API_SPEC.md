# API Specification - Financial Health Assessment Tool

Base URL: `http://localhost:8000/api`

## Authentication Endpoints

### POST /auth/login
Register a new user account.

**Request:**
```json
{
  "email": "raj@electricals.com",
  "password": "secure_password_123"
}
```

**Response (200):**
```json
{
  "access_token": "eyJhbGc...",
  "refresh_token": "eyJhbGc...",
  "user": {
    "id": "uuid",
    "email": "raj@electricals.com",
    "full_name": "Raj Kumar",
    "role": "sme_owner",
    "created_at": "2026-02-06T10:30:00Z"
  }
}
```

### POST /auth/register
Register a new user account.

**Request:**
```json
{
  "email": "raj@electricals.com",
  "password": "secure_password_123",
  "full_name": "Raj Kumar"
}
```

**Response (201):**
Same as login response.

### POST /auth/refresh
Refresh access token using refresh token.

**Headers:**
```
Authorization: Bearer {refresh_token}
```

**Response (200):**
```json
{
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

---

## Company Endpoints

### POST /company
Create a new company profile.

**Headers:**
```
Authorization: Bearer {access_token}
Content-Type: application/json
```

**Request:**
```json
{
  "company_name": "Acme Manufacturing",
  "industry_code": "2733",
  "gst_number": "27AAAAA1234Z1Z0",
  "pan_number": "AAAAA1234A"
}
```

**Response (201):**
```json
{
  "id": "uuid",
  "company_name": "Acme Manufacturing",
  "industry_code": "2733",
  "created_at": "2026-02-06T10:30:00Z"
}
```

### GET /company/{company_id}
Get company details.

**Response (200):**
```json
{
  "id": "uuid",
  "company_name": "Acme Manufacturing",
  "industry_code": "2733",
  "gst_number": "27AAAAA1234Z1Z0",
  "financial_year": "2023-24",
  "total_revenue": "50.00",
  "created_at": "2026-02-06T10:30:00Z"
}
```

---

## Upload Endpoints

### POST /upload
Upload financial file (bank statement, GST return, balance sheet).

**Headers:**
```
Authorization: Bearer {access_token}
Content-Type: multipart/form-data
```

**Request:**
```
company_id: {uuid}
file_type: csv | xlsx | pdf
data_type: bank_statement | gst_return | balance_sheet
file: {binary file data}
```

**Response (201):**
```json
{
  "id": "uuid",
  "company_id": "uuid",
  "file_name": "bank_statement_2024.csv",
  "file_type": "csv",
  "data_type": "bank_statement",
  "validation_status": "valid",
  "processed_rows": 847,
  "uploaded_at": "2026-02-06T10:30:00Z"
}
```

### GET /upload/{upload_id}
Get upload details and validation status.

**Response (200):**
```json
{
  "id": "uuid",
  "file_name": "bank_statement_2024.csv",
  "validation_status": "valid",
  "processed_rows": 847,
  "error_details": null,
  "uploaded_at": "2026-02-06T10:30:00Z"
}
```

---

## Analysis Endpoints

### GET /health-score/{company_id}
Get latest health score for company.

**Response (200):**
```json
{
  "id": "uuid",
  "company_id": "uuid",
  "overall_score": 68.0,
  "risk_level": "medium",
  "percentile_rank": 45,
  "components": {
    "liquidity_score": 62.0,
    "profitability_score": 71.0,
    "solvency_score": 65.0,
    "efficiency_score": 68.0,
    "growth_score": 82.0,
    "compliance_score": 70.0
  },
  "industry_average": 70.0,
  "calculation_date": "2026-02-06",
  "created_at": "2026-02-06T10:30:00Z"
}
```

### GET /metrics/{company_id}
Get detailed financial metrics.

**Response (200):**
```json
{
  "id": "uuid",
  "company_id": "uuid",
  "period": "2023-24",
  "total_revenue": "50.00",
  "net_profit": "4.10",
  "current_ratio": 1.2,
  "debt_to_equity": 2.8,
  "gross_margin": 32.0,
  "net_margin": 8.2,
  "dso": 68,
  "dio": 52,
  "dpo": 34,
  "roe": 11.5,
  "created_at": "2026-02-06T10:30:00Z"
}
```

### GET /risks/{company_id}
Get detected financial risks.

**Response (200):**
```json
[
  {
    "id": "uuid",
    "risk_type": "cash_flow_gap",
    "severity": "high",
    "description": "Cash reserves only cover 1.8 months of expenses",
    "recommendation": "Negotiate payment term extension OR secure bridge loan",
    "flag_date": "2026-02-06",
    "resolved": false
  },
  {
    "id": "uuid",
    "risk_type": "debt_spiral",
    "severity": "high",
    "description": "Debt up 22%, profit up only 3%",
    "recommendation": "Reduce discretionary expenses OR increase revenue by 15%",
    "flag_date": "2026-02-06",
    "resolved": false
  }
]
```

### GET /benchmarks/{company_id}
Get industry benchmarking data.

**Response (200):**
```json
{
  "industry_name": "Electrical Equipment Manufacturing",
  "industry_code": "2733",
  "revenue_bracket": "3-5cr",
  "comparison": {
    "metrics": [
      {
        "metric": "current_ratio",
        "company_value": 1.2,
        "benchmark_value": 1.6,
        "deviation_pct": -25.0,
        "percentile": 35,
        "assessment": "Below Average"
      }
    ],
    "overall_position": {
      "percentile": 45,
      "assessment": "Average"
    }
  }
}
```

---

## Report Endpoints

### POST /report/{company_id}
Generate investor-ready report.

**Request:**
```json
{
  "report_type": "executive_summary",
  "export_format": "pdf",
  "language": "en"
}
```

**Response (201):**
```json
{
  "id": "uuid",
  "company_id": "uuid",
  "report_type": "executive_summary",
  "export_format": "pdf",
  "language": "en",
  "pdf_url": "s3://bucket/reports/uuid.pdf",
  "generated_at": "2026-02-06T10:30:00Z"
}
```

### GET /report/{report_id}
Get report content (JSON or download PDF).

**Query Parameters:**
```
?format=json | pdf | xlsx
```

**Response (200):**
```json
{
  "id": "uuid",
  "content": {
    "executive_summary": "...",
    "financial_metrics": {...},
    "health_score": 68,
    "risks": [...],
    "recommendations": [...],
    "benchmarking": {...},
    "forecast": {...}
  }
}
```

---

## Forecast Endpoints

### GET /forecast/{company_id}
Get 12-month financial forecast.

**Response (200):**
```json
{
  "id": "uuid",
  "company_id": "uuid",
  "forecast_type": "cash_flow",
  "months": [
    {
      "month": "2026-03",
      "point_forecast": 280000,
      "lower_bound": 220000,
      "upper_bound": 360000,
      "confidence": 0.78
    },
    {
      "month": "2026-04",
      "point_forecast": 350000,
      "lower_bound": 270000,
      "upper_bound": 450000,
      "confidence": 0.76
    }
  ],
  "created_at": "2026-02-06T10:30:00Z"
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Bad Request",
  "detail": "Invalid file format. Expected CSV, XLSX, or PDF."
}
```

### 401 Unauthorized
```json
{
  "error": "Unauthorized",
  "detail": "Invalid or missing authentication token"
}
```

### 403 Forbidden
```json
{
  "error": "Forbidden",
  "detail": "You don't have permission to access this resource"
}
```

### 404 Not Found
```json
{
  "error": "Not Found",
  "detail": "Company with ID {id} not found"
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal Server Error",
  "detail": "An unexpected error occurred. Please try again later."
}
```

---

## Rate Limiting

All authenticated endpoints are rate limited to **100 requests per minute** per user.

**Headers:**
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 87
X-RateLimit-Reset: 1675769400
```

---

## Data Types

### HealthScore
```json
{
  "id": "uuid",
  "overall_score": 0-100,
  "risk_level": "low|medium|high",
  "percentile_rank": 0-100,
  "components": {
    "liquidity_score": 0-100,
    "profitability_score": 0-100,
    "solvency_score": 0-100,
    "efficiency_score": 0-100,
    "growth_score": 0-100,
    "compliance_score": 0-100
  }
}
```

### RiskFlag
```json
{
  "id": "uuid",
  "risk_type": "cash_flow_gap|debt_spiral|tax_exposure|inventory_risk|...",
  "severity": "low|medium|high|critical",
  "description": "Human-readable description",
  "recommendation": "Specific action to take",
  "flag_date": "YYYY-MM-DD",
  "resolved": boolean
}
```

### FinancialMetrics
```json
{
  "total_revenue": decimal,
  "net_profit": decimal,
  "current_ratio": decimal,
  "debt_to_equity": decimal,
  "gross_margin": decimal,
  "net_margin": decimal,
  "roe": decimal,
  "dso": integer (days),
  "dio": integer (days),
  "dpo": integer (days)
}
```

---

## Implementation Notes

1. All dates in ISO 8601 format (YYYY-MM-DD or ISO 8601 datetime)
2. Currency values in Lakhs (1 Lakh = 100,000 INR)
3. Token expiry: 30 minutes (access), 7 days (refresh)
4. File uploads encrypted at rest, never stored in plaintext
5. All financial data access logged for audit trail

---

See `SOLUTION_DESIGN.md` for complete system overview.
