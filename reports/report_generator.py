# reports/report_generator.py
import csv
import os
import datetime
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

class ForensicReportGenerator:
    @staticmethod
    def export_csv(case_data, output_path):
        """Exports parsed evidence metadata into a structured CSV file."""
        try:
            with open(output_path, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Specimen ID", "File Name", "Directory Path", "Property Key", "Property Value"])
                
                for idx, file_meta in enumerate(case_data, start=1):
                    for k, v in file_meta["properties"]:
                        writer.writerow([f"EVIDENCE-{idx:03d}", file_meta["name"], file_meta["dir"], k, v])
            return True, f"CSV Matrix successfully exported to {output_path}"
        except Exception as e:
            return False, str(e)

    @staticmethod
    def generate_pdf_report(case_data, output_path, investigator_name="M.Mahendra Dhoni"):
        """Generates a branded DFIR Forensic Audit Report in PDF format."""
        try:
            doc = SimpleDocTemplate(output_path, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
            story = []
            styles = getSampleStyleSheet()

            # Custom Report Styles
