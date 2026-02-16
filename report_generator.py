from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os

def generate_report(probability):

    if not os.path.exists("reports"):
        os.makedirs("reports")

    file_path = "reports/Risk_Report.pdf"
    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()

    elements = []
    elements.append(Paragraph("Financial Risk Report", styles['Heading1']))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(f"Risk Score: {probability:.2f}", styles['Normal']))

    doc.build(elements)

    return file_path
