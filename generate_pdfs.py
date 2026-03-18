import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_LEFT

# Use only black and dark gray for text
DARK_GRAY = colors.HexColor("#333333")
BLACK = colors.black
WHITE = colors.white
LIGHT_GRAY = colors.HexColor("#f3f4f6") # Very faint gray for table headers
BORDER = colors.HexColor("#e5e7eb")

def get_base_styles():
    styles = getSampleStyleSheet()
    
    # Custom styles - forcing black text on white bg
    title = ParagraphStyle(
        'MainTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        spaceAfter=15,
        textColor=BLACK,
        alignment=TA_CENTER
    )
    
    subtitle = ParagraphStyle(
        'Subtitle',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        spaceBefore=12,
        spaceAfter=10,
        textColor=DARK_GRAY
    )
    
    body = ParagraphStyle(
        'BodyText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        spaceBefore=6,
        spaceAfter=6,
        textColor=BLACK
    )
    
    kpi_title = ParagraphStyle(
        'KPITitle',
        fontName='Helvetica-Bold',
        fontSize=10,
        textColor=DARK_GRAY,
        alignment=TA_CENTER
    )
    
    kpi_value = ParagraphStyle(
        'KPIValue',
        fontName='Helvetica-Bold',
        fontSize=16,
        textColor=BLACK,
        alignment=TA_CENTER
    )
    
    return title, subtitle, body, kpi_title, kpi_value

def generate_dashboard1_pdf(filepath):
    doc = SimpleDocTemplate(
        filepath, 
        pagesize=letter,
        rightMargin=inch,
        leftMargin=inch,
        topMargin=inch,
        bottomMargin=inch
    )
    
    title_style, subtitle_style, body_style, kpi_title, kpi_value = get_base_styles()
    story = []
    
    # Header
    story.append(Paragraph("DataSphere Intelligence Report", body_style))
    story.append(Paragraph("Dashboard 1: Global Income Inequality", title_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("This executive report provides an overview of the relationship between GDP per capita and income inequality using the Gini Index across 160+ countries.", body_style))
    story.append(Spacer(1, 20))
    
    # KPIs as a clean table (no overlapping boxes)
    story.append(Paragraph("Key Performance Indicators (2024 Estimates)", subtitle_style))
    kpi_data = [
        [
            Paragraph("Global Avg Gini", kpi_title), 
            Paragraph("Living in Poverty", kpi_title), 
            Paragraph("Countries Tracked", kpi_title)
        ],
        [
            Paragraph("37.3", kpi_value), 
            Paragraph("712 Million", kpi_value), 
            Paragraph("164", kpi_value)
        ]
    ]
    
    kpi_table = Table(kpi_data, colWidths=[2.1*inch, 2.1*inch, 2.1*inch])
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), WHITE),
        ('TEXTCOLOR', (0,0), (-1,-1), BLACK),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('INNERGRID', (0,0), (-1,-1), 1, BORDER),
        ('BOX', (0,0), (-1,-1), 1, BORDER),
        ('TOPPADDING', (0,0), (-1,-1), 10),
        ('BOTTOMPADDING', (0,0), (-1,-1), 10),
    ]))
    story.append(kpi_table)
    story.append(Spacer(1, 25))
    
    # Executive Insights
    story.append(Paragraph("Executive Insights", subtitle_style))
    insights = [
        "• Wealth Concentration: The top 10% of the global population currently earns 52% of global income, while the poorest half earns just 8.5%.",
        "• GDP vs Inequality Disconnect: Data shows that higher national GDP does not automatically guarantee lower income inequality. E.g., The USA has high GDP but a Gini index of ~40, higher than most European nations.",
        "• Regional Disparities: Sub-Saharan Africa and Latin America remain the most unequal regions globally, with average Gini indices above 45.",
        "• Post-Pandemic Impact: Between 2020 and 2024, income inequality worsened in 60% of developing nations due to unequal recovery rates."
    ]
    for insight in insights:
        story.append(Paragraph(insight, body_style))
        story.append(Spacer(1, 5))
        
    story.append(PageBreak())
    
    # PAGE 2
    story.append(Paragraph("Country Comparisons (Gini Index)", subtitle_style))
    story.append(Paragraph("The following table illustrates the variance in inequality across different economic brackets.", body_style))
    story.append(Spacer(1, 10))
    
    table_data = [
        ["Country", "Gini Index (2023)", "GDP per Capita", "Global Rank"],
        ["South Africa", "63.0", "$6,485", "1 (Highest Inequality)"],
        ["Brazil", "52.9", "$8,917", "12"],
        ["United States", "39.8", "$80,034", "54"],
        ["China", "37.1", "$12,614", "78"],
        ["United Kingdom", "35.1", "$48,912", "93"],
        ["Germany", "31.7", "$52,824", "121"],
        ["Sweden", "29.3", "$55,395", "137 (Lowest)"]
    ]
    table = Table(table_data, colWidths=[1.8*inch, 1.2*inch, 1.5*inch, 2.0*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), LIGHT_GRAY),
        ('TEXTCOLOR', (0,0), (-1,-1), BLACK),
        ('ALIGN', (0,0), (-1,0), 'CENTER'),
        ('ALIGN', (0,1), (-1,-1), 'LEFT'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 10),
        ('BOTTOMPADDING', (0,0), (-1,0), 8),
        ('GRID', (0,0), (-1,-1), 1, BORDER),
        ('BOX', (0,0), (-1,-1), 2, BLACK),
    ]))
    story.append(table)
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("Strategic Recommendations", subtitle_style))
    recs = [
        "1. Progressive Taxation: Reform corporate and wealth tax structures to ensure fair distribution of rising GDP.",
        "2. Minimum Wage Policy: Implement robust living-wage benchmarks in developing nations.",
        "3. Education Investment: Expand funding for primary and secondary education to bridge the skills gap.",
    ]
    for rec in recs:
        story.append(Paragraph(rec, body_style))
        story.append(Spacer(1, 5))
        
    doc.build(story)


