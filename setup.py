import os
from setuptools import setup

def package_data(pkg, roots):
    """Generic function to find package_data."""
    data = []
    for root in roots:
        for dirname, _, files in os.walk(os.path.join(pkg, root)):
            for fname in files:
                data.append(os.path.relpath(os.path.join(dirname, fname), pkg))
    return {pkg: data}

setup(
    name='la-pdf-xblock',
    version='0.1.0',
    description='L&A PDF Embed XBlock — Nhúng tài liệu PDF (Google Drive public link) vào bài học.',
    packages=[
        'la_pdf',
    ],
    install_requires=[
        'XBlock',
    ],
    entry_points={
        'xblock.v1': [
            'la_pdf = la_pdf.la_pdf:PdfXBlock',
        ]
    },
    package_data=package_data("la_pdf", ["static", "public"]),
)
