"""Integration test against a disposable store; requires PHP CLI and Python 3."""
import http.cookiejar,json,os,re,socket,subprocess,tempfile,time,urllib.request,urllib.error,urllib.parse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
with socket.socket() as sock:
    sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
base=f'http://127.0.0.1:{port}'
with tempfile.TemporaryDirectory() as tmp:
    server=subprocess.Popen(['php','-S',f'127.0.0.1:{port}','-t','public','router.php'],cwd=ROOT,env={**os.environ,'VAG_STORE':tmp},stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    try:
        time.sleep(.4)
        client=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
        def req(path,body=None,token=None):
            headers={};raw=None
            if body is not None:
                if isinstance(body,dict):raw=json.dumps(body).encode();headers['Content-Type']='application/json'
                else:raw=body;headers['Content-Type']='application/x-www-form-urlencoded'
            if token:headers['X-CSRF-Token']=token
            try:r=client.open(urllib.request.Request(base+path,raw,headers),timeout=5)
            except urllib.error.HTTPError as e:r=e
            return r.status,r.read().decode(),r.headers
        assert req('/admin/api.php')[0]==401
        assert req('/private/seed/password.hash')[0]==404
        assert req('/private/storage/state.json')[0]==404
        assert req('/')[0]==200
        status,html,h=req('/admin/');csrf=re.search(r'name="csrf" value="([a-f0-9]+)"',html)[1]
        wrong=urllib.parse.urlencode(dict(action='login',csrf=csrf,username='admin',password='wrong')).encode()
        assert 'Credenciales incorrectas' in req('/admin/',wrong)[1]
        assert req('/admin/api.php')[0]==401
        form=urllib.parse.urlencode(dict(action='login',csrf=csrf,username='admin',password='Usuario14')).encode()
        status,html,h=req('/admin/',form);assert status==200 and 'CONTROL CENTER' in html and 'id="content"' in html
        token=re.search(r'name="csrf-token" content="([a-f0-9]+)"',html)[1]
        status,raw,h=req('/admin/api.php');s=json.loads(raw);assert status==200 and len(s['catalog']['models'])==167 and 'hash' not in s['auth']
        assert req('/admin/api.php',{'action':'backup'})[0]==403
        def post(data):
            st,out,_=req('/admin/api.php',data,token);return st,json.loads(out)
        st,b=post({'action':'backup'});assert st==200;bid=b['id'];assert req('/admin/api.php?download='+bid)[0]==200
        row=s['catalog']['models'][0];row['d']='Descripción de prueba de administración';assert post(dict(action='save',section='models',index=0,revision=0,row=row))[0]==200
        assert 'Descripción de prueba de administración' in req('/data/catalog.php')[1]
        assert post(dict(action='save',section='models',index=0,revision=0,row=row))[0]==409
        assert post(dict(action='settings',title='Prueba',announcement='<script>alert(1)</script>',maintenance=False,revision=1))[0]==200
        assert '&lt;script&gt;alert(1)&lt;/script&gt;' in req('/')[1]
        assert post(dict(action='settings',title='Prueba',announcement='',maintenance=True,revision=2))[0]==200
        assert req('/')[0]==503 and req('/admin/api.php')[0]==200
        assert post(dict(action='restore',id=bid,revision=3))[0]==200
        assert req('/')[0]==200 and 'Descripción de prueba de administración' not in req('/data/catalog.php')[1]
        assert req('/event.php',b'event=quiz')[0]==200
        assert any(x.get('quiz')==1 for x in json.loads(req('/admin/api.php')[1])['metrics'].values())
        assert post(dict(action='password',old='Usuario14',new='OtraClave-123456'))[0]==200
        assert req('/admin/api.php')[0]==401
        status,html,h=req('/admin/');csrf=re.search(r'name="csrf" value="([a-f0-9]+)"',html)[1]
        form=urllib.parse.urlencode(dict(action='login',csrf=csrf,username='admin',password='OtraClave-123456')).encode()
        assert 'id="content"' in req('/admin/',form)[1]
        print('OK: acceso privado, login, CSRF, edición pública, concurrencia, copia y restauración, mantenimiento, métricas y cambio de contraseña.')
    finally:server.terminate();server.wait(timeout=5)
