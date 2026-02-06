from typing import Dict, List
from config import settings


class BenchmarkingService:
    """Compare company metrics against industry benchmarks"""
    
    # Hardcoded benchmark data (in production, fetch from DB)
    BENCHMARKS = {
        '2733': {  # Electrical equipment manufacturing
            'name': 'Electrical Equipment Manufacturing',
            'revenue_brackets': {
                '1-5cr': {
                    'avg_current_ratio': 1.6,
                    'avg_debt_to_equity': 1.8,
                    'avg_gross_margin': 28,
                    'avg_net_margin': 8.5,
                    'avg_roe': 12,
                    'avg_dso': 52,
                    'avg_dio': 45,
                    'company_count': 45,
                },
                '5-25cr': {
                    'avg_current_ratio': 1.8,
                    'avg_debt_to_equity': 1.6,
                    'avg_gross_margin': 32,
                    'avg_net_margin': 10,
                    'avg_roe': 14,
                    'avg_dso': 48,
                    'avg_dio': 42,
                    'company_count': 78,
                }
            }
        },
        '4711': {  # Retail - Groceries & food
            'name': 'Retail Trade',
            'revenue_brackets': {
                '1-5cr': {
                    'avg_current_ratio': 1.4,
                    'avg_debt_to_equity': 1.5,
                    'avg_gross_margin': 22,
                    'avg_net_margin': 3,
                    'avg_roe': 8,
                    'avg_dso': 5,
                    'avg_dio': 30,
                    'company_count': 120,
                }
            }
        }
    }
    
    @staticmethod
    def get_benchmark_for_company(industry_code: str, revenue: float) -> Dict:
        """Fetch relevant benchmark based on industry & size"""
        
        industry = BenchmarkingService.BENCHMARKS.get(industry_code)
        if not industry:
            return None
        
        # Determine revenue bracket
        bracket = BenchmarkingService._get_revenue_bracket(revenue)
        
        benchmark = industry['revenue_brackets'].get(bracket)
        if benchmark:
            benchmark['industry_name'] = industry['name']
            benchmark['revenue_bracket'] = bracket
        
        return benchmark
    
    @staticmethod
    def _get_revenue_bracket(revenue: float) -> str:
        """Classify revenue into bracket"""
        
        if revenue < 1:
            return '<1cr'
        elif revenue < 5:
            return '1-5cr'
        elif revenue < 25:
            return '5-25cr'
        else:
            return '25cr+'
    
    @staticmethod
    def compare_metrics(company_metrics: Dict, benchmark: Dict) -> Dict:
        """Compare company metrics against benchmark"""
        
        comparison = {
            'metrics': [],
            'overall_position': None,
            'strengths': [],
            'weaknesses': [],
        }
        
        metrics_to_compare = [
            'current_ratio',
            'debt_to_equity',
            'net_margin',
            'roe',
            'dso',
            'dio',
        ]
        
        scores = []
        
        for metric in metrics_to_compare:
            company_val = company_metrics.get(metric, 0)
            benchmark_val = benchmark.get(f'avg_{metric}', 0)
            
            if benchmark_val == 0:
                continue
            
            deviation = ((company_val - benchmark_val) / benchmark_val) * 100
            
            # Determine percentile (simplified)
            # Lower is better for ratios < 1, higher for ratios > 1
            if metric in ['dso', 'dio', 'debt_to_equity']:
                # Lower is better
                percentile = max(0, 100 - (deviation * 2)) if deviation > 0 else 100
            else:
                # Higher is better
                percentile = max(0, 100 + deviation) if deviation > 0 else 50
            
            percentile = min(100, max(0, percentile))
            
            comparison['metrics'].append({
                'metric': metric,
                'company_value': company_val,
                'benchmark_value': benchmark_val,
                'deviation_pct': round(deviation, 1),
                'percentile': round(percentile),
                'assessment': 'Above Average' if percentile > 60 else 'Below Average'
            })
            
            scores.append(percentile)
        
        # Overall position
        if scores:
            overall_percentile = sum(scores) / len(scores)
            comparison['overall_position'] = {
                'percentile': round(overall_percentile),
                'assessment': 'Strong' if overall_percentile > 70 else 'Average' if overall_percentile > 50 else 'Weak'
            }
        
        # Identify strengths & weaknesses
        for metric_comp in comparison['metrics']:
            if metric_comp['percentile'] > 70:
                comparison['strengths'].append(f"{metric_comp['metric']}: {metric_comp['company_value']} (vs avg {metric_comp['benchmark_value']})")
            elif metric_comp['percentile'] < 40:
                comparison['weaknesses'].append(f"{metric_comp['metric']}: {metric_comp['company_value']} (vs avg {metric_comp['benchmark_value']})")
        
        return comparison
    
    @staticmethod
    def get_peer_percentile(metric_name: str, metric_value: float, benchmark: Dict) -> int:
        """Calculate what percentile company is in for a specific metric (0-100)"""
        
        benchmark_avg = benchmark.get(f'avg_{metric_name}', 0)
        
        if benchmark_avg == 0:
            return 50
        
        # Simplified percentile (in production, use actual distribution)
        if metric_name in ['dso', 'dio', 'debt_to_equity']:
            # Lower is better
            if metric_value < benchmark_avg * 0.8:
                return 80
            elif metric_value < benchmark_avg:
                return 60
            elif metric_value < benchmark_avg * 1.2:
                return 40
            else:
                return 20
        else:
            # Higher is better
            if metric_value > benchmark_avg * 1.2:
                return 80
            elif metric_value > benchmark_avg:
                return 60
            elif metric_value > benchmark_avg * 0.8:
                return 40
            else:
                return 20
