#!/usr/bin/env python3
"""
Sample Data Loader for Financial Health Assessment Tool

This script creates realistic sample data for testing and demos.
Usage: python demo_data.py
"""

import json
from datetime import datetime, timedelta
import random

# Sample companies and financial data
SAMPLE_COMPANIES = [
    {
        "name": "Raj Kumar's Retail Electronics",
        "industry_code": "NIC 4711",  # Retail trade
        "industry_name": "Retail Trade",
        "gst_number": "27AABCT1234H1Z5",
        "pan_number": "AABCT1234H",
        "monthly_expenses": 250000,
        "description": "Electronics retail store in Mumbai with 5 branches"
    },
    {
        "name": "Priya Foods Manufacturing",
        "industry_code": "NIC 1011",  # Food processing
        "industry_name": "Food Processing",
        "gst_number": "27AABCU5678J1Z5",
        "pan_number": "AABCU5678J",
        "monthly_expenses": 500000,
        "description": "Small food manufacture & packaged snacks"
    },
    {
        "name": "Summit Engineering Solutions",
        "industry_code": "NIC 2733",  # Electrical equipment manufacturing
        "industry_name": "Electrical Equipment",
        "gst_number": "27AABCV9012K1Z5",
        "pan_number": "AABCV9012K",
        "monthly_expenses": 750000,
        "description": "Small electrical component manufacturer"
    },
]

# Financial data for each company
def generate_financial_metrics(company_name):
    """Generate realistic financial metrics for a company"""
    
    if "Retail" in company_name:
        metrics = {
            "revenue_last_year": 2500000,  # 25 lakh
            "revenue_current_year": 2950000,  # 29.5 lakh (18% growth)
            "profit_last_year": 450000,
            "profit_current_year": 590000,  # 31% growth
            "cash_available": 180000,
            "accounts_receivable": 120000,
            "inventory": 450000,
            "total_assets": 1200000,
            "accounts_payable": 200000,
            "short_term_debt": 150000,
            "long_term_debt": 300000,
            "interest_expense": 25000,
            "tax_liability": 80000,
            "gst_owed": 45000,
            "top_customer_percentage": 12,  # Diverse customer base
            "average_receivables_days": 28,
            "inventory_days": 45,
            "payables_days": 35,
        }
    elif "Foods" in company_name:
        metrics = {
            "revenue_last_year": 3200000,
            "revenue_current_year": 3100000,  # -3% growth (concern)
            "profit_last_year": 320000,
            "profit_current_year": 180000,  # -44% decline (concern)
            "cash_available": 120000,  # LOW
            "accounts_receivable": 450000,  # HIGH
            "inventory": 850000,  # HIGH (slow-moving)
            "total_assets": 2200000,
            "accounts_payable": 600000,
            "short_term_debt": 400000,  # HIGH
            "long_term_debt": 800000,  # VERY HIGH
            "interest_expense": 85000,  # High due to debt
            "tax_liability": 120000,  # GST due
            "gst_owed": 180000,  # CRITICAL: unpaid GST
            "top_customer_percentage": 42,  # Concentration risk
            "average_receivables_days": 60,  # SLOW collections
            "inventory_days": 90,  # SLOW movement
            "payables_days": 50,
        }
    else:  # Engineering
        metrics = {
            "revenue_last_year": 4500000,
            "revenue_current_year": 5200000,  # 15.5% growth
            "profit_last_year": 675000,
            "profit_current_year": 780000,  # 15.5% growth
            "cash_available": 400000,
            "accounts_receivable": 800000,
            "inventory": 600000,
            "total_assets": 3500000,
            "accounts_payable": 350000,
            "short_term_debt": 300000,
            "long_term_debt": 1000000,
            "interest_expense": 75000,
            "tax_liability": 150000,
            "gst_owed": 80000,
            "top_customer_percentage": 35,  # Moderate concentration
            "average_receivables_days": 45,
            "inventory_days": 50,
            "payables_days": 40,
        }
    
    return metrics