def generate_dashboard2_pdf(filepath):
    doc = SimpleDocTemplate(filepath, pagesize=letter, rightMargin=inch, leftMargin=inch, topMargin=inch, bottomMargin=inch)
    title_style, subtitle_style, body_style, kpi_title, kpi_value = get_base_styles()
    story = []
    
    story.append(Paragraph("DataSphere Intelligence Report", body_style))
    story.append(Paragraph("Dashboard 2: Global Poverty & Labor Markets", title_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("This report explores the critical relationship between unemployment rates and poverty levels across global labor markets.", body_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("Key Insights", subtitle_style))
    insights = [
        "• Youth unemployment remains disproportionately high, driving intergenerational poverty cycles.",
        "• Informal labor sectors in developing countries lack social protections, exacerbating poverty rates during economic downturns.",
        "• A consistent inverse correlation exists between job security and extreme poverty.",
    ]
    for i in insights:
        story.append(Paragraph(i, body_style))
    
    story.append(Spacer(1, 20))
    story.append(Paragraph("Data Summary", subtitle_style))
    
    table_data = [
        ["Region", "Avg Unemployment", "Poverty Rate (<$2.15/day)"],
        ["Sub-Saharan Africa", "8.1%", "40.2%"],
        ["South Asia", "6.2%", "15.8%"],
        ["Latin America", "7.5%", "11.1%"],
        ["North America", "4.1%", "1.2%"],
    ]
    table = Table(table_data, colWidths=[2.5*inch, 2*inch, 2*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), LIGHT_GRAY),
        ('TEXTCOLOR', (0,0), (-1,-1), BLACK),
        ('ALIGN', (0,0), (-1,0), 'LEFT'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 1, BORDER),
        ('BOX', (0,0), (-1,-1), 2, BLACK),
    ]))
    story.append(table)
    
    doc.build(story)


def generate_dashboard3_pdf(filepath):
    doc = SimpleDocTemplate(filepath, pagesize=letter, rightMargin=inch, leftMargin=inch, topMargin=inch, bottomMargin=inch)
    title_style, subtitle_style, body_style, kpi_title, kpi_value = get_base_styles()
    story = []
    
    story.append(Paragraph("DataSphere Intelligence Report", body_style))
    story.append(Paragraph("Dashboard 3: Multidimensional Poverty", title_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph("This report provides an analysis of structural poverty extending beyond income, focusing on health, education, and standard of living.", body_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("Key Deprivations", subtitle_style))
    insights = [
        "• Education: Over 1.2 billion people globally lack access to secondary education.",
        "• Health: Child mortality and nutrition remain major failure points in Sub-Saharan Africa.",
        "• Living Standards: Access to clean cooking fuel, sanitation, and electricity drives the highest percentage of poverty deprivation globally.",
    ]
    for i in insights:
        story.append(Paragraph(i, body_style))
    
    story.append(Spacer(1, 20))
    
    table_data = [
        ["Indicator Component", "Global Deprivation Estimate"],
        ["Years of Schooling", "28.4%"],
        ["Sanitation Facilities", "32.1%"],
        ["Drinking Water Access", "15.6%"],
        ["Electricity", "18.2%"],
    ]
    table = Table(table_data, colWidths=[3.5*inch, 3*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), LIGHT_GRAY),
        ('TEXTCOLOR', (0,0), (-1,-1), BLACK),
        ('ALIGN', (0,0), (-1,0), 'LEFT'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('GRID', (0,0), (-1,-1), 1, BORDER),
        ('BOX', (0,0), (-1,-1), 2, BLACK),
    ]))
    story.append(table)
    
    doc.build(story)


