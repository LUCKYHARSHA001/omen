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
            title_style = ParagraphStyle('TitleStyle', parent=styles['Heading1'], fontSize=18, textColor=colors.HexColor('#7C3AED'), spaceAfter=10)
            meta_style = ParagraphStyle('MetaStyle', parent=styles['Normal'], fontSize=9, textColor=colors.HexColor('#212529'), spaceAfter=4)
            heading_style = ParagraphStyle('HeadingStyle', parent=styles['Heading2'], fontSize=12, textColor=colors.HexColor('#06B6D4'), spaceBefore=12, spaceAfter=6)

            # Header & Metadata
            story.append(Paragraph("🛡️ OMEN PHANTOM INTELLIGENCE SUITE — FORENSIC AUDIT REPORT", title_style))
            story.append(Paragraph(f"<b>Investigator / Lead:</b> {investigator_name}", meta_style))
            story.append(Paragraph(f"<b>Report Timestamp:</b> {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S IST')}", meta_style))
            story.append(Paragraph(f"<b>Total Ingested Evidence Specimens:</b> {len(case_data)} items", meta_style))
            story.append(Spacer(1, 15))

            # Render Each Evidence Item
            for idx, item in enumerate(case_data, start=1):
                story.append(Paragraph(f"SPECIMEN #{idx:03d}: {item['name']}", heading_style))
                
                table_data = [["Property Key", "Property Value"]]
                for k, v in item["properties"]:
                    table_data.append([str(k), str(v)[:80]]) # Truncate long strings for clean table alignment

                t = Table(table_data, colWidths=[180, 360])
                t.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0D0E15')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#06B6D4')),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 8),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CCCCCC')),
                ]))
                story.append(t)
                story.append(Spacer(1, 12))

            doc.build(story)
            return True, f"PDF Evidence Report generated safely at {output_path}"
        except Exception as e:
            return False, str(e)