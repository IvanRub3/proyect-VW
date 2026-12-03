from pathlib import Path
import json
root = Path(__file__).resolve().parents[1]/'private'
p = root / 'seed/specifications.json'
rows = json.loads(p.read_text(encoding='utf-8'))
models = json.loads((root / 'seed/catalog.json').read_text(encoding='utf-8'))['models']
keys = {(m['b'], m['n']) for m in models}
for row in rows:
    if (row['brand'], row['model']) not in keys:
        raise ValueError(f"Familia desconocida: {row['brand']} {row['model']}")
    if not row.get('source', '').startswith('https://'):
        raise ValueError('Cada ficha requiere una fuente HTTPS')
    if row.get('price') is not None and not row.get('priceDate'):
        raise ValueError('Cada precio requiere fecha de tarifa')
(root / 'seed/specifications.js').write_text('const SPECIFICATIONS='+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+';\n', encoding='utf-8')
print(f'{len(rows)} versiones sincronizadas')
