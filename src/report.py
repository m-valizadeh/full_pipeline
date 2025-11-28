from fpdf import FPDF

def create_pdf(output_path, title, text, chart_path):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=14)
    pdf.cell(200, 10, txt=title, ln=True)
    pdf.set_font("Arial", size=10)
    pdf.multi_cell(0, 5, text)
    pdf.image(chart_path, w=150)
    pdf.output(output_path)
