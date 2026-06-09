import json
import os

# Fix 1: Notebook 01
nb1_path = '01_exploratory_data_analysis.ipynb'
if os.path.exists(nb1_path):
    with open(nb1_path, 'r', encoding='utf-8') as f:
        nb1 = json.load(f)
    
    new_source = [
        "numerical_features = ['revenue', 'net_profit', 'roe', 'opm_pct', 'growth_3y', 'debt_to_equity', 'sales_growth_rate', 'ocf', 'net_margin']\n",
        "existing_features = [f for f in numerical_features if f in df.columns]\n",
        "\n",
        "for feat in existing_features:\n",
        "    fig, axes = plt.subplots(1, 2, figsize=(14, 4))\n",
        "    sns.histplot(df[feat], kde=True, ax=axes[0], color='blue')\n",
        "    axes[0].set_title(f'{feat.upper()} Distribution')\n",
        "    sns.boxplot(x=df[feat], ax=axes[1], color='lightblue')\n",
        "    axes[1].set_title(f'{feat.upper()} Outliers')\n",
        "    plt.tight_layout()\n",
        "    plt.show()\n"
    ]
    
    replaced = False
    for cell in nb1['cells']:
        if cell['cell_type'] == 'code' and any('sns.histplot' in line for line in cell.get('source', [])):
            if not replaced:
                cell['source'] = new_source
                replaced = True
            else:
                cell['source'] = ["# Previous charts replaced by the comprehensive loop above.\n"]
                
    with open(nb1_path, 'w', encoding='utf-8') as f:
        json.dump(nb1, f, indent=2)

# Fix 2: Notebook 06
nb6_path = '06_trend_analysis_and_forecasting.ipynb'
if os.path.exists(nb6_path):
    with open(nb6_path, 'r', encoding='utf-8') as f:
        nb6 = json.load(f)
        
    for cell in nb6['cells']:
        if cell['cell_type'] == 'code':
            new_lines = []
            for line in cell.get('source', []):
                new_lines.append(line.replace('"Model estimate, not financial advice"', '"model estimate, not financial advice"'))
            cell['source'] = new_lines
            
    with open(nb6_path, 'w', encoding='utf-8') as f:
        json.dump(nb6, f, indent=2)

# Fix 3: tasks.py
tasks_path = 'tasks.py'
if os.path.exists(tasks_path):
    with open(tasks_path, 'r', encoding='utf-8') as f:
        tasks_content = f.read()
        
    tasks_content = tasks_content.replace('cons.append("Interest coverage < 2.")', 'cons.append("Low interest coverage ratio — debt repayment risk")')
    
    with open(tasks_path, 'w', encoding='utf-8') as f:
        f.write(tasks_content)

print("Fixes applied successfully.")
