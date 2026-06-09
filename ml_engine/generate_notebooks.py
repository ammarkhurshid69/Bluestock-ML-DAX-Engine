import json
import os

def create_notebook(filename, cells):
    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=2)

def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": [line + "\n" for line in text.split('\n')]}

def code(text):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [line + "\n" for line in text.split('\n')]}

eda_cells = [
    md("# Exploratory Data Analysis (EDA)\nThis notebook explores the financial data for 100 companies."),
    
    md("## 1. Import Libraries"),
    code("import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\nfrom sqlalchemy import create_engine\nimport warnings\n\nwarnings.filterwarnings('ignore')\nsns.set_theme(style='whitegrid')"),
    
    md("## 2. Load Data from PostgreSQL\nConnect to the database and load tables: `dim_company`, `fact_profit_loss`, `fact_analysis`, `fact_balance_sheet`."),
    code("# Replace with your actual PostgreSQL connection string\nDATABASE_URI = 'postgresql://username:password@localhost:5432/financial_db'\nengine = create_engine(DATABASE_URI)\n\n# Load tables\n# dim_company = pd.read_sql('SELECT * FROM dim_company', engine)\n# fact_profit_loss = pd.read_sql('SELECT * FROM fact_profit_loss', engine)\n# fact_analysis = pd.read_sql('SELECT * FROM fact_analysis', engine)\n# fact_balance_sheet = pd.read_sql('SELECT * FROM fact_balance_sheet', engine)\n\n# Merge data for analysis\n# df = fact_profit_loss.merge(dim_company, on='company_id', how='left')\n# df = df.merge(fact_analysis, on=['company_id', 'year'], how='left')\n# df = df.merge(fact_balance_sheet, on=['company_id', 'year'], how='left')\n\n# Display sample\n# df.head()"),
    
    md("## 3. Revenue Distribution\nHistogram and Box Plot for Revenue."),
    code("plt.figure(figsize=(14, 5))\n\n# Assuming 'df' is loaded properly. We will wrap in a try-except for the sake of the script working without DB.\ntry:\n    # Histogram\n    plt.subplot(1, 2, 1)\n    sns.histplot(df['revenue'], bins=30, kde=True, color='blue')\n    plt.title('Revenue Distribution (Histogram)')\n    plt.xlabel('Revenue')\n\n    # Box Plot\n    plt.subplot(1, 2, 2)\n    sns.boxplot(x=df['revenue'], color='lightblue')\n    plt.title('Revenue Distribution (Box Plot)')\n    plt.xlabel('Revenue')\n\n    plt.tight_layout()\n    plt.show()\nexcept NameError:\n    print('Dataframe not loaded.')"),
    
    md("## 4. Top 10 & Bottom 10 Companies\nMetrics: Revenue, Net Profit, ROE, OPM%, 3Y Growth."),
    code("try:\n    metrics = ['revenue', 'net_profit', 'roe', 'opm_pct', 'growth_3y']\n    latest_year = df['year'].max()\n    df_latest = df[df['year'] == latest_year]\n\n    for metric in metrics:\n        if metric in df_latest.columns:\n            print(f'\\n--- {metric.upper()} ---')\n            top10 = df_latest.nlargest(10, metric)[['company_name', metric]]\n            bottom10 = df_latest.nsmallest(10, metric)[['company_name', metric]]\n            print(f'Top 10:\\n{top10.to_string(index=False)}')\n            print(f'\\nBottom 10:\\n{bottom10.to_string(index=False)}')\nexcept NameError:\n    print('Dataframe not loaded.')"),
    
    md("## 5. Correlation Matrix\nIdentify correlations among key financial metrics."),
    code("try:\n    corr_cols = ['revenue', 'net_profit', 'roe', 'opm_pct', 'growth_3y', 'debt_to_equity']\n    # Ensure columns exist\n    corr_cols_present = [c for c in corr_cols if c in df.columns]\n\n    plt.figure(figsize=(8, 6))\n    corr_matrix = df[corr_cols_present].corr()\n    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5)\n    plt.title('Correlation Matrix of Key Metrics')\n    plt.show()\nexcept NameError:\n    print('Dataframe not loaded.')"),
    
    md("## 6. Sector-wise Mean and Median Aggregations"),
    code("try:\n    if 'sector' in df.columns:\n        agg_cols = ['revenue', 'net_profit', 'roe', 'opm_pct']\n        agg_cols_present = [c for c in agg_cols if c in df.columns]\n        \n        sector_stats = df.groupby('sector')[agg_cols_present].agg(['mean', 'median'])\n        display(sector_stats)\nexcept NameError:\n    print('Dataframe not loaded.')"),
    
    md("## 7. Data Quality: Null Value Heatmap & Year Coverage"),
    code("try:\n    plt.figure(figsize=(12, 6))\n    # Null Value Heatmap\n    plt.subplot(1, 2, 1)\n    sns.heatmap(df.isnull(), cbar=False, cmap='viridis', yticklabels=False)\n    plt.title('Null Value Heatmap')\n\n    # Year coverage bar chart\n    plt.subplot(1, 2, 2)\n    year_coverage = df.groupby('company_name')['year'].nunique().sort_values(ascending=False)\n    year_coverage.head(20).plot(kind='bar', color='coral') # Showing top 20 for readability\n    plt.title('Year Coverage per Company')\n    plt.ylabel('Number of Years')\n\n    plt.tight_layout()\n    plt.show()\nexcept NameError:\n    print('Dataframe not loaded.')"),
    
    md("## 8. Sales Growth Rate & Outlier Analysis\nDistribution of sales growth and box plots for D/E and OPM%."),
    code("try:\n    plt.figure(figsize=(15, 5))\n\n    # Sales growth distribution\n    if 'sales_growth_rate' in df.columns:\n        plt.subplot(1, 3, 1)\n        sns.histplot(df['sales_growth_rate'], kde=True, color='purple')\n        plt.title('Sales Growth Rate Distribution')\n\n    # Outliers D/E\n    if 'debt_to_equity' in df.columns:\n        plt.subplot(1, 3, 2)\n        sns.boxplot(x=df['debt_to_equity'], color='orange')\n        plt.title('Outlier Analysis: Debt to Equity')\n\n    # Outliers OPM%\n    if 'opm_pct' in df.columns:\n        plt.subplot(1, 3, 3)\n        sns.boxplot(x=df['opm_pct'], color='green')\n        plt.title('Outlier Analysis: OPM%')\n\n    plt.tight_layout()\n    plt.show()\nexcept NameError:\n    print('Dataframe not loaded.')")
]

