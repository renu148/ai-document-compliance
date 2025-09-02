from docx import Document
from pathlib import Path


def write_docx(text: str, out_path: str) -> str:
doc = Document()
for line in text.split('\n'):
doc.add_paragraph(line)
Path(out_path).parent.mkdir(parents=True, exist_ok=True)
doc.save(out_path)
return out_path
