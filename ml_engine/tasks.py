from celery import Celery
from celery.schedules import crontab

# Configure Celery with a Redis backend and broker
app = Celery('financial_tasks',
             broker='redis://localhost:6379/0',
             backend='redis://localhost:6379/0')

# Optional timezone configuration
app.conf.timezone = 'UTC'

# Setup celery-beat schedules
app.conf.beat_schedule = {
    'run-etl-pipeline-daily': {
        'task': 'tasks.run_etl_pipeline',
        'schedule': crontab(hour=1, minute=0), # Daily at 1:00 AM
    },
    'score-all-companies-daily': {
        'task': 'tasks.score_all_companies',
        'schedule': crontab(hour=2, minute=0), # Daily at 2:00 AM
    },
    'generate-pros-cons-daily': {
        'task': 'tasks.generate_pros_cons',
        'schedule': crontab(hour=2, minute=30), # Daily at 2:30 AM
    },
    'detect-anomalies-weekly': {
        'task': 'tasks.detect_anomalies',
        'schedule': crontab(day_of_week='sun', hour=0, minute=0), # Weekly on Sunday
    },
    'detect-trends-weekly': {
        'task': 'tasks.detect_trends',
        'schedule': crontab(day_of_week='sun', hour=0, minute=0), # Weekly on Sunday
    }
}

@app.task
def run_etl_pipeline():
    """Dummy task to simulate running an ETL pipeline."""
    print("Running ETL pipeline...")

@app.task
def invalidate_cache():
    """Dummy task to simulate cache invalidation."""
    print("Invalidating cache...")

@app.task
def score_all_companies():
    """Dummy task to simulate scoring all companies."""
    print("Scoring all companies...")
    # Triggers invalidate_cache after score_all_companies completes
    invalidate_cache.apply_async()

@app.task
def detect_anomalies():
    """Dummy task to simulate anomaly detection."""
    print("Detecting anomalies...")

@app.task
def detect_trends():
    """Dummy task to simulate trend detection."""
    print("Detecting trends...")

@app.task
def generate_pros_cons(company_data=None):
    """
    Evaluates rules and returns dictionaries of Pros and Cons.
    Expects a company_data dictionary containing the necessary financial metrics.
    """
    print("Generating pros and cons...")
    
    # Provide dummy data if called without arguments (e.g., via celery-beat)
    if company_data is None:
        company_data = {
            'debt_to_equity': 0.05,
            'roe_3y_avg': 25.0,
            'dividend_payout_consistently_over_30_5y': True,
            'sales_cagr_10y': 18.0,
            'opm_improved_3y_consecutive': True,
            'ocf_gt_net_profit_3y_consecutive': True,
            'profit_cagr_3y': 20.0,
            'sales_cagr_5y': 8.0,
            'latest_borrowings': 1600.0,
            'previous_borrowings': 1000.0,
            'opm_declining_3y_consecutive': False,
            'net_profit': 100.0,
            'ocf': 60.0,
            'interest_coverage': 1.5
        }

    pros = []
    cons = []

    # --- Evaluate Pros ---
    if company_data.get('debt_to_equity', 1.0) < 0.1:
        pros.append("Company is almost debt free.")
        
    if company_data.get('roe_3y_avg', 0.0) > 20:
        pros.append("Company has a good return on equity (3Y ROE > 20%).")
        
    if company_data.get('dividend_payout_consistently_over_30_5y', False):
        pros.append("Dividend payout consistently > 30% for 5 years.")
        
    if company_data.get('sales_cagr_10y', 0.0) > 15:
        pros.append("10Y sales CAGR > 15%.")
        
    if company_data.get('opm_improved_3y_consecutive', False):
        pros.append("OPM improved every year for 3 consecutive years.")
        
    if company_data.get('ocf_gt_net_profit_3y_consecutive', False):
        pros.append("OCF > net profit for 3 consecutive years.")
        
    if company_data.get('profit_cagr_3y', 0.0) > 15:
        pros.append("3Y profit CAGR > 15%.")

    # --- Evaluate Cons ---
    if company_data.get('sales_cagr_5y', 100.0) < 10:
        cons.append("5Y sales CAGR < 10%.")
        
    latest_borrowings = company_data.get('latest_borrowings', 0)
    prev_borrowings = company_data.get('previous_borrowings', 0)
    if prev_borrowings > 0 and latest_borrowings > (prev_borrowings * 1.5):
        cons.append("Latest borrowings > previous borrowings * 1.5.")
        
    if company_data.get('opm_declining_3y_consecutive', False):
        cons.append("OPM declining for 3 consecutive years.")
        
    if company_data.get('debt_to_equity', 0.0) > 1.5:
        cons.append("D/E > 1.5.")
        
    net_profit = company_data.get('net_profit', 0.0)
    ocf = company_data.get('ocf', 0.0)
    if net_profit > 0 and (net_profit - ocf) > (0.3 * net_profit):
        cons.append("Net profit - OCF > 0.3 * net profit.")
        
    if company_data.get('interest_coverage', 100.0) < 2:
        cons.append("Low interest coverage ratio — debt repayment risk")

    result = {
        'pros': pros,
        'cons': cons
    }
    
    print(f"Generation complete: {result}")
    return result
