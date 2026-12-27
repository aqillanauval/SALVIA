"""Membuat berkas logo SALVIA (PNG tembus pandang per huruf) memakai Edge tanpa jendela. python buat.py <folder keluaran>"""
import base64, json, pathlib, re, subprocess, sys, tempfile
sini = pathlib.Path(__file__).parent; keluar = pathlib.Path(sys.argv[1]); keluar.mkdir(parents=True, exist_ok=True)
b = lambda p: base64.b64encode(p.read_bytes()).decode()
inter = next(p for p in (sini / 'Inter-800.ttf', *sini.parent.parent.glob('Assets/_RWB/**/Inter*Bold*.ttf')) if p.exists())
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
    h = pathlib.Path(t) / 'logo.html'; h.write_text(f"<meta charset=utf8><body><script>const FONT='{b(sini / 'EricaOne-Regular.ttf')}',INTER='{b(inter)}';</script><script>{(sini / 'logo.js').read_text('utf8')}</script>", 'utf8')
    d = subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--disable-gpu', f'--user-data-dir={t}/profil', '--virtual-time-budget=20000', '--dump-dom', h.as_uri()], capture_output=True, timeout=90).stdout.decode('utf8', 'ignore')
o = json.loads(re.search(r'<pre id="hasil">(.*?)</pre>', d, re.S).group(1))
for k, v in o.items(): (keluar / f'{k}.png').write_bytes(base64.b64decode(v['png'])); print(k, v['x'], v['y'], v['w'], v['h'])
