from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]/'private'; data=json.loads((root/'seed/catalog.json').read_text(encoding='utf-8'))
(root/'seed/catalog.js').write_text('/* Generado desde catalog.json. */\nconst D = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
print('Catálogo actualizado.')
