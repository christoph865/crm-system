"""
Utility functions for exporting CRM data to CSV and PDF formats.
"""

import csv
import io
from datetime import datetime
from decimal import Decimal
from django.http import HttpResponse

try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT
    HAS_REPORTLAB = True
except ImportError:
    HAS_REPORTLAB = False


def export_companies_to_csv(companies):
    """Export companies to CSV format."""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="companies_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"'
    
    writer = csv.writer(response)
    writer.writerow([
        'Company Name', 'Industry', 'Status', 'Website', 'Email', 'Phone',
        'Address', 'City', 'State', 'Country', 'Postal Code',
        'Annual Revenue', 'Employee Count', 'Created Date', 'Updated Date'
    ])
    
    for company in companies:
        writer.writerow([
            company.name,
            company.industry or '',
            company.get_status_display(),
            company.website or '',
            company.email or '',
            company.phone or '',
            company.address or '',
            company.city or '',
            company.state or '',
            company.country or '',
            company.postal_code or '',
            float(company.annual_revenue or 0),
            company.employee_count or 0,
            company.created_at.strftime('%Y-%m-%d %H:%M') if company.created_at else '',
            company.updated_at.strftime('%Y-%m-%d %H:%M') if company.updated_at else '',
        ])
    
    return response


def export_contacts_to_csv(contacts):
    """Export contacts to CSV format."""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="contacts_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"'
    
    writer = csv.writer(response)
    writer.writerow([
        'First Name', 'Last Name', 'Job Title', 'Company', 'Email', 'Phone',
        'Mobile', 'Address', 'City', 'State', 'Country', 'Postal Code',
        'LinkedIn URL', 'Twitter Handle', 'Created Date', 'Updated Date'
    ])
    
    for contact in contacts:
        writer.writerow([
            contact.first_name,
            contact.last_name,
            contact.job_title or '',
            contact.company.name if contact.company else '',
            contact.email or '',
            contact.phone or '',
            contact.mobile or '',
            contact.address or '',
            contact.city or '',
            contact.state or '',
            contact.country or '',
            contact.postal_code or '',
            contact.linkedin_url or '',
            contact.twitter_handle or '',
            contact.created_at.strftime('%Y-%m-%d %H:%M') if contact.created_at else '',
            contact.updated_at.strftime('%Y-%m-%d %H:%M') if contact.updated_at else '',
        ])
    
    return response


def export_deals_to_csv(deals):
    """Export deals to CSV format."""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="deals_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv"'
    
    writer = csv.writer(response)
    writer.writerow([
        'Deal Title', 'Company', 'Contact', 'Amount', 'Currency', 'Status',
        'Stage', 'Probability (%)', 'Expected Close Date', 'Actual Close Date',
        'Description', 'Created Date', 'Updated Date'
    ])
    
    for deal in deals:
        writer.writerow([
            deal.title,
            deal.company.name if deal.company else '',
            deal.contact.full_name if deal.contact else '',
            float(deal.amount or 0),
            deal.currency,
            deal.get_status_display(),
            deal.get_stage_display(),
            deal.probability or 0,
            deal.expected_close_date.strftime('%Y-%m-%d') if deal.expected_close_date else '',
            deal.actual_close_date.strftime('%Y-%m-%d') if deal.actual_close_date else '',
            deal.description or '',
            deal.created_at.strftime('%Y-%m-%d %H:%M') if deal.created_at else '',
            deal.updated_at.strftime('%Y-%m-%d %H:%M') if deal.updated_at else '',
        ])
    
    return response


if HAS_REPORTLAB:
    def export_companies_to_pdf(companies):
        """Export companies to PDF format."""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
        elements = []
        
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            textColor=colors.HexColor('#0d6efd'),
            spaceAfter=20,
            alignment=TA_CENTER
        )
        
        # Add title
        elements.append(Paragraph(f'Companies Report - {datetime.now().strftime("%Y-%m-%d %H:%M")}', title_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Create table data
        table_data = [['Company', 'Industry', 'Status', 'Email', 'Phone', 'Revenue', 'Employees']]
        
        for company in companies[:100]:  # Limit to 100 for PDF readability
            table_data.append([
                company.name[:20],
                company.industry[:15] if company.industry else '',
                company.get_status_display()[:10],
                company.email[:20] if company.email else '',
                company.phone[:15] if company.phone else '',
                f"${float(company.annual_revenue or 0):,.0f}",
                str(company.employee_count or 0),
            ])
        
        # Create table with styling
        table = Table(table_data, colWidths=[1.2*inch, 1*inch, 0.8*inch, 1.3*inch, 1*inch, 1*inch, 0.7*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#0d6efd')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')]),
        ]))
        
        elements.append(table)
        doc.build(elements)
        
        buffer.seek(0)
        response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="companies_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf"'
        
        return response

    def export_deals_to_pdf(deals):
        """Export deals to PDF format."""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter, topMargin=0.5*inch, bottomMargin=0.5*inch)
        elements = []
        
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=16,
            textColor=colors.HexColor('#0d6efd'),
            spaceAfter=20,
            alignment=TA_CENTER
        )
        
        # Add title
        elements.append(Paragraph(f'Deals Report - {datetime.now().strftime("%Y-%m-%d %H:%M")}', title_style))
        elements.append(Spacer(1, 0.2*inch))
        
        # Create table data
        table_data = [['Deal', 'Company', 'Amount', 'Status', 'Stage', 'Prob%', 'Close Date']]
        
        for deal in deals[:100]:  # Limit to 100 for PDF readability
            table_data.append([
                deal.title[:20],
                deal.company.name[:15] if deal.company else '',
                f"${float(deal.amount or 0):,.0f}",
                deal.get_status_display()[:10],
                deal.get_stage_display()[:12],
                f"{deal.probability or 0}%",
                deal.expected_close_date.strftime('%Y-%m-%d') if deal.expected_close_date else '',
            ])
        
        # Create table with styling
        table = Table(table_data, colWidths=[1.2*inch, 1.2*inch, 1*inch, 1*inch, 1*inch, 0.7*inch, 1*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#28a745')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f5f5')]),
        ]))
        
        elements.append(table)
        doc.build(elements)
        
        buffer.seek(0)
        response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="deals_{datetime.now().strftime("%Y%m%d_%H%M%S")}.pdf"'
        
        return response

