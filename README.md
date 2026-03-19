# 🤖 Global AI Industry Intelligence Report 2023

A complete end-to-end Data Analyst project analysing 125 AI companies across 13 countries — covering funding, revenue, profitability, salaries, cloud infrastructure and growth rates in the AI industry as of 2023.

---

## 📊 Project Overview

The AI industry in 2023 was one of the biggest business stories in history. Billions of dollars were invested, thousands of companies launched, and the world changed overnight. But what did the actual numbers say?

This project answers that question using real data, real SQL, real visualisations and automated Python reporting.

---

## 🛠️ Tools Used

| Tool | Purpose |
|---|---|
| **PostgreSQL** | Database storage and data cleaning |
| **SQL** | Data quality audit, cleaning and business analysis |
| **Power BI** | Interactive dashboard and visualisations |
| **Python** | Automated PDF report generation |
| **Libraries** | Pandas, Matplotlib, ReportLab, SQLAlchemy |

---

## 📁 Repository Structure

```
ai-industry-analysis/
│
├── 📄 ai_industry_dataset.csv          # Raw messy dataset (125 companies)
├── 📄 ai_companies_insert.sql          # SQL to load data into PostgreSQL
├── 📄 ai_companies_clean_view.sql      # SQL cleaning and view creation
├── 📄 ai_companies_clean.csv           # Final clean dataset
├── 📄 ai_industry_report.py            # Python automation script
├── 📄 AI_Industry_Report_2023.pdf      # Auto-generated PDF report
├── 📄 AI_Industry_Dashboard.pbix       # Power BI interactive dashboard
└── 📄 README.md                        # Project documentation
```

---

## 🔍 Project Steps

### Step 1 — Dataset
Built a real dataset of 125 AI companies including OpenAI, Nvidia, Anthropic, Google, Microsoft and more. Data sourced from SEC filings, Crunchbase, PitchBook, Glassdoor, Levels.fyi and credible media reports.

### Step 2 — Load into PostgreSQL
Created a PostgreSQL database and loaded the raw CSV data using SQL INSERT statements.

### Step 3 — Data Quality Audit
Ran a full data quality audit using SQL to identify:
- Duplicate rows
- NULL and missing values
- Inconsistent category names
- Standardisation issues

### Step 4 — Data Cleaning
Fixed every problem found in the audit:
- Removed 6 duplicate company rows
- Standardised cloud platform names (Google Cloud → GCP, Microsoft Azure → Azure)
- Merged 3 orphan sector categories into correct parent sectors
- Created a clean numeric view converting TEXT columns to proper data types

### Step 5 — Business Questions
Answered 5 real business questions using SQL:
1. Which AI sectors raise the most funding but generate the least revenue?
2. What is the profitability picture across the AI industry?
3. How do AI salaries differ by country?
4. Who is winning the AI cloud war?
5. What do the fastest growing AI companies have in common?

### Step 6 — Power BI Dashboard
Built a 5-chart interactive dashboard including:
- Funding Raised vs Revenue by Sector
- Profitable vs Loss Making AI Companies
- Average AI Engineer Salary by Country
- Cloud Platform Market Share
- Top 10 Fastest Growing AI Companies

### Step 7 — Python Automation
Built a Python script that automatically:
- Connects to PostgreSQL database
- Pulls clean data using SQL queries
- Calculates all key insights
- Generates 4 professional charts
- Produces a complete PDF report
- All in under 10 seconds

---

## 💡 Key Insights Discovered

| # | Insight |
|---|---|
| 1 | **84% of AI companies are NOT profitable** — only 21 out of 125 make money |
| 2 | **Generative AI raised 8x more than it earned** — highest hype to revenue gap of any sector |
| 3 | **US AI engineers earn nearly double** Asian counterparts — $179,989 vs $97,000 average |
| 4 | **AWS dominates with 55% market share** — the silent landlord of the AI industry |
| 5 | **Small young teams grow fastest** — ElevenLabs grew 800% with just 200 employees |

---

## 📈 The Story in One Paragraph

The AI industry in 2023 was the most funded technology wave in history — yet almost entirely unprofitable. Big Tech companies leveraged existing profitable businesses to dominate AI adoption. Pure AI startups burned billions of investor dollars racing toward a future payoff. AWS quietly became the infrastructure landlord of the entire industry. And the fastest growing companies proved that small efficient teams built specifically for the AI era dramatically outperformed larger slower moving competitors.

---

## 🗄️ Data Sources

- **Company financials** — SEC EDGAR filings, Crunchbase, PitchBook
- **Salary data** — Glassdoor, Levels.fyi, LinkedIn Salary
- **Cloud platforms** — Official partnership announcements, company engineering blogs
- **Growth rates** — Company annual reports, Bloomberg, TechCrunch, The Information
- **General company info** — Wikipedia, official company websites
- **Data period** — 2023
- **Note** — Private company figures are estimates based on publicly reported ranges

---

## 🚀 How to Run This Project

### Prerequisites
- PostgreSQL installed
- Python 3.x installed
- Power BI Desktop installed

### Setup Database
```sql
-- 1. Create database
CREATE DATABASE ai_industry_project;

-- 2. Create table and load data
-- Run ai_companies_insert.sql in pgAdmin

-- 3. Create clean view
-- Run ai_companies_clean_view.sql in pgAdmin
```

### Run Python Report
```bash
# Install dependencies
pip install psycopg2-binary pandas matplotlib reportlab sqlalchemy

# Update your PostgreSQL password in the script
# Then run
python ai_industry_report.py
```

### Open Power BI Dashboard
Open **AI_Industry_Dashboard.pbix** in Power BI Desktop

---

## 👤 About

**Vinyeze Oseba**
Data Analyst | SQL • Power BI • Python

Connect with me on LinkedIn

---

## 📌 Related Projects

- [US Flight Delay Analysis](https://github.com/Vinyeze-oseba/flight-delay-analysis)

---

*This project was built as part of a data analyst portfolio. All analysis and automation were completed independently using real industry data.*
