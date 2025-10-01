from fpdf import FPDF
import os
from datetime import datetime

class PDFGenerator:
    def __init__(self):
        self.output_dir = 'generated_pdfs'
        os.makedirs(self.output_dir, exist_ok=True)
    
    def generate_case_pdf(self, case_data):
        """Generate PDF for case details"""
        pdf = FPDF()
        pdf.add_page()
        
        # Set fonts
        pdf.set_font('Arial', 'B', 16)
        
        # Title
        pdf.cell(0, 10, 'Case Details Report', 0, 1, 'C')
        pdf.ln(5)
        
        # Case Number
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 10, f"Case Number: {case_data.get('case_number', 'N/A')}", 0, 1)
        pdf.ln(3)
        
        # Court Type
        pdf.set_font('Arial', '', 11)
        pdf.cell(0, 8, f"Court Type: {case_data.get('court_type', 'N/A').upper()}", 0, 1)
        pdf.ln(2)
        
        # Parties
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, 'Parties:', 0, 1)
        pdf.set_font('Arial', '', 11)
        
        parties = case_data.get('parties', {})
        pdf.cell(0, 7, f"Petitioner: {parties.get('petitioner', 'N/A')}", 0, 1)
        pdf.cell(0, 7, f"Respondent: {parties.get('respondent', 'N/A')}", 0, 1)
        pdf.ln(3)
        
        # Dates
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, 'Important Dates:', 0, 1)
        pdf.set_font('Arial', '', 11)
        pdf.cell(0, 7, f"Filing Date: {case_data.get('filing_date', 'N/A')}", 0, 1)
        pdf.cell(0, 7, f"Next Hearing: {case_data.get('next_hearing_date', 'N/A')}", 0, 1)
        pdf.ln(3)
        
        # Status
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, f"Status: {case_data.get('status', 'N/A')}", 0, 1)
        pdf.ln(5)
        
        # Case History
        case_history = case_data.get('case_history', [])
        if case_history:
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, 'Case History:', 0, 1)
            pdf.set_font('Arial', '', 10)
            
            for event in case_history:
                pdf.cell(0, 6, f"  {event.get('date', 'N/A')}: {event.get('event', 'N/A')}", 0, 1)
            pdf.ln(3)
        
        # Orders
        orders = case_data.get('orders', [])
        if orders:
            pdf.set_font('Arial', 'B', 12)
            pdf.cell(0, 8, 'Orders:', 0, 1)
            pdf.set_font('Arial', '', 10)
            
            for order in orders:
                pdf.cell(0, 6, f"  {order.get('date', 'N/A')}: {order.get('order', 'N/A')}", 0, 1)
        
        # Footer
        pdf.ln(10)
        pdf.set_font('Arial', 'I', 9)
        pdf.cell(0, 5, f"Generated on: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", 0, 1, 'C')
        
        # Save PDF
        filename = f"case_{case_data.get('case_number', 'unknown').replace('/', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        pdf.output(filepath)
        
        return filepath
    
    def generate_causelist_pdf(self, causelist_data):
        """Generate PDF for causelist"""
        pdf = FPDF()
        pdf.add_page()
        
        # Title
        pdf.set_font('Arial', 'B', 16)
        pdf.cell(0, 10, 'Daily Cause List', 0, 1, 'C')
        pdf.ln(3)
        
        # Court and Date
        pdf.set_font('Arial', 'B', 12)
        pdf.cell(0, 8, f"Court: {causelist_data.get('court_name', 'N/A')}", 0, 1)
        pdf.cell(0, 8, f"Date: {causelist_data.get('date', 'N/A')}", 0, 1)
        pdf.ln(5)
        
        # Table Header
        pdf.set_font('Arial', 'B', 11)
        pdf.cell(20, 8, 'Sr. No', 1, 0, 'C')
        pdf.cell(50, 8, 'Case Number', 1, 0, 'C')
        pdf.cell(80, 8, 'Parties', 1, 0, 'C')
        pdf.cell(30, 8, 'Time', 1, 1, 'C')
        
        # Table Data
        pdf.set_font('Arial', '', 10)
        cases = causelist_data.get('cases', [])
        
        for case in cases:
            pdf.cell(20, 7, str(case.get('sr_no', '')), 1, 0, 'C')
            pdf.cell(50, 7, case.get('case_number', ''), 1, 0, 'L')
            pdf.cell(80, 7, case.get('parties', ''), 1, 0, 'L')
            pdf.cell(30, 7, case.get('time', ''), 1, 1, 'C')
        
        # Footer
        pdf.ln(5)
        pdf.set_font('Arial', 'I', 9)
        pdf.cell(0, 5, f"Generated on: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}", 0, 1, 'C')
        
        # Save PDF
        filename = f"causelist_{causelist_data.get('date', 'unknown')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        filepath = os.path.join(self.output_dir, filename)
        pdf.output(filepath)
        
        return filepath