def calculate_health_score_output(company_name, metrics):
    """Generate comprehensive health score output"""
    
    if "Foods" in company_name:
        # Foods company in distress
        return {
            "overall_score": 32,  # Poor
            "risk_level": "CRITICAL",
            "components": {
                "liquidity": 28,
                "profitability": 25,
                "solvency": 15,
                "efficiency": 35,
                "growth": 18,
                "compliance": 45
            },
            "narrative_english": "This business is under severe financial stress. Rapid profit decline, high debt burden, and slowing sales indicate structural problems. Immediate action required to avoid insolvency.",
            "narrative_hindi": "यह बिजनेस गंभीर वित्तीय संकट में है। मुनाफा तेजी से गिर रहा है, कर्ज बहुत अधिक है। अगले 3 महीने में नकदी खत्म हो सकती है। तुरंत कर्ज कम करो और नई प्रक्रियाएं शुरू करो।",
            "risks_detected": [
                {
                    "type": "DEBT_SPIRAL",
                    "severity": "CRITICAL",
                    "description": "Debt growing 18% while profit declining 44%. Unsustainable debt service.",
                    "recommendation": "Reduce debt by 20% within 6 months or face cash flow crisis"
                },
                {
                    "type": "GST_EXPOSURE",
                    "severity": "CRITICAL",
                    "description": "₹1.8 lakh GST outstanding (4.6% of annual revenue)",
                    "recommendation": "Pay immediately to avoid penalties and seizure"
                },
                {
                    "type": "CASH_FLOW_GAP",
                    "severity": "HIGH",
                    "description": "Cash covers only 3.6 days of expenses",
                    "recommendation": "Accelerate receivables collection (currently 60 days)"
                },
                {
                    "type": "SLOW_RECEIVABLES",
                    "severity": "HIGH",
                    "description": "Collecting from customers in 60 days (normal is 28-35)",
                    "recommendation": "Offer 2% discount for payment within 10 days"
                },
                {
                    "type": "HIGH_INVENTORY",
                    "severity": "HIGH",
                    "description": "Inventory sitting 90 days (should be 50-60)",
                    "recommendation": "Clearance sale for slow-moving items"
                },
                {
                    "type": "CUSTOMER_CONCENTRATION",
                    "severity": "MEDIUM",
                    "description": "42% revenue from top customer (above 30% risk threshold)",
                    "recommendation": "Diversify customer base to reduce revenue volatility"
                }
            ],
            "recommendations": [
                {
                    "priority": 1,
                    "action": "Pay GST dues immediately",
                    "impact": "Avoid legal action and penalties",
                    "effort": "High (need ₹1.8L cash)",
                    "timeline": "This month"
                },
                {
                    "priority": 2,
                    "action": "Reduce long-term debt by 25%",
                    "impact": "Reduce monthly interest from 7.1% to 5.3% of revenue",
                    "effort": "High",
                    "timeline": "6 months"
                },
                {
                    "priority": 3,
                    "action": "Collect outstanding receivables faster",
                    "impact": "Release ₹4.5L cash that's locked up",
                    "effort": "Medium",
                    "timeline": "6 weeks"
                },
                {
                    "priority": 4,
                    "action": "Run inventory clearance",
                    "impact": "Convert ₹2.5L slow inventory to cash",
                    "effort": "Medium",
                    "timeline": "8 weeks"
                }
            ],
            "forecast_3months": {
                "revenue_3m": 755000,
                "profit_3m": -45000,  # Loss
                "cash_position_3m": -120000,  # Cash crisis
                "probability": "70%"
            },
            "forecast_12months": {
                "revenue_12m": 2800000,
                "profit_12m": 100000,  # Turn profitable with actions
                "cash_position_12m": 800000,  # Recovery
                "probability": "40%",
                "conditions": "Only if recommendations are implemented NOW"
            },
            "investor_readiness": "NOT READY - Requires 6-12 months restructuring",
            "bank_loan_probability": "10%",
            "suggested_next_step": "Meet accountant + banker within 1 week to restructure debt"
        }
    
    elif "Retail" in company_name:
        # Retail company in good shape
        return {
            "overall_score": 72,  # Good
            "risk_level": "LOW",
            "components": {
                "liquidity": 78,
                "profitability": 75,
                "solvency": 65,
                "efficiency": 80,
                "growth": 85,
                "compliance": 68
            },
            "narrative_english": "Your retail business is performing well with strong growth (18% YoY) and healthy margins (20%). Strong inventory turnover and customer base. Debt is moderate and manageable.",
            "narrative_hindi": "आपका बिजनेस अच्छी तरह चल रहा है। 18% वृद्धि, अच्छे मुनाफे, तेजी से बिक्री होना। कर्ज भी संभालने लायक है।",
            "risks_detected": [
                {
                    "type": "MODERATE_SOLVENCY",
                    "severity": "LOW",
                    "description": "Debt-to-equity ratio of 1.2 (acceptable but could be lower)",
                    "recommendation": "Consider paying off debt gradually - you have cash"
                }
            ],
            "recommendations": [
                {
                    "priority": 1,
                    "action": "Maintain current growth momentum",
                    "impact": "At 18% growth, revenue reaches 50L by year-end",
                    "effort": "Low (already working)",
                    "timeline": "Ongoing"
                },
                {
                    "priority": 2,
                    "action": "Simple debt repayment: 50K/month",
                    "impact": "Eliminate short-term debt in 3 months, long-term in 6 months",
                    "effort": "Low (from cash flow)",
                    "timeline": "6 months"
                },
                {
                    "priority": 3,
                    "action": "Reinvest in inventory expansion",
                    "impact": "Support 25% growth target with better stock",
                    "effort": "Medium",
                    "timeline": "Decide next quarter"
                }
            ],
            "forecast_3months": {
                "revenue_3m": 827500,
                "profit_3m": 163000,
                "cash_position_3m": 280000,
                "probability": "85%"
            },
            "forecast_12months": {
                "revenue_12m": 3600000,
                "profit_12m": 750000,
                "cash_position_12m": 900000,
                "probability": "75%"
            },
            "investor_readiness": "READY - Could attract investor for expansion capital",
            "bank_loan_probability": "85%",
            "suggested_next_step": "Apply for expansion loan - banks will approve quickly"
        }
    
    else:  # Engineering company
        return {
            "overall_score": 68,  # Good
            "risk_level": "MEDIUM",
            "components": {
                "liquidity": 72,
                "profitability": 70,
                "solvency": 58,
                "efficiency": 75,
                "growth": 78,
                "compliance": 65
            },
            "narrative_english": "Your engineering business shows strong growth (15.5%) and solid margins. Receivables are high but manageable. Debt level requires monitoring.",
            "narrative_hindi": "आपका इंजीनियरिंग बिजनेस अच्छा बढ़ रहा है। 15% की वृद्धि और अच्छे मुनाफे हैं। पर ग्राहकों से रुपये जमा करने में थोड़ा समय लग रहा है।",
            "risks_detected": [
                {
                    "type": "HIGH_RECEIVABLES",
                    "severity": "MEDIUM",
                    "description": "₹8L locked in receivables (45 days collection)",
                    "recommendation": "Could improve cash position by 20% with faster collection"
                },
                {
                    "type": "MODERATE_LEVERAGE",
                    "severity": "MEDIUM",
                    "description": "Debt-to-equity ratio of 1.85 (higher than ideal)",
                    "recommendation": "Reduce debt from 12.5L to 10L within 12 months"
                }
            ],
            "recommendations": [
                {
                    "priority": 1,
                    "action": "Accelerate receivables (target: 35 days)",
                    "impact": "Recover ₹2L in trapped cash",
                    "effort": "Medium",
                    "timeline": "8 weeks"
                },
                {
                    "priority": 2,
                    "action": "Structured debt repayment (₹50K/month)",
                    "impact": "Reduce leverage to 1.5 within 12 months",
                    "effort": "Low (from profits)",
                    "timeline": "12 months"
                }
            ],
            "forecast_3months": {
                "revenue_3m": 1550000,
                "profit_3m": 236000,
                "cash_position_3m": 580000,
                "probability": "80%"
            },
            "forecast_12months": {
                "revenue_12m": 6200000,
                "profit_12m": 950000,
                "cash_position_12m": 1100000,
                "probability": "70%"
            },
            "investor_readiness": "READY - Strong growth potential",
            "bank_loan_probability": "75%",
            "suggested_next_step": "Apply for expansion line of credit - will help manage receivables"
        }


