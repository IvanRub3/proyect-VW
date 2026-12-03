#!/usr/bin/env python3
"""Download openly licensed, model-specific Wikimedia photographs. Run from any directory."""
import argparse, html, json, re, time, unicodedata, urllib.request, urllib.parse, sys
from pathlib import Path
PROJECT=Path(__file__).resolve().parents[1]
ROOT=PROJECT/'public'
COMMONS='https://commons.wikimedia.org/w/api.php'; WIKI='https://en.wikipedia.org/w/api.php'
META={'prop':'imageinfo','iiprop':'url|extmetadata|mime','iiurlwidth':'800','iiextmetadatafilter':'Artist|LicenseShortName|LicenseUrl|Attribution'}

def request(url,params=None):
 if params: url+='?'+urllib.parse.urlencode({'action':'query','format':'json','formatversion':'2',**params})
 req=urllib.request.Request(url,headers={'User-Agent':'VAGHeritagePro/1.0 (educational vehicle photo archive; local installer)'}); 
 with urllib.request.urlopen(req,timeout=25) as r: return json.load(r).get('query',{}) if params else (r.read(),r.headers.get_content_type())

def plain(value):return ' '.join(html.unescape(re.sub('<[^>]+>','',value or '')).split())
def norm(value):return re.sub('[^a-z0-9]+',' ',''.join(c for c in unicodedata.normalize('NFD',value.lower()) if unicodedata.category(c)!='Mn')).strip()
def matches(m,title):
 t=' '+norm(title)+' ';b=norm(m['b'] if m['b']!='Volkswagen Comerciales' else 'Volkswagen');n=norm(m['n']).replace('type 1','').strip()
 return (b in t or b=='volkswagen' and ' vw ' in t) and all(' '+w+' ' in t for w in n.split()) and not re.search(r'\b(interior|engine|motor|dashboard|logo|badge|wheel|rear light|brochure|drawing|concept|render)\b',t)
def info(p):
 x=(p.get('imageinfo') or [{}])[0]; meta=x.get('extmetadata',{}); license=plain(meta.get('LicenseShortName',{}).get('value')); author=plain((meta.get('Attribution') or meta.get('Artist') or {}).get('value')); url=x.get('thumburl') or x.get('url'); source=x.get('descriptionurl'); mime=x.get('mime')
 if not re.match(r'^(CC BY(?:-SA)? [1-4](?:\.\d)?(?:\s|$)|CC0(?:\s|$)|Public domain|PDM(?:\s|$))',license,re.I) or not author or not url or not source or mime not in ('image/jpeg','image/png','image/webp'):return None
 if not all(urllib.parse.urlparse(u).scheme=='https' and (urllib.parse.urlparse(u).hostname or '').endswith('.wikimedia.org') for u in (url,source)):return None
 return {'url':url,'source':source,'author':author,'license':license,'licenseUrl':meta.get('LicenseUrl',{}).get('value',''),'file':p['title'].removeprefix('File:'),'mime':mime}
def by_file(name):
 q=request(COMMONS,{'titles':'File:'+name,**META});return next((i for p in q.get('pages',[]) if (i:=info(p))),None)
def resolve(m):
 p=m['photo'];
 if p.get('file') and (x:=by_file(p['file'])):return x
 if not p['variant']:
  q=request(WIKI,{'titles':p['article'],'redirects':1,'prop':'pageimages','piprop':'name','pilicense':'free'});page=(q.get('pages') or [{}])[0]
  if page.get('pageimage') and not any('tofragment' in r for r in q.get('redirects',[])) and (x:=by_file(page['pageimage'])):return x
 q=request(COMMONS,{'generator':'search','gsrsearch':f'intitle:"{p["query"]}" filetype:bitmap','gsrnamespace':6,'gsrlimit':12,**META})
 return next((i for page in sorted(q.get('pages',[]),key=lambda p:p.get('index',0)) if matches(m,page['title']) and (i:=info(page))),None)
def save(photos):
 (ROOT/'data/photos.json').write_text(json.dumps(photos,ensure_ascii=False,indent=2),encoding='utf-8');(ROOT/'data/photos.js').write_text('window.VAG_PHOTOS = '+json.dumps(photos,ensure_ascii=False)+';\n',encoding='utf-8')
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--brand',help='Limitar a una marca, p. ej. SEAT');parser.add_argument('--limit',type=int,default=10000);parser.add_argument('--catalog',type=Path,help='JSON de catálogo exportado desde una copia de seguridad');parser.add_argument('--refresh',action='store_true');args=parser.parse_args();d=json.loads((args.catalog or PROJECT/'private/seed/catalog.json').read_text(encoding='utf-8'));d=d.get('catalog',d);photos=json.loads((ROOT/'data/photos.json').read_text(encoding='utf-8'));fail=[];processed=0
 for idx,m in enumerate(d['models']):
  if args.brand and norm(args.brand)!=norm(m['b']):continue
  if not args.refresh and str(idx) in photos and (ROOT/photos[str(idx)]['url']).is_file():continue
  if processed>=args.limit:break
  processed+=1;label=f"{m['b']} {m['n']}"
  try:
   x=resolve(m)
   if not x:raise ValueError('Sin fotografía libre coincidente')
   content,mime=request(x['url']);ext={'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}.get(mime)
   if not ext or not content:raise ValueError('El servidor no devolvió una imagen válida')
   target=Path('assets/images/vehicles')/f'{idx:03d}.{ext}';(ROOT/target).parent.mkdir(parents=True,exist_ok=True);(ROOT/target).write_bytes(content);x['remoteUrl']=x['url'];x['url']=target.as_posix();photos[str(idx)]=x;save(photos);print('OK',label,flush=True)
  except Exception as e:fail.append({'id':idx,'model':label,'error':str(e)});print('PENDIENTE',label,e,flush=True)
  time.sleep(0.65)
 save(photos);(ROOT/'data/photo-review.json').write_text(json.dumps(fail,ensure_ascii=False,indent=2),encoding='utf-8');print(f'Guardadas: {len(photos)}/{len(d["models"])}. Revisar data/photo-review.json y el encuadre/modelo antes de publicar.')
if __name__=='__main__':main()
