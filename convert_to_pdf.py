#!/usr/bin/env python3
"""
Convert Markdown reports to PDF format.
Supports Lab 1 and Lab 2 reports.
"""

import os
import markdown2
from weasyprint import HTML, CSS
from pathlib import Path

def convert_md_to_pdf(md_file: str, pdf_file: str) -> bool:
    """
    Convert Markdown file to PDF.
    
    Args:
        md_file: Path to markdown file
        pdf_file: Path to output PDF file
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Read markdown file
        with open(md_file, 'r', encoding='utf-8') as f:
            md_content = f.read()
        
        # Convert markdown to HTML
        html_content = markdown2.markdown(md_content, extras=['tables', 'fenced-code-blocks'])
        
        # Add CSS styling for better PDF appearance
        css_string = """
        <style>
            body {
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 1000px;
                margin: 0 auto;
                padding: 20px;
                background: white;
            }
            
            h1 {
                color: #2c3e50;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
                page-break-after: avoid;
            }
            
            h2 {
                color: #34495e;
                margin-top: 30px;
                page-break-after: avoid;
            }
            
            h3 {
                color: #7f8c8d;
                page-break-after: avoid;
            }
            
            code {
                background-color: #f4f4f4;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
            }
            
            pre {
                background-color: #f4f4f4;
                border-left: 4px solid #3498db;
                padding: 10px;
                overflow-x: auto;
                page-break-inside: avoid;
            }
            
            table {
                width: 100%;
                border-collapse: collapse;
                margin: 15px 0;
                page-break-inside: avoid;
            }
            
            th, td {
                border: 1px solid #bdc3c7;
                padding: 10px;
                text-align: left;
            }
            
            th {
                background-color: #3498db;
                color: white;
                font-weight: bold;
            }
            
            tr:nth-child(even) {
                background-color: #ecf0f1;
            }
            
            a {
                color: #3498db;
                text-decoration: none;
            }
            
            a:hover {
                text-decoration: underline;
            }
            
            blockquote {
                border-left: 4px solid #bdc3c7;
                padding-left: 15px;
                margin-left: 0;
                color: #7f8c8d;
            }
            
            .check {
                color: green;
            }
            
            .cross {
                color: red;
            }
            
            @page {
                margin: 2cm;
                @bottom-center {
                    content: "Page " counter(page) " of " counter(pages);
                }
            }
        </style>
        """
        
        # Combine CSS and HTML
        full_html = css_string + html_content
        
        # Convert to PDF using weasyprint
        HTML(string=full_html).write_pdf(pdf_file)
        
        print(f"✅ Successfully converted: {md_file} → {pdf_file}")
        return True
        
    except Exception as e:
        print(f"❌ Error converting {md_file}: {str(e)}")
        return False


def main():
    """Main function to convert all reports."""
    
    print("=" * 60)
    print("Markdown to PDF Report Converter")
    print("=" * 60)
    print()
    
    # Define files to convert
    reports = [
        {
            'md': 'docs/lab1_report_enhanced.md',
            'pdf': 'docs/Lab1_Report.pdf',
            'name': 'Lab 1 Report'
        },
        {
            'md': 'docs/lab2_report_enhanced.md',
            'pdf': 'docs/Lab2_Report.pdf',
            'name': 'Lab 2 Report'
        }
    ]
    
    success_count = 0
    
    for report in reports:
        print(f"Converting: {report['name']}")
        print(f"  Input:  {report['md']}")
        print(f"  Output: {report['pdf']}")
        
        if os.path.exists(report['md']):
            if convert_md_to_pdf(report['md'], report['pdf']):
                success_count += 1
                print(f"  ✅ Status: Complete")
            else:
                print(f"  ❌ Status: Failed")
        else:
            print(f"  ❌ Error: File not found")
        
        print()
    
    print("=" * 60)
    print(f"Conversion Summary: {success_count}/{len(reports)} reports converted")
    print("=" * 60)
    print()
    
    if success_count == len(reports):
        print("✅ All reports successfully converted to PDF!")
        print()
        print("PDF Files Ready for Submission:")
        for report in reports:
            print(f"  • {report['pdf']}")
    else:
        print("⚠️  Some reports failed to convert. Please check errors above.")
    
    return success_count == len(reports)


if __name__ == "__main__":
    main()
