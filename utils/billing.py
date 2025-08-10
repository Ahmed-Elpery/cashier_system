import os
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.units import mm, inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
from datetime import datetime
import locale

def generate_invoice(db, order_id):
    """
    Generate a professional PDF invoice for the given order_id using the database instance db.
    The PDF is saved in the 'invoices' folder as 'invoice_<order_id>.pdf'.
    """
    # Get order data
    order_data = db.get_order_by_id(order_id)
    if not order_data:
        raise Exception(f"Order {order_id} not found.")
    
    order = order_data['order']
    items = order_data['items']

    # Prepare invoice directory
    invoice_dir = Path(__file__).parent.parent / 'invoices'
    invoice_dir.mkdir(exist_ok=True)
    invoice_path = invoice_dir / f"invoice_{order_id}.pdf"

    # Create PDF document
    doc = SimpleDocTemplate(str(invoice_path), pagesize=A4)
    story = []
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=20,
        alignment=1,  # Center
        textColor=colors.HexColor('#2c3e50')
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=15,
        alignment=1,  # Center
        textColor=colors.HexColor('#7f8c8d')
    )
    
    header_style = ParagraphStyle(
        'CustomHeader',
        parent=styles['Heading3'],
        fontSize=14,
        spaceAfter=10,
        textColor=colors.HexColor('#34495e')
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=6,
        textColor=colors.HexColor('#2c3e50')
    )
    
    # Restaurant header
    story.append(Paragraph("🍽️ ELPERY GRILL", title_style))
    story.append(Paragraph("Restaurant & Grill House", subtitle_style))
    story.append(Spacer(1, 20))
    
    # Invoice details section
    story.append(Paragraph("INVOICE", header_style))
    story.append(Spacer(1, 10))
    
    # Create invoice info table
    invoice_info_data = [
        ['Invoice Number:', f"INV-{order_id:06d}"],
        ['Order Date:', str(order['date'])],
        ['Order Time:', datetime.now().strftime("%H:%M:%S")],
        ['Status:', 'Completed']
    ]
    
    invoice_info_table = Table(invoice_info_data, colWidths=[2*inch, 3*inch])
    invoice_info_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor('#2c3e50')),
    ]))
    
    story.append(invoice_info_table)
    story.append(Spacer(1, 20))
    
    # Items table
    story.append(Paragraph("Order Details", header_style))
    story.append(Spacer(1, 10))
    
    # Table headers
    table_data = [['Item Name', 'Category', 'Qty', 'Unit Price', 'Total']]
    
    # Add items
    subtotal = 0
    for item in items:
        total = item['price'] * item['quantity']
        subtotal += total
        table_data.append([
            item['name'],
            item['category'] if 'category' in item.keys() else 'General',
            str(item['quantity']),
            f"${item['price']:.2f}",
            f"${total:.2f}"
        ])
    
    # Create items table
    items_table = Table(table_data, colWidths=[2.5*inch, 1.5*inch, 0.8*inch, 1.2*inch, 1*inch])
    items_table.setStyle(TableStyle([
        # Header styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        
        # Data rows styling
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('ALIGN', (2, 1), (2, -1), 'CENTER'),  # Quantity center
        ('ALIGN', (3, 1), (-1, -1), 'RIGHT'),   # Price columns right
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
        
        # Alternating row colors
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#ecf0f1'), colors.white]),
    ]))
    
    story.append(items_table)
    story.append(Spacer(1, 20))
    
    # Totals section
    tax_rate = 0.05  # 5% tax
    tax_amount = subtotal * tax_rate
    total_amount = subtotal + tax_amount
    
    totals_data = [
        ['Subtotal:', f"${subtotal:.2f}"],
        ['Tax (5%):', f"${tax_amount:.2f}"],
        ['Total:', f"${total_amount:.2f}"]
    ]
    
    totals_table = Table(totals_data, colWidths=[1*inch, 1*inch])
    totals_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor('#27ae60')),
    ]))
    
    story.append(totals_table)
    story.append(Spacer(1, 30))
    
    # Footer
    footer_text = """
    <para align="center">
    <b>Thank you for dining with us!</b><br/>
    We hope you enjoyed your meal.<br/>
    Please visit us again soon.
    </para>
    """
    story.append(Paragraph(footer_text, normal_style))
    story.append(Spacer(1, 20))
    
    # Contact information
    contact_text = """
    <para align="center">
    <b>Contact Information:</b><br/>
    Phone: +1 (555) 123-4567<br/>
    Email: info@elperygrill.com<br/>
    Address: 123 Restaurant Street, City, State 12345
    </para>
    """
    story.append(Paragraph(contact_text, normal_style))
    
    # Build PDF
    doc.build(story)
    
    return str(invoice_path)

def print_invoice(db, order_id):
    """
    Generate and print invoice for the given order.
    This function both saves the PDF and can trigger printing.
    """
    try:
        # Generate the invoice
        invoice_path = generate_invoice(db, order_id)
        
        # Try to open the PDF for printing (platform dependent)
        import platform
        import subprocess
        
        system = platform.system()
        
        if system == "Windows":
            # Windows - try multiple methods to open PDF
            try:
                # Method 1: os.startfile
                os.startfile(invoice_path)
                print(f"PDF opened successfully using os.startfile: {invoice_path}")
            except Exception as startfile_error:
                print(f"os.startfile failed: {startfile_error}")
                try:
                    # Method 2: subprocess with start command
                    subprocess.run(["start", str(invoice_path)], shell=True, check=True)
                    print(f"PDF opened successfully using subprocess start: {invoice_path}")
                except Exception as subprocess_error:
                    print(f"subprocess start failed: {subprocess_error}")
                    # Method 3: try to open with default browser
                    try:
                        subprocess.run(["cmd", "/c", "start", str(invoice_path)], check=True)
                        print(f"PDF opened successfully using cmd start: {invoice_path}")
                    except Exception as cmd_error:
                        print(f"cmd start failed: {cmd_error}")
                        raise Exception(f"All Windows PDF opening methods failed: {startfile_error}, {subprocess_error}, {cmd_error}")
        elif system == "Darwin":  # macOS
            subprocess.run(["open", invoice_path], check=True)
            print(f"PDF opened successfully on macOS: {invoice_path}")
        else:  # Linux
            subprocess.run(["xdg-open", invoice_path], check=True)
            print(f"PDF opened successfully on Linux: {invoice_path}")
            
        return invoice_path
        
    except Exception as e:
        print(f"Error in print_invoice: {str(e)}")
        raise Exception(f"Failed to print invoice: {str(e)}")

