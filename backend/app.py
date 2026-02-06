from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import csv
import io
from config import settings

# Initialize FastAPI app
app = FastAPI(
    title="Financial Health Assessment Tool",
    description="AI-powered financial analysis for SMEs",
    version="1.0.0",
    docs_url="/api/docs" if settings.debug else None
)

# Security Middleware
# app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.allowed_origins)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "Financial Health Assessment Tool API",
        "docs": "/api/docs" if settings.debug else "N/A"
    }

# CSV Upload endpoint
@app.post("/api/upload")
async def upload_csv(file: UploadFile = File(...)):
    """
    Upload and process CSV file with financial data
    """
    try:
        if not file.filename.endswith('.csv'):
            return JSONResponse(
                status_code=400,
                content={"error": "File must be a CSV file"}
            )
        
        # Read the file content
        content = await file.read()
        
        # Parse CSV
        csv_stream = io.StringIO(content.decode('utf-8'))
        reader = csv.DictReader(csv_stream)
        
        rows = list(reader)
        if not rows:
            return JSONResponse(
                status_code=400,
                content={"error": "CSV file is empty"}
            )
        
        # Simple financial health calculation from CSV data
        # This is a basic implementation - enhance as needed
        total_revenue = 0
        total_profit = 0
        total_assets = 0
        total_liabilities = 0
        
        for row in rows:
            try:
                if 'revenue' in row and row['revenue']:
                    total_revenue += float(row['revenue'])
                if 'netprofit' in row and row['netprofit']:
                    total_profit += float(row['netprofit'])
                if 'currentassets' in row and row['currentassets']:
                    total_assets += float(row['currentassets'])
                if 'currentliabilities' in row and row['currentliabilities']:
                    total_liabilities += float(row['currentliabilities'])
            except (ValueError, TypeError):
                continue
        
        # Calculate health score (0-100)
        health_score = 70  # Base score
        
        # Adjust based on profitability
        if total_revenue > 0:
            profit_margin = (total_profit / total_revenue) * 100
            health_score += min(20, profit_margin / 5)
        
        # Adjust based on liquidity
        if total_liabilities > 0:
            liquidity_ratio = total_assets / total_liabilities
            if liquidity_ratio > 1.5:
                health_score += 5
        
        health_score = min(100, max(0, health_score))
        
        # Determine risk level
        if health_score >= 70:
            risk_level = "low"
        elif health_score >= 50:
            risk_level = "medium"
        else:
            risk_level = "high"
        
        return {
            "health_score": int(health_score),
            "risk_level": risk_level,
            "percentile": min(100, int(health_score * 1.3)),
            "components": {
                "liquidity": int(min(100, (total_assets / total_liabilities * 50) if total_liabilities > 0 else 75)),
                "profitability": int(min(100, (total_profit / total_revenue * 100) * 10) if total_revenue > 0 else 65),
                "solvency": int(min(100, 80)),
                "efficiency": int(min(100, 72)),
                "growth": int(min(100, 78)),
            },
            "records_processed": len(rows),
            "filename": file.filename
        }
    
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={"error": f"Processing error: {str(e)}"}
        )

# API Routes (will be imported)
# TODO: Import routers from auth, api, services modules

# Error handler
@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc) if settings.debug else "Unknown error"
        }
    )

if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )
