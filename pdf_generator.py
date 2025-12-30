from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from datetime import datetime

def generate_grade(percentage):
    """Calculate grade based on percentage"""
    if percentage >= 90:
        return 'A+'
    elif percentage >= 80:
        return 'A'
    elif percentage >= 70:
        return 'B'
    elif percentage >= 60:
        return 'C'
    elif percentage >= 50:
        return 'D'
    else:
        return 'F'

def generate_result_pdf(student, results):
    """Generate a PDF report card for a student"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=30, leftMargin=30, topMargin=30, bottomMargin=18)
    
    elements = []
    styles = getSampleStyleSheet()
    
    # Title Style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Add School/College Header
    title = Paragraph("STUDENT RESULT CARD", title_style)
    elements.append(title)
    elements.append(Spacer(1, 0.2 * inch))
    
    # Student Information
    student_info_style = ParagraphStyle(
        'StudentInfo',
        parent=styles['Normal'],
        fontSize=12,
        textColor=colors.black,
        spaceAfter=6,
        alignment=TA_LEFT
    )
    
    elements.append(Paragraph(f"<b>Student Name:</b> {student.name}", student_info_style))
    elements.append(Paragraph(f"<b>Roll Number:</b> {student.roll_number}", student_info_style))
    elements.append(Paragraph(f"<b>Class:</b> {student.class_name}", student_info_style))
    elements.append(Paragraph(f"<b>Date:</b> {datetime.now().strftime('%d-%m-%Y')}", student_info_style))
    elements.append(Spacer(1, 0.3 * inch))
    
    # Results Table
    table_data = [['Subject', 'Marks Obtained', 'Max Marks', 'Percentage', 'Grade']]
    
    total_marks = 0
    total_max = 0
    
    for result in results:
        percentage = result.calculate_percentage()
        grade = generate_grade(percentage)
        table_data.append([
            result.subject,
            str(result.marks_obtained),
            str(result.max_marks),
            f"{percentage:.2f}%",
            grade
        ])
        total_marks += result.marks_obtained
        total_max += result.max_marks
    
    # Add total row
    overall_percentage = (total_marks / total_max * 100) if total_max > 0 else 0
    overall_grade = generate_grade(overall_percentage)
    table_data.append(['Total', str(total_marks), str(total_max), f"{overall_percentage:.2f}%", overall_grade])
    
    # Create table
    table = Table(table_data, colWidths=[2.5*inch, 1.2*inch, 1.2*inch, 1.2*inch, 0.8*inch])
    
    # Style the table
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#ecf0f1')),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ROWBACKGROUNDS', (0, 1), (-1, -2), [colors.white, colors.HexColor('#f8f9fa')]),
    ]))
    
    elements.append(table)
    elements.append(Spacer(1, 0.5 * inch))
    
    # Footer
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=10,
        textColor=colors.grey,
        alignment=TA_CENTER
    )
    
    if overall_percentage >= 50:
        result_text = f"<b>Result: PASS</b> | Overall Grade: {overall_grade}"
        color = colors.green
    else:
        result_text = f"<b>Result: FAIL</b> | Overall Grade: {overall_grade}"
        color = colors.red
    
    result_para = Paragraph(result_text, footer_style)
    elements.append(result_para)
    elements.append(Spacer(1, 0.3 * inch))
    
    signature_style = ParagraphStyle(
        'Signature',
        parent=styles['Normal'],
        fontSize=10,
        alignment=TA_CENTER
    )
    elements.append(Paragraph("_______________________", signature_style))
    elements.append(Paragraph("Principal's Signature", signature_style))
    
    # Build PDF
    doc.build(elements)
    buffer.seek(0)
    return buffer
