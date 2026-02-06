import pandas as pd
import numpy as np
from typing import Dict, Tuple, List
from decimal import Decimal


class FinancialCalculator:
    """Calculate all financial ratios and metrics"""
    
    @staticmethod
    def calculate_liquidity_ratios(current_assets: float, current_liabilities: float, 
                                   inventory: float, quick_assets: float) -> Dict[str, float]:
        """Calculate liquidity metrics"""
        
        current_ratio = current_assets / current_liabilities if current_liabilities > 0 else 0
        quick_ratio = quick_assets / current_liabilities if current_liabilities > 0 else 0
        
        return {
            "current_ratio": round(current_ratio, 2),
            "quick_ratio": round(quick_ratio, 2),
        }
    
    @staticmethod
    def calculate_profitability_ratios(net_profit: float, gross_profit: float, 
                                       revenue: float, total_assets: float, 
                                       equity: float) -> Dict[str, float]:
        """Calculate profitability metrics"""
        
        gross_margin = (gross_profit / revenue * 100) if revenue > 0 else 0
        net_margin = (net_profit / revenue * 100) if revenue > 0 else 0
        roa = (net_profit / total_assets * 100) if total_assets > 0 else 0
        roe = (net_profit / equity * 100) if equity > 0 else 0
        
        return {
            "gross_margin": round(gross_margin, 2),
            "net_margin": round(net_margin, 2),
            "roa": round(roa, 2),
            "roe": round(roe, 2),
        }
    
    @staticmethod
    def calculate_solvency_ratios(total_debt: float, equity: float, 
                                  ebit: float, interest_expense: float) -> Dict[str, float]:
        """Calculate solvency/leverage metrics"""
        
        debt_to_equity = (total_debt / equity) if equity > 0 else 0
        interest_coverage = (ebit / interest_expense) if interest_expense > 0 else 0
        debt_to_assets = (total_debt / (total_debt + equity)) if (total_debt + equity) > 0 else 0
        
        return {
            "debt_to_equity": round(debt_to_equity, 2),
            "interest_coverage": round(interest_coverage, 2),
            "debt_to_assets": round(debt_to_assets, 2),
        }
    
    @staticmethod
    def calculate_efficiency_ratios(receivables: float, revenue: float, 
                                    inventory: float, cogs: float,
                                    payables: float) -> Dict[str, float]:
        """Calculate working capital efficiency metrics"""
        
        # Days Sales Outstanding (DSO)
        dso = (receivables / revenue * 365) if revenue > 0 else 0
        
        # Days Inventory Outstanding (DIO)
        dio = (inventory / cogs * 365) if cogs > 0 else 0
        
        # Days Payables Outstanding (DPO)
        dpo = (payables / cogs * 365) if cogs > 0 else 0
        
        # Cash Conversion Cycle
        ccc = dso + dio - dpo
        
        return {
            "dso": round(dso, 0),
            "dio": round(dio, 0),
            "dpo": round(dpo, 0),
            "cash_conversion_cycle": round(ccc, 0),
        }
    
    @staticmethod
    def calculate_growth_metrics(current_revenue: float, previous_revenue: float,
                                current_profit: float, previous_profit: float) -> Dict[str, float]:
        """Calculate growth rates"""
        
        revenue_growth = ((current_revenue - previous_revenue) / previous_revenue * 100) if previous_revenue > 0 else 0
        profit_growth = ((current_profit - previous_profit) / previous_profit * 100) if previous_profit > 0 else 0
        
        return {
            "revenue_growth_yoy": round(revenue_growth, 2),
            "profit_growth_yoy": round(profit_growth, 2),
        }


