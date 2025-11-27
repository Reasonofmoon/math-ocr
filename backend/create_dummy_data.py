from reportlab.pdfgen import canvas
import os

DATA_DIR = "backend/data"

def create_pdf(filename, content):
    filepath = os.path.join(DATA_DIR, filename)
    c = canvas.Canvas(filepath)
    c.drawString(100, 750, content)
    c.save()
    print(f"Created {filepath}")

def generate_dummy_data():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    # Solution PDFs
    create_pdf("calculus_solution_ch1.pdf", "Calculus Chapter 1 Solutions: Limits and Continuity...")
    create_pdf("calculus_solution_ch2.pdf", "Calculus Chapter 2 Solutions: Derivatives...")
    
    # Exam PDFs
    create_pdf("2024_csat_math.pdf", "2024 CSAT Math Exam Questions and Analysis...")
    create_pdf("2023_csat_math.pdf", "2023 CSAT Math Exam Questions and Analysis...")

if __name__ == "__main__":
    generate_dummy_data()
