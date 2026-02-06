from typing import List, Dict
import numpy as np


class RiskEngine:
    """Detect and flag financial risks"""
    
    def detect_all_risks(self, metrics: Dict, gst_data: Dict, company_data: Dict, 
                        industry_benchmarks: Dict) -> List[Dict]:
        """Comprehensive risk detection"""
        
        risks = []
        
        # Risk 1: Cash Flow Gap
        cash_flow_risk = self.detect_cash_flow_risk(metrics)
        if cash_flow_risk:
            risks.append(cash_flow_risk)
        
        # Risk 2: Debt Spiral
        debt_spiral_risk = self.detect_debt_spiral(metrics)
        if debt_spiral_risk:
            risks.append(debt_spiral_risk)
        
        # Risk 3: GST/Tax Exposure
        tax_risk = self.detect_tax_exposure(gst_data, metrics)
        if tax_risk:
            risks.append(tax_risk)
        
        # Risk 4: Inventory Risk
        inventory_risk = self.detect_inventory_risk(metrics, industry_benchmarks)
        if inventory_risk:
            risks.append(inventory_risk)
        
        # Risk 5: Receivables Concentration
        concentration_risk = self.detect_concentration_risk(gst_data)
        if concentration_risk:
            risks.append(concentration_risk)
        
        # Risk 6: Collections Slowdown
        collection_risk = self.detect_collection_risk(metrics, industry_benchmarks)
        if collection_risk:
            risks.append(collection_risk)
        
        return risks
    
    def detect_cash_flow_risk(self, metrics: Dict) -> Dict:
        """Flag if cash reserves insufficient for 1.5x monthly expenses"""
        
        monthly_expense = metrics.get('operating_expense', 0) / 12
        cash_balance = metrics.get('cash_balance', 0)
        
        if monthly_expense > 0 and cash_balance < monthly_expense * 1.5:
            months_of_runway = cash_balance / monthly_expense
            return {
                'type': 'cash_flow_gap',
                'severity': 'critical' if months_of_runway < 1 else 'high',
                'description': f"Cash reserves only cover {months_of_runway:.1f} months of expenses",
                'metric_value': cash_balance,
                'threshold': monthly_expense * 1.5,
                'recommendation': "Negotiate 30-day payment term extension OR secure bridge loan",
                'days_until_crisis': int(months_of_runway * 30)
            }
        
        return None
    
    def detect_debt_spiral(self, metrics: Dict) -> Dict:
        """Flag if debt growing faster than profit"""
        
        debt_growth = metrics.get('debt_growth_rate', 0)
        profit_growth = metrics.get('profit_growth_rate', 0)
        current_de = metrics.get('debt_to_equity', 0)
        
        if debt_growth > 0.15 and profit_growth < 0.05 and current_de > 2.0:
            return {
                'type': 'debt_spiral',
                'severity': 'high',
                'description': f"Debt up {debt_growth*100:.0f}%, profit up only {profit_growth*100:.0f}%",
                'metric_value': debt_growth,
                'threshold': profit_growth,
                'recommendation': "Reduce discretionary expenses OR increase revenue by 15% next quarter",
                'impact': "Debt service burden rising, unsustainable if profit stalls"
            }
        
        return None
    
    def detect_tax_exposure(self, gst_data: Dict, metrics: Dict) -> Dict:
        """Flag GST under-reporting based on revenue"""
        
        expected_gst_rate = 0.18  # Default 18% (India)
        expected_gst = metrics.get('total_revenue', 0) * expected_gst_rate
        actual_gst = gst_data.get('total_gst_paid', 0)
        
        gap = 1 - (actual_gst / expected_gst) if expected_gst > 0 else 0
        
        if gap > 0.30:  # >30% gap
            return {
                'type': 'tax_exposure',
                'severity': 'critical',
                'description': f"GST paid ₹{actual_gst}L, expected ₹{expected_gst}L ({gap*100:.0f}% gap)",
                'metric_value': actual_gst,
                'threshold': expected_gst,
                'recommendation': "Reconcile invoices, check exemption claims, file amended returns",
                'impact': "Income tax notice risk 80%+. Penalties + interest.",
                'audit_risk_score': 85
            }
        elif gap > 0.15:
            return {
                'type': 'tax_exposure',
                'severity': 'high',
                'description': f"GST payment gap of {gap*100:.0f}%",
                'metric_value': actual_gst,
                'threshold': expected_gst,
                'recommendation': "Review GST filings and invoices",
                'audit_risk_score': 60
            }
        
        return None
    
    def detect_inventory_risk(self, metrics: Dict, industry_benchmarks: Dict) -> Dict:
        """Flag if inventory turnover significantly slower than peers"""
        
        dio = metrics.get('days_inventory_outstanding', 0)
        industry_dio = industry_benchmarks.get('avg_dio', 45)
        
        if dio > industry_dio * 1.5:
            excess_days = dio - industry_dio
            capital_locked = (metrics.get('cogs', 0) / 365) * excess_days
            return {
                'type': 'inventory_risk',
                'severity': 'medium',
                'description': f"DIO: {dio:.0f} days (industry avg: {industry_dio:.0f} days)",
                'metric_value': dio,
                'threshold': industry_dio * 1.5,
                'recommendation': "Liquidate slow-moving stock, reduce orders by 20%, implement just-in-time",
                'impact': f"₹{capital_locked:.0f}L locked in excess inventory",
                'capital_locked': capital_locked
            }
        
        return None
    
    def detect_concentration_risk(self, gst_data: Dict) -> Dict:
        """Flag if revenue concentrated in few customers"""
        
        top_customers = gst_data.get('top_customers', [])
        total_revenue = gst_data.get('total_revenue', 0)
        
        if top_customers:
            top_3_revenue = sum([c['revenue'] for c in top_customers[:3]])
            concentration = top_3_revenue / total_revenue if total_revenue > 0 else 0
            
            if concentration > 0.50:
                return {
                    'type': 'customer_concentration',
                    'severity': 'medium',
                    'description': f"Top 3 customers = {concentration*100:.0f}% of revenue",
                    'metric_value': concentration,
                    'threshold': 0.50,
                    'recommendation': "Diversify customer base, get credit insurance for large customers",
                    'impact': "Customer default = severe cash flow crisis"
                }
        
        return None
    
    def detect_collection_risk(self, metrics: Dict, industry_benchmarks: Dict) -> Dict:
        """Flag if receivables collection significantly slower than peers"""
        
        dso = metrics.get('days_sales_outstanding', 0)
        industry_dso = industry_benchmarks.get('avg_dso', 45)
        
        if dso > industry_dso * 1.3:
            excess_days = dso - industry_dso
            capital_locked = (metrics.get('total_revenue', 0) / 365) * excess_days
            return {
                'type': 'slow_receivables',
                'severity': 'high',
                'description': f"DSO: {dso:.0f} days (industry: {industry_dso:.0f} days)",
                'metric_value': dso,
                'threshold': industry_dso * 1.3,
                'recommendation': "Offer 2% discount for 10-day payment, implement SMS reminders, cease supply to >90 days overdue",
                'capital_locked': capital_locked,
                'potential_release': capital_locked
            }
        
        return None
