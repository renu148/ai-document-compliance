from fastapi.testclient import TestClient
from app.api import app
from pathlib import Path

client = TestClient(app)


def test_upload_unsupported():
r = client.post('/upload', files={'file': ('test.txt', b'hello')})
assert r.status_code == 400


def test_upload_and_rewrite_sample_docx():
sample = Path('tests/sample_docs/sample.docx')
if not sample.exists():
pytest.skip('no sample doc')
with open(sample, 'rb') as f:
r = client.post('/upload', files={'file': ('sample.docx', f, 'application/vnd.openxmlformats-officedocument.wordprocessingml.document')})
assert r.status_code == 200
body = r.json()
assert 'file_id' in body
fid = body['file_id']
r2 = client.post('/rewrite', data={'file_id': fid, 'guidelines': 'Be concise.'})
assert r2.status_code == 200
dl = r2.json()['download']
# try download
r3 = client.get(f'/download/{dl}')
assert r3.status_code == 200
