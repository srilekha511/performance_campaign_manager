from fpdf import FPDF
from .campaign_service import campaigns_db
from .analysis_service import perform_analysis
import os

REPORTS_DIR = "generated_reports"
os.makedirs(REPORTS_DIR, exist_ok=True)

def generate_pdf(campaign_id):
    result = perform_analysis(campaign_id)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Campaign Report", ln=1, align="C")
    pdf.ln(5)
    pdf.multi_cell(0, 10, txt=f"Recommendations:\n\n" + '\n'.join(result["recommendations"]))

    filename = os.path.join(REPORTS_DIR, f"{campaign_id}_report.pdf")
    pdf.output(filename)
    return filename