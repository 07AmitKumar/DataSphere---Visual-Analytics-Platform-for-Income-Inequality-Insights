from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
import io
import datetime

def generate_pdf_report(df, metrics, stats_insights, automated_insights=None):
    """Generate a PDF report using ReportLab."""
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor("#c9a84c"),
        alignment=1, # Center
        spaceAfter=20
    )
    
    elements = []
    
    # Title
    elements.append(Paragraph("DataSphere: Data Insights Report", title_style))
    elements.append(Paragraph(f"Generated on: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}", styles['Normal']))
    elements.append(Spacer(1, 20))
    
    # Summary Table
    elements.append(Paragraph("Dataset Overview", styles['Heading2']))
    summary_data = [
        ["Metric", "Value"],
        ["Total Rows", str(metrics['rows'])],
        ["Total Columns", str(metrics['cols'])],
        ["Missing Values", str(metrics['missing_values'])],
        ["Numeric Columns", str(metrics['numeric_cols'])],
        ["Categorical Columns", str(metrics['categorical_cols'])]
    ]
    t = Table(summary_data, colWidths=[200, 100])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#c9a84c")),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(t)
    elements.append(Spacer(1, 25))
    
    # Automated Smart Insights
    if automated_insights:
        elements.append(Paragraph("🧠 Smart AI-Style Insights", styles['Heading2']))
        
        for category, lines in automated_insights.items():
            cat_name = category.replace("_", " ").title()
            elements.append(Paragraph(f"<b>{cat_name}</b>", styles['Heading3']))
            for line in lines:
                elements.append(Paragraph(line, styles['Normal']))
            elements.append(Spacer(1, 10))
        
        elements.append(Spacer(1, 15))

    # Stats Table
    elements.append(Paragraph("Key Statistical Data", styles['Heading2']))
    for insight in stats_insights[:10]: # Limit to top 10 for brevity in PDF
        if isinstance(insight, dict):
            text = f"<b>{insight['column']}</b>: Mean={insight['mean']}, Median={insight['median']}, StdDev={insight['std']}"
            elements.append(Paragraph(text, styles['Normal']))
            elements.append(Spacer(1, 5))
        else:
            elements.append(Paragraph(insight, styles['Normal']))
            elements.append(Spacer(1, 5))
            
    doc.build(elements)
    buffer.seek(0)
    return buffer
