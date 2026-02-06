"""
Database initialization script for Financial Health Assessment Tool
"""

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from models import Base
from config import settings
from datetime import datetime
from decimal import Decimal

def init_database():
    """Initialize database schema and seed benchmark data"""
    
    # Create engine
    engine = create_engine(settings.database_url, pool_pre_ping=True)
    
    # Create all tables
    Base.metadata.create_all(engine)
    print("✅ Database tables created")
    
    # Seed benchmark data
    seed_benchmarks(engine)
    
    print("✅ Database initialization complete")


def seed_benchmarks(engine):
    """Seed industry benchmark data"""
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    # Check if benchmarks already exist
    existing = session.execute(
        text("SELECT COUNT(*) FROM benchmarks")
    ).scalar()
    
    if existing > 0:
        print("ℹ️  Benchmarks already seeded")
        return
    
    # Sample benchmarks for Indian industries
    benchmarks = [
        {
            'industry_code': '2733',
            'industry_name': 'Electrical Equipment Manufacturing',
            'revenue_bracket': '1-5cr',
            'year_end': 2024,
            'avg_current_ratio': Decimal('1.6'),
            'avg_debt_to_equity': Decimal('1.8'),
            'avg_gross_margin': Decimal('28.0'),
            'avg_net_margin': Decimal('8.5'),
            'avg_roe': Decimal('12.0'),
            'avg_dso': 52,
            'company_count': 45,
            'data_source': 'ministry_msme'
        },
        {
            'industry_code': '2733',
            'industry_name': 'Electrical Equipment Manufacturing',
            'revenue_bracket': '5-25cr',
            'year_end': 2024,
            'avg_current_ratio': Decimal('1.8'),
            'avg_debt_to_equity': Decimal('1.6'),
            'avg_gross_margin': Decimal('32.0'),
            'avg_net_margin': Decimal('10.0'),
            'avg_roe': Decimal('14.0'),
            'avg_dso': 48,
            'company_count': 78,
            'data_source': 'ministry_msme'
        },
        {
            'industry_code': '4711',
            'industry_name': 'Retail Trade - Groceries & Food',
            'revenue_bracket': '1-5cr',
            'year_end': 2024,
            'avg_current_ratio': Decimal('1.4'),
            'avg_debt_to_equity': Decimal('1.5'),
            'avg_gross_margin': Decimal('22.0'),
            'avg_net_margin': Decimal('3.0'),
            'avg_roe': Decimal('8.0'),
            'avg_dso': 5,
            'company_count': 120,
            'data_source': 'ministry_msme'
        },
    ]
    
    for benchmark_data in benchmarks:
        # Insert using raw SQL to avoid ORM complexity
        try:
            session.execute(
                text("""
                    INSERT INTO benchmarks 
                    (industry_code, industry_name, revenue_bracket, year_end,
                     avg_current_ratio, avg_debt_to_equity, avg_gross_margin,
                     avg_net_margin, avg_roe, avg_dso, company_count, data_source)
                    VALUES (:ic, :in, :rb, :ye, :cr, :de, :gm, :nm, :roe, :dso, :cc, :ds)
                """),
                {
                    'ic': benchmark_data['industry_code'],
                    'in': benchmark_data['industry_name'],
                    'rb': benchmark_data['revenue_bracket'],
                    'ye': benchmark_data['year_end'],
                    'cr': benchmark_data['avg_current_ratio'],
                    'de': benchmark_data['avg_debt_to_equity'],
                    'gm': benchmark_data['avg_gross_margin'],
                    'nm': benchmark_data['avg_net_margin'],
                    'roe': benchmark_data['avg_roe'],
                    'dso': benchmark_data['avg_dso'],
                    'cc': benchmark_data['company_count'],
                    'ds': benchmark_data['data_source'],
                }
            )
        except Exception as e:
            print(f"⚠️  Could not seed benchmark: {e}")
    
    session.commit()
    session.close()
    
    print(f"✅ Seeded {len(benchmarks)} industry benchmarks")


if __name__ == '__main__':
    init_database()
