import pdfplumber
from docx import Document
from pathlib import Path

ALLOWED = {'.pdf', '.docx'}


def extract_text_from_pdf(path: str) -> str:
text_parts = []
with pdfplumber.open(path) as pdf:
for page in pdf.pages:
txt = page.extract_text() or ""
text_parts.append(txt)
return "\n".join(text_parts)
def extract_text_from_docx(path: str) -> str:
doc = Document(path)
return "\n".join(p.text for p in doc.paragraphs)

def extract_text(path: str) -> str:
ext = Path(path).suffix.lower()
if ext == '.pdf':
return extract_text_from_pdf(path)
if ext == '.docx':
return extract_text_from_docx(path)
raise ValueError('Unsupported file type')