def generate_invoice_preview(order, items):
    """
    Generate a preview invoice for an order that hasn't been saved yet.
    This is useful for showing customers what the final invoice will look like.
    """
    # Prepare invoice directory
    invoice_dir = Path(__file__).parent.parent / 'invoices'
    invoice_dir.mkdir(exist_ok=True)
    invoice_path = invoice_dir / f"preview_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

    # Create PDF document
    doc = SimpleDocTemplate(str(invoice_path), pagesize=A4)
    story = []
    
    # Get styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=20,
        alignment=1,  # Center
        textColor=colors.HexColor('#2c3e50')
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=15,
        alignment=1,  # Center
        textColor=colors.HexColor('#7f8c8d')
    )
    
    header_style = ParagraphStyle(
        'CustomHeader',
        parent=styles['Heading3'],
        fontSize=14,
        spaceAfter=10,
        textColor=colors.HexColor('#34495e')
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=6,
        textColor=colors.HexColor('#2c3e50')
    )
    
    # Restaurant header
    story.append(Paragraph("🍽️ ELPERY GRILL", title_style))
    story.append(Paragraph("Restaurant & Grill House", subtitle_style))
    story.append(Spacer(1, 20))
    
    # Preview notice
    preview_style = ParagraphStyle(
        'PreviewNotice',
        parent=styles['Normal'],
        fontSize=12,
        spaceAfter=15,
        alignment=1,  # Center
        textColor=colors.HexColor('#e74c3c'),
        backColor=colors.HexColor('#fdf2f2')
    )
    story.append(Paragraph("PREVIEW - NOT A FINAL INVOICE", preview_style))
    story.append(Spacer(1, 20))
    
    # Invoice details section
    story.append(Paragraph("ORDER PREVIEW", header_style))
    story.append(Spacer(1, 10))
    
    # Create invoice info table
    invoice_info_data = [
        ['Order Type:', 'Preview'],
        ['Date:', order['date']],
        ['Time:', datetime.now().strftime("%H:%M:%S")],
        ['Status:', 'Pending']
    ]
    
    invoice_info_table = Table(invoice_info_data, colWidths=[2*inch, 3*inch])
    invoice_info_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor('#2c3e50')),
    ]))
    
    story.append(invoice_info_table)
    story.append(Spacer(1, 20))
    
    # Items table
    story.append(Paragraph("Order Details", header_style))
    story.append(Spacer(1, 10))
    
    # Table headers
    table_data = [['Item Name', 'Category', 'Qty', 'Unit Price', 'Total']]
    
    # Add items
    subtotal = 0
    for item in items:
        total = item['price'] * item['quantity']
        subtotal += total
        table_data.append([
            item['name'],
            item['category'] if 'category' in item.keys() else 'General',
            str(item['quantity']),
            f"${item['price']:.2f}",
            f"${total:.2f}"
        ])
    
    # Create items table
    items_table = Table(table_data, colWidths=[2.5*inch, 1.5*inch, 0.8*inch, 1.2*inch, 1*inch])
    items_table.setStyle(TableStyle([
        # Header styling
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
        
        # Data rows styling
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('ALIGN', (2, 1), (2, -1), 'CENTER'),  # Quantity center
        ('ALIGN', (3, 1), (-1, -1), 'RIGHT'),   # Price columns right
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#bdc3c7')),
        
        # Alternating row colors
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#ecf0f1'), colors.white]),
    ]))
    
    story.append(items_table)
    story.append(Spacer(1, 20))
    
    # Totals section
    tax_rate = 0.05  # 5% tax
    tax_amount = subtotal * tax_rate
    total_amount = subtotal + tax_amount
    
    totals_data = [
        ['Subtotal:', f"${subtotal:.2f}"],
        ['Tax (5%):', f"${tax_amount:.2f}"],
        ['Total:', f"${total_amount:.2f}"]
    ]
    
    totals_table = Table(totals_data, colWidths=[1*inch, 1*inch])
    totals_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (1, 0), (1, -1), colors.HexColor('#27ae60')),
    ]))
    
    story.append(totals_table)
    story.append(Spacer(1, 30))
    
    # Footer
    footer_text = """
    <para align="center">
    <b>This is a preview of your order.</b><br/>
    Complete the order to generate the final invoice.<br/>
    Thank you for choosing Elpery Grill!
    </para>
    """
    story.append(Paragraph(footer_text, normal_style))
    story.append(Spacer(1, 20))
    
    # Contact information
    contact_text = """
    <para align="center">
    <b>Contact Information:</b><br/>
    Phone: +1 (555) 123-4567<br/>
    Email: info@elperygrill.com<br/>
    Address: 123 Restaurant Street, City, State 12345
    </para>
    """
    story.append(Paragraph(contact_text, normal_style))
    
    # Build PDF
    doc.build(story)
    
    return str(invoice_path) 