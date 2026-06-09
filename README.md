# Decodelab End-to-End Data Analytics Project (Project 1 / 2 / 3)
GitHub Repo: https://github.com/seankh06/decodelab-data-analytics.git

## Project Workflow Overview
This project completes a full retail order analytics pipeline split into three phases:
1. **Project 1: Data Cleansing**
   - Inspect column data types
   - Fill missing CouponCode entries with "No Referral"
   - Validate & remove duplicate OrderID records
2. **Project 2: Exploratory Data Analysis (EDA)**
   - Calculate total revenue, average/median order value
   - Aggregate sales by product, order status, referral source, yearly trends
   - Outlier detection via IQR method
   - Generate statistical visualizations (bar charts, boxplots, trend lines, heatmaps)
   - Export final cleaned dataset as CSV
3. **Project 3: SQL Analysis (SQLite + Python)**
   - Load cleaned Excel data into embedded SQLite database
   - Execute core SQL operations: SELECT, WHERE filtering, ORDER BY sorting
   - GROUP BY aggregations: COUNT(), SUM(), AVG() for business metrics

### Tech Stack
- Python: Pandas, Matplotlib, Seaborn, sqlite3, openpyxl
- IDE: VS Code
- Version Control: Git & GitHub
- Database: SQLite (no external server required)

### File Directory Breakdown
1. `Decodelabs Project 1.py` – Raw dataset cleaning script
2. `Decodelabs Project 2.py` – EDA, statistics, plotting
3. `Decodelabs Project 3.py` – SQL query analysis pipeline
4. `Dataset for Data Analytics.xlsx` – Original raw order source data
5. `Cleaned_OrderDataset_Project2.csv` – Post-clean export from Project 2
6. `.gitignore` – Hides virtual environment, database cache, temp files