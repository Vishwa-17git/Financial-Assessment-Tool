from openai import OpenAI
from config import settings
import json
from typing import Dict, List


class AIService:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = settings.openai_model
        self.safety_threshold = 0.8
    
    def explain_health_score(self, health_data: Dict, language: str = "en") -> str:
        """Generate narrative explanation of financial health score"""
        
        prompt = f"""
You are a financial advisor explaining SME financial health scores.

Health Data:
- Overall Score: {health_data['overall_score']}/100
- Liquidity Score: {health_data['liquidity_score']}/100
- Profitability Score: {health_data['profitability_score']}/100
- Solvency Score: {health_data['solvency_score']}/100
- Efficiency Score: {health_data['efficiency_score']}/100
- Risk Level: {health_data['risk_level']}

Task:
1. In 2-3 sentences, explain what this score means for their business creditworthiness
2. Highlight the TOP 3 component strengths/weaknesses
3. End with encouraging note about path forward

Rules:
- NO jargon (no "solvency", "liquidity")
- Use plain SME language
- Maximum 150 words
- Response in {language}

Respond directly, no preamble.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    def contextualize_risks(self, risks: List[Dict], industry: str, region: str = "IN") -> List[Dict]:
        """Add industry-specific context to detected risks"""
        
        contextualized = []
        
        for risk in risks:
            prompt = f"""
You are explaining why a financial risk occurs in the {industry} industry in {region}.

Risk: {risk['type']}
Metric: {risk['description']}
Severity: {risk['severity']}

Task:
1. Is this a COMMON risk in {industry}? Why?
2. How did other successful companies in this industry FIX this?
3. What's the timeline to address this?
4. What specific action should they take?

Respond in JSON:
{{
  "industry_context": "Why this happens in {industry}...",
  "solved_by_peers": "Company X did this...",
  "timeline": "30 days / 90 days / 6 months",
  "action": "Specific step to take"
}}
            """
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                temperature=0.5
            )
            
            context = json.loads(response.choices[0].message.content)
            contextualized.append({**risk, **context})
        
        return contextualized
    
    def generate_recommendations(self, metrics: Dict, risks: List[Dict], capacity: str = "medium") -> List[Dict]:
        """Generate prioritized actionable recommendations"""
        
        prompt = f"""
You are prioritizing financial improvement actions for an SME.

Current Metrics:
- Health Score: {metrics['health_score']}/100
- Revenue: ₹{metrics['revenue']}L
- Net Margin: {metrics['net_margin']}%
- Debt-to-Equity: {metrics['debt_to_equity']}x

Risks Detected:
{json.dumps(risks, indent=2)}

Implementation Capacity: {capacity} (can do 1-2 things in 90 days)

Task:
Rank TOP 3 recommendations by (IMPACT / EFFORT) ratio.

For each, provide:
1. Action name
2. Expected ₹ impact
3. Timeline to results
4. Difficulty (Easy/Medium/Hard)
5. Exact steps (not concepts)
6. Success metric to track

Respond as JSON array:
[
  {{
    "rank": 1,
    "action": "...",
    "impact": "₹X saved/gained",
    "timeline": "30 days",
    "difficulty": "Easy",
    "steps": ["Step 1", "Step 2", ...],
    "success_metric": "...",
    "cost": "₹0-X"
  }},
  ...
]
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1500,
            temperature=0.5
        )
        
        recommendations = json.loads(response.choices[0].message.content)
        return recommendations
    
    def translate_insight(self, english_text: str, target_language: str = "hi") -> str:
        """Translate financial insight to regional language"""
        
        prompt = f"""
Translate this financial insight to {target_language} in COLLOQUIAL language.

English: {english_text}

Rules:
- Use SME business language (not textbook)
- Use local metaphors if relevant
- Simple sentences
- Include 1 cultural phrase or local reference
- Add one clear action item at end
- NO jargon terms
- Maximum 150 words
- Response ONLY in {target_language}

Respond directly in {target_language}.
        """
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=400,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    def validate_output(self, ai_output: str, actual_metric: float, metric_name: str) -> bool:
        """Prevent hallucinations by validating AI output matches calculated metrics"""
        
        # Extract numbers from AI output
        import re
        numbers = re.findall(r'\d+\.?\d*', ai_output)
        
        if not numbers:
            return True  # No claims about metrics, safe
        
        # Check if any extracted number deviates >20% from actual
        for num in numbers:
            try:
                num_val = float(num)
                if abs(num_val - actual_metric) > actual_metric * 0.20:
                    return False  # Hallucination detected
            except ValueError:
                continue
        
        return True
