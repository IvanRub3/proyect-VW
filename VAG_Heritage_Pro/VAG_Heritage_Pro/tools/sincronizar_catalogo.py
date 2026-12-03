from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]; data=json.loads((root/'data/catalog.json').read_text(encoding='utf-8'))
(root/'data/catalog.js').write_text('/* Generado desde catalog.json. */\nconst D = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
print('Catálogo actualizado.')