def create_sample_csv_data(company_name):
    """Create sample CSV data (bank statement format) for testing"""
    csv_lines = [
        "Date,Description,Debit,Credit,Balance",
    ]
    
    # Generate 30 days of transactions
    base_date = datetime.now() - timedelta(days=30)
    balance = 500000
    
    for i in range(30):
        date = base_date + timedelta(days=i)
        date_str = date.strftime("%d-%m-%Y")
        
        # Random daily transactions
        num_transactions = random.randint(1, 3)
        for _ in range(num_transactions):
            if random.random() > 0.6:  # 40% credit (inflows)
                amount = random.randint(10000, 50000)
                balance += amount
                csv_lines.append(f"{date_str},Customer Payment,0,{amount},{balance}")
            else:  # 60% debit (outflows)
                amount = random.randint(5000, 30000)
                balance -= amount
                csv_lines.append(f"{date_str},Business Expense,{amount},0,{balance}")
    
    return "\n".join(csv_lines)


def print_sample_output():
    """Print sample output for judges"""
    print("\n" + "="*80)
    print("SAMPLE FINANCIAL HEALTH ASSESSMENT OUTPUT")
    print("="*80 + "\n")
    
    for company_data in SAMPLE_COMPANIES:
        company_name = company_data["name"]
        print(f"\n{'='*80}")
        print(f"Company: {company_name}")
        print(f"Industry: {company_data['industry_name']}")
        print(f"{'='*80}\n")
        
        metrics = generate_financial_metrics(company_name)
        output = calculate_health_score_output(company_name, metrics)
        
        print(f"HEALTH SCORE: {output['overall_score']}/100")
        print(f"RISK LEVEL: {output['risk_level']}\n")
        
        print("Component Breakdown:")
        for component, score in output['components'].items():
            bar = "█" * (score // 10) + "░" * ((100 - score) // 10)
            print(f"  {component.title():15} {bar} {score}")
        
        print(f"\nEnglish Summary:")
        print(f"  {output['narrative_english']}\n")
        
        print(f"Hindi Summary:")
        print(f"  {output['narrative_hindi']}\n")
        
        print(f"Top Risks Detected ({len(output['risks_detected'])} found):")
        for i, risk in enumerate(output['risks_detected'][:3], 1):
            print(f"  {i}. {risk['type']} ({risk['severity']})")
            print(f"     {risk['description']}")
        
        print(f"\nTop Recommendations ({len(output['recommendations'])} total):")
        for i, rec in enumerate(output['recommendations'][:3], 1):
            print(f"  {i}. {rec['action']}")
            print(f"     Impact: {rec['impact']}")
            print(f"     Timeline: {rec['timeline']}")
        
        print(f"\n12-Month Forecast:")
        print(f"  Revenue: ₹{output['forecast_12months']['revenue_12m']:,}")
        print(f"  Profit: ₹{output['forecast_12months']['profit_12m']:,}")
        print(f"  Probability: {output['forecast_12months']['probability']}")
        
        print(f"\nBank Loan Approval Probability: {output['bank_loan_probability']}")
        print(f"Next Step: {output['suggested_next_step']}")


def print_json_sample():
    """Print sample JSON for API responses"""
    print("\n" + "="*80)
    print("SAMPLE API RESPONSE (JSON FORMAT)")
    print("="*80 + "\n")
    
    company_data = SAMPLE_COMPANIES[0]  # Retail company
    metrics = generate_financial_metrics(company_data["name"])
    output = calculate_health_score_output(company_data["name"], metrics)
    
    api_response = {
        "company_id": "comp_001",
        "company_name": company_data["name"],
        "analysis_date": datetime.now().isoformat(),
        "health_score": {
            "overall": output['overall_score'],
            "risk_level": output['risk_level'],
            "components": output['components'],
            "explanation": output['narrative_english']
        },
        "risks": output['risks_detected'][:3],
        "recommendations": output['recommendations'][:3],
        "forecast": output['forecast_12months']
    }
    
    print(json.dumps(api_response, indent=2))


if __name__ == "__main__":
    print("\n🚀 Financial Health Assessment Tool - Sample Data Generator\n")
    
    # Print human-readable output
    print_sample_output()
    
    # Print JSON sample
    print_json_sample()
    
    print("\n" + "="*80)
    print("To use this data:")
    print("  1. Copy the sample JSON responses for your mock API")
    print("  2. Use sample CSV data for file upload testing")
    print("  3. Embed narratives in your documentation/demo")
    print("="*80 + "\n")
