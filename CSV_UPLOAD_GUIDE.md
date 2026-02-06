# CSV Upload Feature Guide

## Overview
The Financial Health Assessment Tool now includes **CSV file upload** capability. You can upload financial data in CSV format and the system will automatically calculate financial health scores and risk assessments.

## How to Use

### 1. Open the Dashboard
- Go to `http://localhost:3000` in your browser
- You'll see the Financial Health Assessment dashboard with sample data

### 2. Click "📁 Upload CSV Data"
- Located in the top-right corner of the dashboard
- This will take you to the upload interface

### 3. Upload Your CSV File
You can upload your CSV file in **two ways**:

#### Option A: Drag & Drop
- Simply drag your CSV file and drop it on the upload area
- The file will be automatically uploaded and processed

#### Option B: Click to Select
- Click the "Select CSV File" button
- Choose your CSV file from your computer
- The file will be automatically uploaded and processed

### 4. View Updated Results
- Once uploaded, the dashboard will immediately update with:
  - New financial health score (0-100)
  - Risk level assessment (Low, Medium, or High)
  - Industry percentile ranking
  - Component scores breakdown

## CSV File Format

### Required Columns
Your CSV file **must** include at least these columns:
- `company` - Company name
- `revenue` - Total revenue
- `netprofit` - Net profit/earnings
- `currentassets` - Current assets
- `currentliabilities` - Current liabilities

### Optional Columns
These columns enhance the analysis if available:
- `totalassets` - Total assets
- `totalliabilities` - Total liabilities
- `inventory` - Inventory amount
- `accountsreceivable` - Accounts receivable

### Example CSV (sample_financial_data.csv)
```csv
company,revenue,netprofit,currentassets,currentliabilities,totalassets,totalliabilities
TechCorp Industries,5000000,450000,2000000,800000,5000000,2000000
GreenEnergy Solutions,3200000,280000,1500000,600000,3500000,1200000
RetailMax Group,8500000,680000,3200000,1200000,7000000,3000000
ServicePro Consulting,2100000,210000,900000,300000,2000000,700000
ManufacturePlus Ltd,15000000,1050000,6000000,3000000,12000000,6000000
```

## Data Analysis Logic

The tool calculates the following metrics:

### Health Score (0-100)
- **Base Score**: 70 points
- **Profitability Bonus**: +0-20 points (based on profit margin)
- **Liquidity Bonus**: +5 points (if current ratio > 1.5)

### Risk Level Classification
- **Low Risk**: Score ≥ 70
- **Medium Risk**: Score 50-69
- **High Risk**: Score < 50

### Component Breakdown
The system evaluates:
- **Liquidity**: Ability to meet short-term obligations
- **Profitability**: Income generation efficiency
- **Solvency**: Long-term financial stability
- **Efficiency**: Operational effectiveness
- **Growth**: Expansion and scaling potential

## File Specifications

- **File Format**: CSV (.csv) only
- **Maximum File Size**: 50 MB
- **Character Encoding**: UTF-8
- **Delimiter**: Comma (,)

## Features

✅ **Drag & Drop Upload** - Easy file handling
✅ **Real-time Processing** - Instant financial analysis
✅ **Error Handling** - Clear error messages for invalid files
✅ **Success Feedback** - Confirmation of successful upload
✅ **Auto-Dashboard Update** - Results display immediately
✅ **Multiple Records** - Process multiple companies at once

## Example Workflow

1. **Prepare Data**: Export your financial data to CSV format
2. **Upload File**: Click upload button and select your CSV
3. **Get Analysis**: Receive instant financial health assessment
4. **Review Scores**: Check health score, risk level, and components
5. **Export Reports**: (Future feature) Download PDF reports

## Tips & Best Practices

- **Consistent Formatting**: Ensure all numbers are numeric values
- **No Special Characters**: Avoid special characters in company names
- **Data Validation**: Verify numbers before uploading
- **Zero Values**: Use 0 for missing values, not blank cells
- **Backup**: Keep a local copy of your data

## Troubleshooting

### "File must be a CSV file"
- Ensure your file has a `.csv` extension
- Check that the file is properly formatted

### "CSV file is empty"
- Verify the file contains data rows beyond headers
- Open the file and ensure it's not corrupted

### Processing Error
- Check that all columns match the required format
- Ensure numeric columns contain valid numbers
- Try uploading a smaller sample first

## API Endpoint

**Backend Endpoint**: `POST /api/upload`
- **URL**: `http://localhost:8000/api/upload`
- **Method**: POST
- **Content-Type**: multipart/form-data
- **Parameter**: `file` (CSV file)

## Next Steps

- Test with the sample CSV file provided
- Upload your own financial data
- Monitor dashboard updates
- Plan for report generation features

---

**Questions?** Check the [API Documentation](http://localhost:8000/api/docs)
