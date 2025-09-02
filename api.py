import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.responses import FileResponse
from pathlib import Path
import uuid
import os
from .extractor import extract_text
from .agent import gpt_assess_and_rewrite, rule_based_report, rewrite_with_gpt
from .utils import write_docx
from .config import settings

app = FastAPI(title='AI Document Compliance')

UPLOAD_DIR = Path(settings.TEMP_DIR)
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXT = {'.pdf', '.docx'}


@app.post('/upload')
async def upload_file(file: UploadFile = File(...)):
ext = Path(file.filename).suffix.lower()
if ext not in ALLOWED_EXT:
raise HTTPException(400, 'Unsupported file type')
size = 0
tmp_name = UPLOAD_DIR / f"{uuid.uuid4().hex}{ext}"
with tmp_name.open('wb') as f:
contents = await file.read()
size = len(contents)
max_bytes = settings.MAX_UPLOAD_MB * 1024 * 1024
if size > max_bytes:
raise HTTPException(413, 'File too large')
f.write(contents)

text = extract_text(str(tmp_name))
rule_report = rule_based_report(text)
gpt_report = gpt_assess_and_rewrite(text)

return {'file_id': tmp_name.name, 'rule_report': rule_report, 'gpt_report': gpt_report}
@app.post('/rewrite')
async def rewrite(file_id: str = Form(...), guidelines: str = Form('')):
path = UPLOAD_DIR / file_id
if not path.exists():
raise HTTPException(404, 'file not found')
text = extract_text(str(path))
new_text = rewrite_with_gpt(text, guidelines)
out_name = UPLOAD_DIR / f"rewritten_{uuid.uuid4().hex}.docx"
write_docx(new_text, str(out_name))
return {'download': str(out_name.name)}
@app.get('/download/{fname}')
async def download(fname: str):
path = UPLOAD_DIR / fname
if not path.exists():
raise HTTPException(404, 'file not found')
return FileResponse(path, filename=fname)