class HealthScoreCalculator:
    """Calculate composite health score"""
    
    def __init__(self):
        self.weights = {
            "liquidity": 0.25,
            "profitability": 0.25,
            "solvency": 0.20,
            "efficiency": 0.15,
            "growth": 0.10,
            "compliance": 0.05
        }
    
    def calculate_component_score(self, metric_value: float, optimal: float, 
                                  min_threshold: float, max_threshold: float) -> float:
        """
        Convert a metric to 0-100 score.
        Optimal value = 100, min/max thresholds = 0
        """
        
        if metric_value < min_threshold or metric_value > max_threshold:
            return 0
        
        if metric_value == optimal:
            return 100
        
        # Linear interpolation
        if metric_value < optimal:
            score = (metric_value - min_threshold) / (optimal - min_threshold) * 100
        else:
            score = (max_threshold - metric_value) / (max_threshold - optimal) * 100
        
        return max(0, min(100, score))
    
    def calculate_liquidity_score(self, current_ratio: float, quick_ratio: float) -> float:
        """Score liquidity (0-100)"""
        
        # Optimal current ratio for SMEs: 1.5
        cr_score = self.calculate_component_score(
            current_ratio, optimal=1.5, min_threshold=0.5, max_threshold=3.0
        )
        
        # Optimal quick ratio: 1.0
        qr_score = self.calculate_component_score(
            quick_ratio, optimal=1.0, min_threshold=0.3, max_threshold=2.0
        )
        
        return (cr_score * 0.6 + qr_score * 0.4)
    
    def calculate_profitability_score(self, net_margin: float, roa: float) -> float:
        """Score profitability (0-100)"""
        
        # Optimal net margin for SMEs: 10-15%
        nm_score = self.calculate_component_score(
            net_margin, optimal=12, min_threshold=0, max_threshold=25
        )
        
        # Optimal ROA: 8-10%
        roa_score = self.calculate_component_score(
            roa, optimal=9, min_threshold=0, max_threshold=20
        )
        
        return (nm_score * 0.6 + roa_score * 0.4)
    
    def calculate_solvency_score(self, debt_to_equity: float, interest_coverage: float) -> float:
        """Score solvency/leverage (0-100)"""
        
        # Optimal D/E: 1.5
        de_score = self.calculate_component_score(
            debt_to_equity, optimal=1.5, min_threshold=0, max_threshold=3.0
        )
        
        # Optimal interest coverage: 3x+
        ic_score = min(100, interest_coverage / 3 * 100) if interest_coverage > 0 else 0
        
        return (de_score * 0.7 + ic_score * 0.3)
    
    def calculate_efficiency_score(self, dso: float, dio: float, dpo: float) -> float:
        """Score working capital efficiency (0-100)"""
        
        # Lower DSO is better, optimal ~45 days
        dso_score = self.calculate_component_score(
            dso, optimal=45, min_threshold=20, max_threshold=90
        )
        
        # Optimal CCC: 30 days
        ccc = dso + dio - dpo
        ccc_score = self.calculate_component_score(
            ccc, optimal=30, min_threshold=0, max_threshold=120
        )
        
        return (dso_score * 0.5 + ccc_score * 0.5)
    
    def calculate_growth_score(self, revenue_growth: float, profit_growth: float) -> float:
        """Score growth trajectory (0-100)"""
        
        # Optimal revenue growth: 15-20%
        rg_score = self.calculate_component_score(
            revenue_growth, optimal=15, min_threshold=-10, max_threshold=50
        )
        
        # Optimal profit growth: 10-15%
        pg_score = self.calculate_component_score(
            profit_growth, optimal=12, min_threshold=-15, max_threshold=40
        )
        
        return (rg_score * 0.6 + pg_score * 0.4)
    
    def calculate_compliance_score(self, gst_gap: float, tax_gap: float, 
                                   filing_on_time: bool) -> float:
        """Score tax/GST compliance (0-100)"""
        
        score = 100
        
        # GST gap penalty (expected vs paid)
        if gst_gap > 0.30:  # >30% gap
            score -= 50
        elif gst_gap > 0.15:  # >15% gap
            score -= 25
        
        # Tax filing penalty
        if not filing_on_time:
            score -= 15
        
        return max(0, score)
    
    def calculate_overall_score(self, components: Dict[str, float]) -> float:
        """Calculate weighted overall health score"""
        
        overall = (
            components.get("liquidity", 0) * self.weights["liquidity"] +
            components.get("profitability", 0) * self.weights["profitability"] +
            components.get("solvency", 0) * self.weights["solvency"] +
            components.get("efficiency", 0) * self.weights["efficiency"] +
            components.get("growth", 0) * self.weights["growth"] +
            components.get("compliance", 0) * self.weights["compliance"]
        )
        
        return round(overall, 1)
    
    def determine_risk_level(self, overall_score: float) -> str:
        """Classify risk level based on score"""
        
        if overall_score >= 80:
            return "low"
        elif overall_score >= 60:
            return "medium"
        else:
            return "high"
