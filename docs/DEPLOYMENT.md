# Financial Health Assessment Tool - Deployment Guide

## Production Deployment Checklist

### Pre-Deployment

- [ ] Database: PostgreSQL 14+
- [ ] Environment: Python 3.11, Node 18+
- [ ] Secrets: OPENAI_API_KEY, JWT_SECRET_KEY, ENCRYPTION_MASTER_KEY
- [ ] SSL/TLS Certificate (for HTTPS)
- [ ] Monitoring: Sentry setup
- [ ] Backups: PostgreSQL automated backups

### Backend Deployment (AWS / GCP Cloud Run)

```bash
# Build Docker image
cd backend
docker build -t financial-health-api:1.0.0 .

# Push to container registry
docker tag financial-health-api:1.0.0 \
  gcr.io/your-project/financial-health-api:1.0.0
docker push gcr.io/your-project/financial-health-api:1.0.0

# Deploy to Cloud Run
gcloud run deploy financial-health-api \
  --image gcr.io/your-project/financial-health-api:1.0.0 \
  --platform managed \
  --region us-central1 \
  --set-env-vars DATABASE_URL=$DATABASE_URL \
  --set-env-vars OPENAI_API_KEY=$OPENAI_API_KEY \
  --set-env-vars JWT_SECRET_KEY=$JWT_SECRET_KEY \
  --set-env-vars ENCRYPTION_MASTER_KEY=$ENCRYPTION_MASTER_KEY
```

### Frontend Deployment (Vercel / Netlify)

```bash
# Build
cd frontend
npm run build

# Deploy to Vercel
vercel --prod

# Or Netlify
netlify deploy --prod
```

### Database Setup (AWS RDS PostgreSQL)

```bash
# Create RDS instance
aws rds create-db-instance \
  --db-instance-identifier financial-health-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --engine-version 15 \
  --master-username healthcare \
  --master-user-password [SECURE_PASSWORD] \
  --allocated-storage 100

# Run migrations
python backend/database/init_db.py
alembic upgrade head
```

### Domain & SSL

```bash
# CloudFlare setup
1. Add domain to CloudFlare
2. Set API -> Cloud Run endpoint
3. Enable SSL/TLS (Full mode)
4. Enable automatic HTTPS redirect
```

### Monitoring & Logging

```bash
# Sentry (Error Tracking)
export SENTRY_DSN=https://[key]@[project].ingest.sentry.io/[id]

# CloudLogging (GCP)
gcloud logging read "resource.type=cloud_run_revision" \
  --limit 50 --format json
```

### Security Hardening

- [ ] Enable WAF (Web Application Firewall)
- [ ] Set up DDoS protection
- [ ] Enable database encryption at rest
- [ ] Implement rate limiting (CloudFlare or application-level)
- [ ] Set up IP whitelisting for sensitive endpoints
- [ ] Enable audit logging on database
- [ ] Implement automated backups (daily, 30-day retention)
- [ ] Use secrets manager for all credentials

### Performance Optimization

- [ ] Enable CDN for static assets (Frontend)
- [ ] Database connection pooling (PgBouncer)
- [ ] Redis cache for benchmark queries
- [ ] Compress API responses (gzip)
- [ ] Set up query monitoring with pg_stat_statements

### Health Checks

```bash
# Backend health
curl https://api.yourdomain.com/health

# Database connectivity
psql -h [RDS_ENDPOINT] -U healthcare -d financial_health -c "SELECT 1"

# API functionality
curl -X POST https://api.yourdomain.com/api/auth/login
```

---

## Local Development to Production Path

```
Local Development (Laptop)
  ↓
Docker Compose (Staging)
  ↓
Cloud Run (Staging Environment)
  ↓
Production Deployment
```

## Rollback Strategy

```bash
# If deployment fails, rollback to previous revision:
gcloud run services update-traffic financial-health-api \
  --to-revisions PREVIOUS_REVISION_ID=100
```

## Scaling Considerations

- **Database**: RDS read replicas for analytics queries
- **Backend**: Cloud Run autoscales based on CPU/memory
- **Frontend**: CDN caching for static assets
- **File Storage**: Cloud Storage (GCS) for uploaded documents
- **Job Queue**: Cloud Tasks for async analysis jobs

## Cost Estimation (Monthly)

| Service | Tier | Cost |
|---------|------|------|
| Cloud Run | 1M requests | $100 |
| Cloud SQL (PostgreSQL) | db.t3.micro | $50 |
| Cloud Storage (uploads) | 1TB buffer | $20 |
| CDN (Cloudflare) | Free tier | $0+ |
| **Total** | **Startup** | **~$170+** |

---

See README.md for development setup.