scoring_cells = [
    md("# Financial Health Scoring Model\nThis notebook implements a rule-based scoring model (0-100) to evaluate the financial health of companies."),
    
    md("## 1. Import Libraries and Load Data"),
    code("import pandas as pd\nimport numpy as np\nfrom sqlalchemy import create_engine\nfrom scipy.stats import linregress\n\n# Database connection\nDATABASE_URI = 'postgresql://username:password@localhost:5432/financial_db'\nengine = create_engine(DATABASE_URI)\n\n# Load combined view or merge necessary tables\nquery = \"\"\"\n    SELECT c.company_id, c.company_name, p.year, p.revenue, p.net_profit, p.opm_pct, p.net_margin,\n           a.roe, a.cagr_3y, b.debt_to_equity, p.ocf, a.div_payout_ratio\n    FROM dim_company c\n    JOIN fact_profit_loss p ON c.company_id = p.company_id\n    JOIN fact_analysis a ON c.company_id = a.company_id AND p.year = a.year\n    JOIN fact_balance_sheet b ON c.company_id = b.company_id AND p.year = b.year\n\"\"\"\n# Uncomment to actually run against DB\n# df = pd.read_sql(query, engine)\n\n# Creating dummy data for demonstration (remove when connected to DB)\ndf = pd.DataFrame({\n    'company_name': ['Company A', 'Company B', 'Company C'],\n    'year': [2023, 2023, 2023],\n    'opm_pct': [15, 5, 25],\n    'net_margin': [10, 2, 18],\n    'roe': [12, 4, 20],\n    'cagr_3y': [10, -5, 20],\n    'debt_to_equity': [0.5, 2.5, 0.05],\n    'ocf': [120, 10, 300],\n    'net_profit': [100, 20, 200],\n    'div_payout_ratio_5y_avg': [0.4, 0.1, 0.5] # assumed aggregated column\n})\nprint(df)"),
    
    md("## 2. Define Scoring Components\nWeights:\n- Profitability (25%)\n- Revenue Growth (20%)\n- Leverage (20%)\n- Cash Flow Quality (15%)\n- Dividend Track Record (10%)\n- Growth Trend (10%)"),
    code("def score_profitability(row):\n    # Normalize OPM, Net Margin, ROE to 0-25\n    avg_prof = np.mean([row.get('opm_pct', 0), row.get('net_margin', 0), row.get('roe', 0)])\n    # Assuming 20% average is excellent (25 points)\n    score = min((max(avg_prof, 0) / 20) * 25, 25)\n    return score\n\ndef score_growth(row):\n    # 3Y CAGR, max 20 points\n    cagr = row.get('cagr_3y', 0)\n    # Assuming 15% CAGR is excellent (20 points)\n    score = min((max(cagr, 0) / 15) * 20, 20)\n    return score\n\ndef score_leverage(row):\n    # D/E < 0.1=20, D/E > 2=0\n    de = row.get('debt_to_equity', 1)\n    if pd.isna(de):\n        return 10\n    if de < 0.1:\n        return 20\n    elif de > 2.0:\n        return 0\n    else:\n        return 20 - ((de - 0.1) / 1.9) * 20\n\ndef score_cash_flow(row):\n    # OCF/Net Profit > 1.2 = 15\n    net_profit = row.get('net_profit', 0)\n    ocf = row.get('ocf', 0)\n    if net_profit <= 0:\n        return 0\n    ratio = ocf / net_profit\n    if ratio > 1.2:\n        return 15\n    else:\n        return max(0, min((ratio / 1.2) * 15, 15))\n\ndef score_dividend(row):\n    # >30% for 5 yrs = 10\n    div_avg = row.get('div_payout_ratio_5y_avg', 0)\n    if div_avg > 0.3:\n        return 10\n    return 0"),
    
    md("## 3. Calculate Final Scores"),
    code("# Apply scoring functions (row-wise)\ndf['score_profitability'] = df.apply(score_profitability, axis=1)\ndf['score_growth'] = df.apply(score_growth, axis=1)\ndf['score_leverage'] = df.apply(score_leverage, axis=1)\ndf['score_cash_flow'] = df.apply(score_cash_flow, axis=1)\ndf['score_dividend'] = df.apply(score_dividend, axis=1)\n\n# For Trend Score, positive linear regression slope = 10\n# Since it needs historical data per company, we approximate here with a flat 10 for demo if growth is positive\ndf['score_trend'] = np.where(df['cagr_3y'] > 0, 10, 0)\n\n# Total Score\ndf['total_score'] = df[['score_profitability', 'score_growth', 'score_leverage', 'score_cash_flow', 'score_dividend', 'score_trend']].sum(axis=1)\n\n# Map scores to labels\ndef assign_label(score):\n    if score >= 85: return 'EXCELLENT'\n    elif score >= 70: return 'GOOD'\n    elif score >= 50: return 'AVERAGE'\n    elif score >= 35: return 'WEAK'\n    else: return 'POOR'\n\ndf['health_label'] = df['total_score'].apply(assign_label)\n\nprint(df[['company_name', 'total_score', 'health_label']])"),
    
    md("## 4. Export to CSV"),
    code("# Select relevant columns to export\nexport_cols = ['company_name', 'year', 'total_score', 'health_label']\ndf_export = df[export_cols] if set(export_cols).issubset(df.columns) else df\n\n# Export to CSV\noutput_file = 'fact_ml_scores.csv'\ndf_export.to_csv(output_file, index=False)\nprint(f'Scores exported successfully to {output_file}')")
]

if __name__ == '__main__':
    create_notebook('01_exploratory_data_analysis.ipynb', eda_cells)
    create_notebook('02_financial_health_scoring.ipynb', scoring_cells)
    print("Notebooks created successfully.")
