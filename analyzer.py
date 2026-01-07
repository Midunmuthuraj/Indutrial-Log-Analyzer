import os
import re
import pandas as pd
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def parse_industrial_logs(log_folder):
    log_pattern = r'(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) - (?P<level>\w+) - (?P<message>.*)'
    parsed_data = []
    
    if not os.path.exists(log_folder):
        return pd.DataFrame()

    for filename in os.listdir(log_folder):
        if filename.endswith(".log"):
            file_path = os.path.join(log_folder, filename)
            with open(file_path, 'r') as file:
                for line in file:
                    match = re.search(log_pattern, line)
                    if match:
                        parsed_data.append(match.groupdict())
    return pd.DataFrame(parsed_data)

def generate_pdf_report(df, output_path):
    """Creates a professional PDF summary of the log analysis."""
    c = canvas.Canvas(output_path, pagesize=letter)
    width, height = letter

    # 1. Header
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "SIEMENS-STYLE INDUSTRIAL HEALTH REPORT")
    c.setLineWidth(1)
    c.line(50, height - 60, 550, height - 60)

    # 2. Statistics Summary
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 100, "Summary Statistics:")
    
    stats = df['level'].value_counts()
    y_pos = height - 120
    c.setFont("Helvetica", 11)
    for level, count in stats.items():
        c.drawString(70, y_pos, f"• {level}: {count}")
        y_pos -= 20

    # 3. Critical Error List
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y_pos - 20, "Critical Errors Identified:")
    
    errors = df[df['level'] == 'ERROR']
    y_pos -= 45
    c.setFont("Helvetica", 10)
    
    if errors.empty:
        c.drawString(70, y_pos, "No critical errors found.")
    else:
        for _, row in errors.iterrows():
            # If the text is too long, we truncate it for the PDF
            msg = (row['message'][:75] + '..') if len(row['message']) > 75 else row['message']
            c.drawString(70, y_pos, f"[{row['timestamp']}] {msg}")
            y_pos -= 15
            if y_pos < 50: # Simple page overflow check
                break

    c.save()
    print(f"\n[SUCCESS] Professional report generated at: {output_path}")

if __name__ == "__main__":
    log_directory = "./logs"
    # Ensure the reports folder exists
    if not os.path.exists("./reports"):
        os.makedirs("./reports")
        
    log_df = parse_industrial_logs(log_directory)
    
    if not log_df.empty:
        generate_pdf_report(log_df, "./reports/System_Health_Report.pdf")
    else:
        print("No data to report.")