def generate_comparison_pdf(filepath, title, desc, points, table_rows):
    doc = SimpleDocTemplate(filepath, pagesize=letter, rightMargin=inch, leftMargin=inch, topMargin=inch, bottomMargin=inch)
    title_style, subtitle_style, body_style, kpi_title, kpi_value = get_base_styles()
    story = []
    
    story.append(Paragraph("DataSphere Comparison Report", body_style))
    story.append(Paragraph(title, title_style))
    story.append(Spacer(1, 15))
    story.append(Paragraph(desc, body_style))
    story.append(Spacer(1, 20))
    
    story.append(Paragraph("Comparative Assessment", subtitle_style))
    for p in points:
        story.append(Paragraph(p, body_style))
        story.append(Spacer(1, 8))
        
    story.append(Spacer(1, 15))
    story.append(Paragraph("Metric Analysis", subtitle_style))
    
    table = Table(table_rows, colWidths=[2.5*inch, 2.0*inch, 2.0*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), LIGHT_GRAY),
        ('TEXTCOLOR', (0,0), (-1,-1), BLACK),
        ('ALIGN', (0,0), (-1,-1), 'LEFT'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('GRID', (0,0), (-1,-1), 1, BORDER),
        ('BOX', (0,0), (-1,-1), 2, BLACK),
    ]))
    story.append(table)
    
    doc.build(story)

if __name__ == "__main__":
    os.makedirs("reports", exist_ok=True)
    
    print("Generating pure black/white PDFs...")
    generate_dashboard1_pdf("reports/dashboard1.pdf")
    generate_dashboard2_pdf("reports/dashboard2.pdf")
    generate_dashboard3_pdf("reports/dashboard3.pdf")
    
    table_1_2 = [
        ["Metric Category", "GDP & Inequality Focus", "Labor & Poverty Focus"],
        ["Primary Metric", "Gini Index", "Unemployment Rate"],
        ["Coverage", "National income distribution", "Labor market participation"],
        ["Policy Application", "Tax & wealth transfer reform", "Job creation & living wages"]
    ]
    generate_comparison_pdf(
        "reports/comparison_1_2.pdf",
        "Inequality vs. Labor Markets",
        "Comparing structural inequality (Dashboard 1) against labor market health (Dashboard 2).",
        [
            "• Growth without Jobs: High GDP does not translate to poverty reduction if unemployment remains high.",
            "• Gini vs Joblessness: Gini measures income gaps among the employed, while unemployment measures exclusion from income entirely."
        ],
        table_1_2
    )
    
    table_2_3 = [
        ["Metric Category", "Income Poverty", "Multidimensional Poverty"],
        ["Poverty Definition", "<$2.15 USD / Day", "Deprivation in health & education"],
        ["Vulnerability", "Market shocks, job loss", "Lack of infrastructure, poor governance"],
        ["Solution Vector", "Cash transfers, jobs", "Building schools, hospitals, pipes"]
    ]
    generate_comparison_pdf(
        "reports/comparison_2_3.pdf",
        "Income vs. Structural Poverty",
        "Comparing income-based poverty tracking (Dashboard 2) against multidimensional living standards (Dashboard 3).",
        [
            "• Hidden Poverty: People above the $2.15/day line may still lack electricity and clean water (multidimensional poverty).",
            "• Income is Volatile: Unemployment spikes cause immediate income poverty, but multidimensional poverty is structural and takes decades to fix."
        ],
        table_2_3
    )

    table_1_3 = [
        ["Metric Category", "Income Distribution", "Living Standards"],
        ["Focus", "Where the money goes", "How the poorest live"],
        ["Macro Trend", "Wealth concentration", "Basic human infrastructure"],
        ["Key Challenge", "Political resistance to tax", "Massive capital expenditure needed"]
    ]
    generate_comparison_pdf(
        "reports/comparison_1_3.pdf",
        "Inequality vs. Multidimensional Deep Dive",
        "Correlating the concentration of wealth (Dashboard 1) with basic infrastructure deprivations (Dashboard 3).",
        [
            "• Extreme Polarization: Countries with the highest Gini coefficients often exhibit the worst indicators for clean water and education access.",
            "• Elite Capture: Wealth inequality often means public funds are not invested into infrastructure that would alleviate multidimensional poverty."
        ],
        table_1_3
    )

    print("✅ All PDFs Generated Successfully.")
