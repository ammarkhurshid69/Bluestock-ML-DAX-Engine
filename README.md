# Financial Analytics & Machine Learning Engine

Welcome to the comprehensive Financial Analytics project! This repository contains a full end-to-end data pipeline, including robust Machine Learning applications, automated Celery scheduled tasks, and interactive data visualization models. 

## 📂 Project Structure

This repository is organized logically into three main components:

- **`notebooks/`**: Contains our core Machine Learning and Data Science Jupyter Notebooks.
  - `01_exploratory_data_analysis.ipynb`: Extensive EDA generating comprehensive visual plots, correlation matrices, and missing value checks.
  - `02_financial_health_scoring.ipynb`: Generates a strict 0-100 scoring mechanism for companies based on 6 core financial pillars.
  - `03_anomaly_detection.ipynb`: Cross-references Z-score and Isolation Forest ML models to flag suspicious financial spikes/dips.
  - `04_sector_clustering.ipynb`: Unsupervised ML using K-Means (Elbow method), DBSCAN, and PCA reductions to cluster companies.
  - `05_peer_comparison_engine.ipynb`: Identifies exact top 5 peer comparables per company using Cosine Similarity matrices.
  - `06_trend_analysis_and_forecasting.ipynb`: Time-series forecasting for top 20 revenues using numpy linear regressions and Holt-Winters. Includes mandatory compliance disclosures.

- **`ml_engine/`**: The backend task scheduling and automation engine.
  - `tasks.py`: Our production-ready Celery background worker setup. Includes cron jobs mapping to different ML scripts (anomalies, trend detection, pipeline runs) and a strict dynamic rule engine for generating Pros and Cons.

- **`powerbi/`**: Data visualization dashboard files.
  - Contains generated `.pbix` PowerBI reports to integrate with our processed data layers.

## 🚀 How to Run the Application

### 1. Backend ML Engine (Celery)
We utilize **Celery** with **Redis** as a message broker to evaluate financial rules on an automated schedule.
- Ensure your Redis server is running locally (default port `6379`).
- Open a terminal and start the Celery worker from within the `ml_engine` directory:
  ```bash
  cd ml_engine
  celery -A tasks worker --loglevel=info
  ```
- Open a second terminal to trigger the scheduled cron-jobs (beat):
  ```bash
  cd ml_engine
  celery -A tasks beat --loglevel=info
  ```

### 2. Jupyter Notebooks (Data Science Layer)
- Navigate to the `notebooks` folder.
- Ensure your PostgreSQL database `financial_db` is running (update the `DATABASE_URI` inside the notebooks if needed).
- Run the notebooks interactively via VS Code or by launching `jupyter notebook`.

---
*Developed as part of a comprehensive Data Engineering, Analytics, and Data Science implementation.*
