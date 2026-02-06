from sqlalchemy import Column, String, Integer, Float, DateTime, Boolean, LargeBinary, JSON, Text, ForeignKey, DECIMAL, Date
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255))
    role = Column(String(50), default="sme_owner")  # sme_owner, accountant, investor, admin
    language_preference = Column(String(10), default="en")
    is_active = Column(Boolean, default=True)
    last_login = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    companies = relationship("Company", back_populates="user")

class Company(Base):
    __tablename__ = "companies"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    company_name = Column(String(255), nullable=False)
    industry_code = Column(String(10))  # NIC code
    financial_year = Column(String(10))
    total_assets = Column(DECIMAL(15, 2))
    total_revenue = Column(DECIMAL(15, 2))
    registration_date = Column(DateTime)
    gst_number = Column(String(15), unique=True, nullable=True)
    pan_number = Column(String(10), unique=True, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="companies")
    uploads = relationship("FinancialUpload", back_populates="company", cascade="all, delete-orphan")
    metrics = relationship("FinancialMetrics", back_populates="company", cascade="all, delete-orphan")
    health_scores = relationship("HealthScore", back_populates="company", cascade="all, delete-orphan")
    risk_flags = relationship("RiskFlag", back_populates="company", cascade="all, delete-orphan")
    reports = relationship("Report", back_populates="company", cascade="all, delete-orphan")

class FinancialUpload(Base):
    __tablename__ = "financial_uploads"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String(36), ForeignKey("companies.id"), nullable=False)
    file_name = Column(String(255))
    file_type = Column(String(10))  # csv, xlsx, pdf
    data_type = Column(String(50))  # bank_statement, gst_return, balance_sheet
    raw_data = Column(LargeBinary)  # Encrypted file blob
    processed_rows = Column(Integer)
    validation_status = Column(String(20), default="pending")  # pending, valid, error
    error_details = Column(JSON)
    uploaded_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    company = relationship("Company", back_populates="uploads")

class FinancialMetrics(Base):
    __tablename__ = "financial_metrics"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String(36), ForeignKey("companies.id"), nullable=False)
    period = Column(String(10))  # FY 2023-24
    metric_date = Column(Date)
    
    # Revenue & P&L
    total_revenue = Column(DECIMAL(15, 2))
    gross_profit = Column(DECIMAL(15, 2))
    operating_profit = Column(DECIMAL(15, 2))
    net_profit = Column(DECIMAL(15, 2))
    
    # Assets & Liabilities
    current_assets = Column(DECIMAL(15, 2))
    current_liabilities = Column(DECIMAL(15, 2))
    inventory = Column(DECIMAL(15, 2))
    receivables = Column(DECIMAL(15, 2))
    cash_balance = Column(DECIMAL(15, 2))
    total_debt = Column(DECIMAL(15, 2))
    
    # Calculated Ratios
    current_ratio = Column(DECIMAL(5, 2))
    quick_ratio = Column(DECIMAL(5, 2))
    debt_to_equity = Column(DECIMAL(5, 2))
    gross_margin = Column(DECIMAL(5, 2))
    net_margin = Column(DECIMAL(5, 2))
    roa = Column(DECIMAL(5, 2))
    roe = Column(DECIMAL(5, 2))
    days_sales_outstanding = Column(Integer)  # DSO
    days_inventory_outstanding = Column(Integer)  # DIO
    
    # Tax & Compliance
    gst_paid = Column(DECIMAL(15, 2))
    tds_paid = Column(DECIMAL(15, 2))
    interest_paid = Column(DECIMAL(15, 2))
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    company = relationship("Company", back_populates="metrics")

class HealthScore(Base):
    __tablename__ = "health_scores"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String(36), ForeignKey("companies.id"), nullable=False)
    calculation_date = Column(Date)
    
    # Component scores
    overall_score = Column(DECIMAL(3, 1))  # 0-100
    liquidity_score = Column(DECIMAL(3, 1))
    profitability_score = Column(DECIMAL(3, 1))
    solvency_score = Column(DECIMAL(3, 1))
    efficiency_score = Column(DECIMAL(3, 1))
    growth_score = Column(DECIMAL(3, 1))
    compliance_score = Column(DECIMAL(3, 1))
    
    # Risk assessment
    risk_level = Column(String(20))  # low, medium, high
    industry_average = Column(DECIMAL(3, 1))
    percentile_rank = Column(Integer)  # 0-100
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    company = relationship("Company", back_populates="health_scores")

class RiskFlag(Base):
    __tablename__ = "risk_flags"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String(36), ForeignKey("companies.id"), nullable=False)
    risk_type = Column(String(50))  # cash_flow_gap, debt_spiral, tax_exposure
    severity = Column(String(10))  # low, medium, high, critical
    description = Column(Text)
    metric_value = Column(DECIMAL(15, 4))
    threshold = Column(DECIMAL(15, 4))
    recommendation = Column(Text)
    ai_explanation = Column(Text)
    flag_date = Column(Date)
    resolved = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    company = relationship("Company", back_populates="risk_flags")

class Report(Base):
    __tablename__ = "reports"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    company_id = Column(String(36), ForeignKey("companies.id"), nullable=False)
    report_type = Column(String(50))  # executive_summary, detailed, investor_ready
    period_start = Column(Date)
    period_end = Column(Date)
    content = Column(JSON)  # Full report data
    pdf_url = Column(String(500))  # S3 path if exported
    export_format = Column(String(20))  # pdf, xlsx, html
    language = Column(String(10), default="en")  # en, hi
    generated_at = Column(DateTime, default=datetime.utcnow)
    shared_with = Column(JSON)  # Array of email recipients
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    company = relationship("Company", back_populates="reports")

class Benchmark(Base):
    __tablename__ = "benchmarks"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    industry_code = Column(String(10))  # NIC code
    industry_name = Column(String(200))
    revenue_bracket = Column(String(50))  # >1cr, 1-5cr, 5-25cr
    year_end = Column(Integer)  # Financial year
    
    # Average metrics
    avg_current_ratio = Column(DECIMAL(5, 2))
    avg_debt_to_equity = Column(DECIMAL(5, 2))
    avg_gross_margin = Column(DECIMAL(5, 2))
    avg_net_margin = Column(DECIMAL(5, 2))
    avg_roe = Column(DECIMAL(5, 2))
    avg_dso = Column(Integer)
    
    company_count = Column(Integer)
    data_source = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)
