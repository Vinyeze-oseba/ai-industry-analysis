import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from sqlalchemy import create_engine
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.units import inch
import warnings
warnings.filterwarnings('ignore')

# ============================================
# STEP 1 - CONNECT TO POSTGRESQL
# ============================================
print("Connecting to database...")

engine = create_engine('postgresql://postgres:123@localhost/ai_industry_project')
# ============================================
# STEP 2 - LOAD CLEAN DATA
# ============================================
print("Loading clean data...")

df = pd.read_sql('SELECT * FROM ai_companies_clean', engine)
print(f"Loaded {len(df)} companies successfully!")

# ============================================
# STEP 3 - CALCULATE KEY INSIGHTS
# ============================================
print("Calculating insights...")

# Insight 1 - Profitability
total = len(df)
profitable = len(df[df['profitable'] == 'Yes'])
not_profitable = len(df[df['profitable'] == 'No'])
pct_profitable = round(100 * profitable / total, 1)

# Insight 2 - Funding vs Revenue by sector
sector_analysis = df.groupby('sector').agg(
    avg_funding=('funding_raised_usd', 'mean'),
    avg_revenue=('annual_revenue_usd', 'mean'),
    company_count=('company_name', 'count')
).dropna().round(0)

# Insight 3 - Salary by country
salary_by_country = df.groupby('country')['avg_salary_ai_engineer_usd'].mean().sort_values(ascending=False).head(10).round(0)

# Insight 4 - Cloud platform
cloud = df['primary_cloud_platform'].value_counts().dropna()

# Insight 5 - Top growing companies
top_growers = df[df['yoy_revenue_growth_pct'].notna()].nlargest(10, 'yoy_revenue_growth_pct')[['company_name', 'yoy_revenue_growth_pct', 'sector', 'num_employees']]

# ============================================
# STEP 4 - CREATE CHARTS
# ============================================
print("Creating charts...")

