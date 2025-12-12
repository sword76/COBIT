#!/usr/bin/env python3
import sys

packages_to_check = [
    'reportlab',
    'fpdf',
    'pypdf2',
    'pypdf',
    'pdfkit',
    'weasyprint',
    'docx',
    'python-docx',
    'comtypes',
    'win32com',
    'unoserver',
    'pandoc',
]

print("Checking available Python packages for PDF/DOCX conversion:")
print("=" * 60)

available = []
for package in packages_to_check:
    try:
        __import__(package)
        available.append(package)
        print(f"✓ {package}")
    except ImportError:
        print(f"✗ {package}")

print("\n" + "=" * 60)
print(f"Available packages: {len(available)} of {len(packages_to_check)}")
if available:
    print("Available:", ", ".join(available))
    
# Check system commands
print("\nChecking system commands:")
import subprocess
for cmd in ['libreoffice', 'soffice', 'unoconv', 'pandoc', 'wkhtmltopdf']:
    try:
        subprocess.run(['which', cmd], check=True, capture_output=True)
        print(f"✓ {cmd}")
    except:
        print(f"✗ {cmd}")