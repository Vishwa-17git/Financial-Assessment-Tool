import pandas as pd
import PyPDF2
from typing import Dict, List, Tuple
import re


class DataProcessor:
    """Process and validate uploaded financial data"""
    
    @staticmethod
    def process_csv(file_path: str) -> Tuple[pd.DataFrame, List[str]]:
        """Parse CSV file and return dataframe + warnings"""
        
        warnings = []
        
        try:
            df = pd.read_csv(file_path, nrows=10000)  # Limit rows
            
            # Basic validation
            if df.empty:
                warnings.append("File is empty")
                return None, warnings
            
            # Check for duplicate rows
            duplicate_count = df.duplicated().sum()
            if duplicate_count > 0:
                warnings.append(f"Found {duplicate_count} duplicate rows")
            
            # Check for missing values
            missing_pct = df.isnull().sum() / len(df)
            for col, pct in missing_pct.items():
                if pct > 0.1:  # >10% missing
                    warnings.append(f"Column '{col}' has {pct*100:.0f}% missing values")
            
            return df, warnings
        
        except Exception as e:
            warnings.append(f"Error parsing CSV: {str(e)}")
            return None, warnings
    
    @staticmethod
    def process_xlsx(file_path: str) -> Tuple[pd.DataFrame, List[str]]:
        """Parse XLSX file and return dataframe + warnings"""
        
        warnings = []
        
        try:
            # Try first sheet
            df = pd.read_excel(file_path, sheet_name=0, nrows=10000)
            
            if df.empty:
                warnings.append("Sheet is empty")
                return None, warnings
            
            return df, warnings
        
        except Exception as e:
            warnings.append(f"Error parsing XLSX: {str(e)}")
            return None, warnings
    
    @staticmethod
    def extract_tables_from_pdf(file_path: str) -> Tuple[pd.DataFrame, List[str]]:
        """Extract tables from PDF (simplified OCR approach)"""
        
        warnings = []
        
        try:
            # Placeholder for PDF processing
            # In production, use pdfplumber or camelot
            warnings.append("PDF processing requires manual mapping - see data preview")
            return None, warnings
        
        except Exception as e:
            warnings.append(f"Error processing PDF: {str(e)}")
            return None, warnings
    
    @staticmethod
    def validate_bank_statement(df: pd.DataFrame) -> Tuple[bool, List[str]]:
        """Validate bank statement has expected columns"""
        
        required_cols = {
            'date', 'transaction_date', 'description', 'amount', 'debit', 'credit', 'balance'
        }
        
        df_cols_lower = [col.lower().replace(' ', '_') for col in df.columns]
        
        errors = []
        
        # Check if at least some expected columns present
        found_cols = set(df_cols_lower) & required_cols
        if len(found_cols) < 3:
            errors.append(f"Missing bank statement columns. Expected: {required_cols}")
        
        return len(errors) == 0, errors
    
    @staticmethod
    def validate_gst_return(df: pd.DataFrame) -> Tuple[bool, List[str]]:
        """Validate GST return has expected columns"""
        
        required_patterns = ['gstin', 'month', 'supply', 'tax', 'itc', 'gst_paid']
        
        df_cols_lower = ' '.join([col.lower() for col in df.columns])
        
        errors = []
        
        for pattern in required_patterns:
            if pattern not in df_cols_lower:
                errors.append(f"Missing expected GST column pattern: {pattern}")
        
        return len(errors) == 0, errors
    
    @staticmethod
    def extract_financial_metrics(df: pd.DataFrame, data_type: str) -> Dict:
        """Extract and calculate key metrics from dataframe"""
        
        if data_type == 'bank_statement':
            return DataProcessor._extract_from_bank_statement(df)
        elif data_type == 'gst_return':
            return DataProcessor._extract_from_gst_return(df)
        elif data_type == 'balance_sheet':
            return DataProcessor._extract_from_balance_sheet(df)
        
        return {}
    
    @staticmethod
    def _extract_from_bank_statement(df: pd.DataFrame) -> Dict:
        """Extract metrics from bank statement"""
        
        # Standardize column names
        df.columns = [col.lower().replace(' ', '_') for col in df.columns]
        
        metrics = {
            'total_inflows': 0,
            'total_outflows': 0,
            'average_balance': 0,
            'min_balance': 0,
            'max_balance': 0,
            'transaction_frequency': len(df),
        }
        
        # Calculate based on actual columns
        if 'credit' in df.columns:
            metrics['total_inflows'] = df['credit'].sum()
        
        if 'debit' in df.columns:
            metrics['total_outflows'] = df['debit'].sum()
        
        if 'balance' in df.columns:
            metrics['average_balance'] = df['balance'].mean()
            metrics['min_balance'] = df['balance'].min()
            metrics['max_balance'] = df['balance'].max()
        
        return metrics
    
    @staticmethod
    def _extract_from_gst_return(df: pd.DataFrame) -> Dict:
        """Extract metrics from GST return"""
        
        df.columns = [col.lower().replace(' ', '_') for col in df.columns]
        
        metrics = {
            'total_supply': 0,
            'total_gst_collected': 0,
            'total_itc_claimed': 0,
            'net_gst_paid': 0,
            'months_filed': len(df),
        }
        
        # Aggregate across months
        for col in df.columns:
            if 'supply' in col or 'revenue' in col:
                metrics['total_supply'] += df[col].sum()
            elif 'gst' in col and 'collected' in col:
                metrics['total_gst_collected'] += df[col].sum()
            elif 'itc' in col or 'credit' in col:
                metrics['total_itc_claimed'] += df[col].sum()
            elif 'paid' in col or 'payable' in col:
                metrics['net_gst_paid'] += df[col].sum()
        
        return metrics
    
    @staticmethod
    def _extract_from_balance_sheet(df: pd.DataFrame) -> Dict:
        """Extract metrics from balance sheet"""
        
        # Simplified balance sheet parsing
        metrics = {
            'current_assets': 0,
            'current_liabilities': 0,
            'inventory': 0,
            'receivables': 0,
            'cash': 0,
            'total_debt': 0,
        }
        
        # In production, use more sophisticated parsing
        # This is placeholder logic
        
        for idx, row in df.iterrows():
            if isinstance(row.iloc[0], str):
                label = row.iloc[0].lower()
                value = row.iloc[1] if len(row) > 1 else 0
                
                if 'cash' in label or 'bank' in label:
                    metrics['cash'] += value
                elif 'receivable' in label:
                    metrics['receivables'] += value
                elif 'inventory' in label:
                    metrics['inventory'] += value
                elif 'debt' in label or 'loan' in label:
                    metrics['total_debt'] += value
        
        return metrics
