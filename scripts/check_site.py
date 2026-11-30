from pathlib import Path
import json, re
root=Path(__file__).resolve().parents[1]
site=root/'docs'
assert (site/'index.html').is_file()
assert (site/'programa/progreso.html').is_file()
assert json.loads((root/'programa.json').read_text())==json.loads((site/'programa.json').read_text())
for ch in json.loads((site/'programa.json').read_text())['capitulos']:
    if ch['apuntes']:
        f=site/ch['apuntes']; assert f.is_file(),f
        if ch['id']=='4':
            s=f.read_text()
            assert len(re.findall(r'<div class="recurso" data-slide="\d+"',s))==72
            assert 'body{margin:0;width:100%;max-width:none' in s
print("PASS: site files, registry and interactive chapter structure. Browser validation remains pending.")

per=json.loads((root/"fuentes/per/cronograma.json").read_text())
assert per==json.loads((site/"programa/per-cronograma.json").read_text())
assert [w["id"] for w in per["semanas"]]==list(range(1,9))
assert (site/"programa/per.html").is_file()
assert len(re.findall(r'class="diapositiva"', (site/"programa/per.html").read_text()))>=8
print("PASS: PER schedule and generated deck")

assert (site/"programa/per-documento.html").is_file()
per_doc=(site/"programa/per-documento.html").read_text()
assert all(f'id="semana-{i}"' in per_doc for i in range(1,9))
assert "body{margin:0;width:100%;max-width:none" in per_doc
print("PASS: PER vertical document and eight weekly sections")