# Chart 1 - Profitability Pie
fig1, ax1 = plt.subplots(figsize=(6, 4))
ax1.pie(
    [profitable, not_profitable],
    labels=[f'Profitable\n{profitable} companies', f'Loss Making\n{not_profitable} companies'],
    colors=['#2ecc71', '#e74c3c'],
    autopct='%1.1f%%',
    startangle=90
)
ax1.set_title('AI Industry Profitability 2023', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('chart1_profitability.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 1 saved!")

# Chart 2 - Salary by Country
fig2, ax2 = plt.subplots(figsize=(8, 5))
salary_by_country.plot(kind='barh', ax=ax2, color='#3498db')
ax2.set_title('Average AI Engineer Salary by Country (USD)', fontsize=14, fontweight='bold')
ax2.set_xlabel('Average Salary (USD)')
ax2.axvline(x=salary_by_country.mean(), color='red', linestyle='--', label='Average')
ax2.legend()
plt.tight_layout()
plt.savefig('chart2_salary.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 2 saved!")

# Chart 3 - Cloud Platform Market Share
fig3, ax3 = plt.subplots(figsize=(6, 4))
cloud_top = cloud.head(5)
colors_list = ['#e67e22', '#3498db', '#e74c3c', '#1abc9c', '#95a5a6']
ax3.pie(
    cloud_top.values,
    labels=cloud_top.index,
    colors=colors_list,
    autopct='%1.1f%%',
    startangle=90
)
ax3.set_title('Cloud Platform Market Share', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('chart3_cloud.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 3 saved!")

# Chart 4 - Top 10 Fastest Growing Companies
fig4, ax4 = plt.subplots(figsize=(8, 5))
top_growers_sorted = top_growers.sort_values('yoy_revenue_growth_pct')
ax4.barh(top_growers_sorted['company_name'], top_growers_sorted['yoy_revenue_growth_pct'], color='#9b59b6')
ax4.set_title('Top 10 Fastest Growing AI Companies (YoY %)', fontsize=14, fontweight='bold')
ax4.set_xlabel('Revenue Growth %')
plt.tight_layout()
plt.savefig('chart4_growth.png', dpi=150, bbox_inches='tight')
plt.close()
print("Chart 4 saved!")

# ============================================
# STEP 5 - GENERATE PDF REPORT
# ============================================
print("Generating PDF report...")

doc = SimpleDocTemplate(
    "AI_Industry_Report_2023.pdf",
    pagesize=A4,
    rightMargin=50,
    leftMargin=50,
    topMargin=50,
    bottomMargin=50
)

styles = getSampleStyleSheet()
title_style = ParagraphStyle('CustomTitle', parent=styles['Title'], fontSize=24, textColor=colors.HexColor('#2c3e50'), spaceAfter=20)
heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading1'], fontSize=16, textColor=colors.HexColor('#2980b9'), spaceAfter=12)
body_style = ParagraphStyle('CustomBody', parent=styles['Normal'], fontSize=11, spaceAfter=10, leading=16)
insight_style = ParagraphStyle('Insight', parent=styles['Normal'], fontSize=12, textColor=colors.HexColor('#e74c3c'), spaceAfter=10, fontName='Helvetica-Bold')

story = []

# Title Page
story.append(Paragraph("Global AI Industry", title_style))
story.append(Paragraph("Intelligence Report 2023", title_style))
story.append(Spacer(1, 0.2*inch))
story.append(Paragraph("A Data Analyst Project — SQL • Power BI • Python", body_style))
story.append(Spacer(1, 0.3*inch))

# Executive Summary
story.append(Paragraph("Executive Summary", heading_style))
story.append(Paragraph(
    f"This report analyses {total} AI companies across 13 countries, covering funding, revenue, "
    f"profitability, salaries and growth rates in the AI industry as of 2023. "
    f"The data reveals a stark reality behind the AI hype cycle.", body_style))
story.append(Spacer(1, 0.2*inch))

# Key Numbers Table
story.append(Paragraph("Key Numbers at a Glance", heading_style))
key_data = [
    ['Metric', 'Value', 'Insight'],
    ['Total Companies Analysed', str(total), 'Across 13 countries'],
    ['Profitable Companies', f'{profitable} ({pct_profitable}%)', 'Only 1 in 6 make money'],
    ['Loss Making Companies', f'{not_profitable}', '84% burning cash'],
    ['Top Paying Country', 'United States', '$179,989 avg salary'],
    ['Dominant Cloud Provider', 'AWS', '55% market share'],
    ['Fastest Growing Company', 'ElevenLabs', '800% YoY growth'],
]
table = Table(key_data, colWidths=[2.2*inch, 1.8*inch, 2.5*inch])
table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#2980b9')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,0), 11),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#f8f9fa'), colors.white]),
    ('FONTSIZE', (0,1), (-1,-1), 10),
    ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
    ('ALIGN', (0,0), (-1,-1), 'LEFT'),
    ('PADDING', (0,0), (-1,-1), 8),
]))
story.append(table)
story.append(Spacer(1, 0.3*inch))

# Insight 1
story.append(Paragraph("Insight 1 — Profitability Crisis", heading_style))
story.append(Paragraph(
    f"Only {pct_profitable}% of AI companies are profitable. The AI industry in 2023 was overwhelmingly "
    f"unprofitable with {not_profitable} out of {total} companies losing money. "
    f"Big Tech companies were the only consistently profitable segment.", body_style))
story.append(Image('chart1_profitability.png', width=4*inch, height=2.8*inch))
story.append(Spacer(1, 0.2*inch))

# Insight 2
story.append(Paragraph("Insight 2 — Global Salary Divide", heading_style))
story.append(Paragraph(
    "The United States pays AI engineers nearly double what Asian markets offer. "
    "This salary gap creates both a competitive hiring advantage for US firms and "
    "enormous cost pressure that partly explains widespread unprofitability.", body_style))
story.append(Image('chart2_salary.png', width=5*inch, height=3.2*inch))
story.append(Spacer(1, 0.2*inch))

# Insight 3
story.append(Paragraph("Insight 3 — AWS Dominates AI Infrastructure", heading_style))
story.append(Paragraph(
    "Amazon Web Services hosts 55% of all AI companies making it the silent landlord "
    "of the AI industry. Every AI product built on AWS generates recurring revenue "
    "for Amazon regardless of whether the AI company itself is profitable.", body_style))
story.append(Image('chart3_cloud.png', width=4*inch, height=2.8*inch))
story.append(Spacer(1, 0.2*inch))

# Insight 4
story.append(Paragraph("Insight 4 — Small Teams Grow Fastest", heading_style))
story.append(Paragraph(
    "The fastest growing AI companies in 2023 were overwhelmingly small young American "
    "Generative AI startups. ElevenLabs grew 800% with just 200 employees. "
    "Gamma grew 400% with only 60 people. Smaller focused teams dramatically "
    "outperformed larger well funded competitors.", body_style))
story.append(Image('chart4_growth.png', width=5*inch, height=3.2*inch))
story.append(Spacer(1, 0.2*inch))

# Conclusion
story.append(Paragraph("Conclusion", heading_style))
story.append(Paragraph(
    "The AI industry in 2023 was the most funded technology wave in history — "
    "yet almost entirely unprofitable. Big Tech companies leveraged existing profitable "
    "businesses to dominate AI adoption. Pure AI startups burned billions of investor "
    "dollars racing toward a future payoff. AWS quietly became the infrastructure "
    "landlord of the entire industry. And the fastest growing companies proved that "
    "small efficient teams built specifically for the AI era dramatically outperformed "
    "larger slower moving competitors.", body_style))

story.append(Spacer(1, 0.3*inch))
story.append(Paragraph("Report generated automatically using Python • Data sourced from public AI industry records", 
    ParagraphStyle('Footer', parent=styles['Normal'], fontSize=8, textColor=colors.grey)))

doc.build(story)
print("PDF Report generated successfully!")
print("File saved as: AI_Industry_Report_2023.pdf")