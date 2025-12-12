#!/usr/bin/env python3
import re
import sys

def markdown_to_html(markdown_text):
    """Convert Markdown to HTML with basic formatting."""
    # Simple Markdown to HTML conversion
    # Handle headers
    html = markdown_text
    
    # Convert headers
    html = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    
    # Convert bold (**bold**)
    html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html)
    
    # Convert italic (*italic*)
    html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html)
    
    # Convert Markdown tables to HTML tables
    # This is simplified - assumes proper Markdown table format
    lines = html.split('\n')
    in_table = False
    table_html = []
    result_lines = []
    
    for line in lines:
        if '|' in line and ('---' in line or '--' in line):
            # Table separator line
            continue
        elif '|' in line:
            if not in_table:
                in_table = True
                table_html = ['<table class="document-table">']
            
            # Parse table row
            cells = [cell.strip() for cell in line.split('|') if cell.strip() != '']
            if cells:
                row_html = '<tr>' + ''.join(f'<td>{cell}</td>' for cell in cells) + '</tr>'
                table_html.append(row_html)
        else:
            if in_table:
                in_table = False
                table_html.append('</table>')
                result_lines.append('\n'.join(table_html))
                table_html = []
            result_lines.append(line)
    
    if in_table:
        table_html.append('</table>')
        result_lines.append('\n'.join(table_html))
    
    html = '\n'.join(result_lines)
    
    # Convert paragraphs (wrap consecutive non-empty lines in <p>)
    lines = html.split('\n')
    in_paragraph = False
    paragraph_lines = []
    result_lines = []
    
    for line in lines:
        if line.strip() == '':
            if in_paragraph:
                in_paragraph = False
                result_lines.append('<p>' + ' '.join(paragraph_lines) + '</p>')
                paragraph_lines = []
            result_lines.append('')
        elif line.startswith('<') and line.endswith('>'):
            # HTML tag, not a paragraph
            if in_paragraph:
                in_paragraph = False
                result_lines.append('<p>' + ' '.join(paragraph_lines) + '</p>')
                paragraph_lines = []
            result_lines.append(line)
        else:
            in_paragraph = True
            paragraph_lines.append(line)
    
    if in_paragraph:
        result_lines.append('<p>' + ' '.join(paragraph_lines) + '</p>')
    
    html = '\n'.join(result_lines)
    
    return html

def create_html_document(markdown_file, output_file):
    """Create a styled HTML document from Markdown."""
    with open(markdown_file, 'r', encoding='utf-8') as f:
        markdown_content = f.read()
    
    # Extract title (first line without #)
    title = "Анкета оценки контроля COBIT"
    for line in markdown_content.split('\n'):
        if line.startswith('# '):
            title = line[2:].strip()
            break
    
    # Convert Markdown to basic HTML
    content_html = markdown_to_html(markdown_content)
    
    # Create full HTML document with styling
    html_template = f'''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        /* Document styling to mimic Word document */
        body {{
            font-family: "Times New Roman", Times, serif;
            font-size: 12pt;
            line-height: 1.5;
            margin: 2cm;
            color: #000000;
        }}
        
        h1 {{
            font-size: 16pt;
            font-weight: bold;
            text-align: center;
            margin-top: 24pt;
            margin-bottom: 24pt;
        }}
        
        h2 {{
            font-size: 14pt;
            font-weight: bold;
            margin-top: 18pt;
            margin-bottom: 12pt;
            text-decoration: underline;
        }}
        
        h3 {{
            font-size: 13pt;
            font-weight: bold;
            margin-top: 14pt;
            margin-bottom: 10pt;
        }}
        
        p {{
            margin-top: 6pt;
            margin-bottom: 6pt;
            text-align: justify;
        }}
        
        .document-table {{
            border-collapse: collapse;
            width: 100%;
            margin-top: 12pt;
            margin-bottom: 12pt;
            border: 1px solid #000000;
        }}
        
        .document-table th {{
            border: 1px solid #000000;
            padding: 4pt 8pt;
            background-color: #f2f2f2;
            font-weight: bold;
            text-align: center;
        }}
        
        .document-table td {{
            border: 1px solid #000000;
            padding: 4pt 8pt;
            vertical-align: top;
        }}
        
        .document-table tr:nth-child(even) {{
            background-color: #f9f9f9;
        }}
        
        .page-break {{
            page-break-after: always;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 24pt;
        }}
        
        .footer {{
            text-align: center;
            font-size: 10pt;
            color: #666666;
            margin-top: 24pt;
            border-top: 1px solid #cccccc;
            padding-top: 6pt;
        }}
        
        .note {{
            font-style: italic;
            color: #666666;
            margin-left: 12pt;
            margin-right: 12pt;
        }}
        
        .rating-table {{
            width: 80%;
            margin-left: auto;
            margin-right: auto;
        }}
        
        .rating-table td:first-child {{
            font-weight: bold;
            width: 20%;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>{title}</h1>
        <p><em>Перевод с английского на русский</em></p>
        <p><strong>COBIT Control Assessment Questionnaire - Русская версия</strong></p>
    </div>
    
    <div class="content">
        {content_html}
    </div>
    
    <div class="footer">
        <p>Страница 1</p>
        <p>© Перевод выполнен автоматически. Оригинальный документ: COBIT Control Assessment Questionnaire</p>
    </div>
</body>
</html>'''
    
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_template)
    
    print(f"HTML file created: {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python create_html.py <input_markdown> <output_html>")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    create_html_document(input_file, output_file)