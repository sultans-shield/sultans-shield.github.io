#!/usr/bin/env python3
"""Builds the live site (rabbreconnect.co.uk) from a clone of the dev repository.
Usage, from the repository root: python3 live/build.py . live/site   (add --mockup and another folder for a preview page)
Never edit live/site by hand. To launch an app: move it from SOON to LAUNCHED. To release a change to a launched app: just rebuild.
Commit and push live/site; Cloudflare publishes it using wrangler.jsonc in the repository root."""
import re,sys,shutil,pathlib,html
LAUNCHED=['wudhureconnect','salahreconnect','salahtracker','waqtreconnect','amanahreconnect']
HOLD=[]   # apps agreed for launch but waiting for a fix
SOON=['khatm30days','duareconnect','khatm24','hifz365','quranwords','asmaulhusna','sahabahreconnect','seerahreconnect','flight-salah']
DEV='sultans-shield.github.io'; LIVE='rabbreconnect.co.uk'
src,out=map(pathlib.Path,sys.argv[1:3]); mock='--mockup' in sys.argv
if mock: HOLD=[]
now=[a for a in LAUNCHED if a not in HOLD]; soon=[a for a in LAUNCHED if a in HOLD]+SOON
def rep(s,a,b,n=1):
    assert s.count(a)>=1,('missing',a[:80]); return s.replace(a,b) if n==0 else s.replace(a,b,n)
def live(s):
    s=s.replace(DEV,LIVE)
    s=s.replace(' (draft)</title>','</title>')
    return s.replace(r"/(^|\.)github\.io$|^localhost$/",r"/^rabbreconnect\.co\.uk$|^localhost$/")
h=(src/'index.html').read_text()
# The dev home page carries a "Test site" label, which must never reach the live site.
h,n=re.subn(r'<b id="testsite".*?</b>','',h); assert n==1 and 'test site' not in h.lower(),'Test site label'
tiles={m[1]:m[0] for m in re.finditer(r'<a class="a" href="/([^/"]+)/">.*?</a>',h,re.S)}
assert set(now+soon)<=set(tiles),set(now+soon)-set(tiles)
def soonli(a):
    t=tiles[a]; ic=re.search(r'<span class="ic".*?</svg></span>',t,re.S)[0]; nm=re.search(r'<b>(.*?)</b>',t)[1]
    return f'<li>{ic}<span>{nm}</span></li>'
# Launched apps keep the boxes they have on the dev page (Salah Reconnect and so on). A box with nothing launched is left out.
boxes='';shown=[]
for s in re.findall(r'<section class="g".*?</section>',h,re.S):
    li=[x for x in re.findall(r'<li>.*?</li>',s,re.S) if re.search(r'href="/([^/"]+)/"',x)[1] in now]
    if li: boxes+=re.sub(r'(<ul[^>]*>).*</ul>',lambda m:m[1]+''.join(li)+'</ul>',s,flags=re.S)+'\n'; shown+=[re.search(r'href="/([^/"]+)/"',x)[1] for x in li]
assert sorted(shown)==sorted(now),(shown,now)
groups=(boxes+'<section class="g soon" id="soon" aria-labelledby="soonh"><h2 id="soonh">Coming soon</h2><p>More apps are on their way, in sha Allah.</p><ul>'
 +''.join(map(soonli,soon))+'</ul></section>\n')
a=h.index('<div class="groups">')+len('<div class="groups">'); b=h.index('</div>\n<div class="ex">')
h=h[:a]+'\n'+groups+h[b:]
css='''.groups,.groups .g{min-width:0}@media(min-width:700px){.g.soon{grid-column:1/-1}}.g.soon{background:light-dark(#fff,#13201e);color:var(--ink);border:1px solid var(--line);scroll-margin-top:16px}.g.soon>p{color:var(--soft)}
.g.soon ul,.g.soon ul:not(.one){grid-template-columns:repeat(3,minmax(0,1fr));gap:18px 8px}.g.soon li,.g.soon ul:not(.one) li:last-child:nth-child(odd){grid-column:auto;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;font-size:14px;line-height:1.25;overflow-wrap:anywhere}
.ex{grid-template-columns:minmax(0,1fr)}@media(min-width:800px){.ex{grid-template-columns:repeat(3,minmax(0,1fr))}}
</style>'''
h=rep(h,'</style>',css)
TAG='Free apps for your salah, your time and your wealth, to help you be ready to meet Allah.'
h=h.replace('Free apps for salah, Quran, zikr and daily life.',TAG).replace('Rabb Reconnect: free apps for salah, Quran, zikr and daily life.',TAG.replace('Free','Rabb Reconnect: free'))
h=re.sub(r'(<meta name="description" content=")[^"]*',r'\1Rabb Reconnect: free apps for your salah, your time and your wealth, with more on the way.',h)
h=re.sub(r'(<meta name="claude:search" content=")[^"]*',r'\1Launch home page for Rabb Reconnect, free apps for Muslims. Apps that are ready open in one tap from coloured boxes, Salah Reconnect and Time and Wealth Reconnect; another panel shows the icons of apps coming soon. A hub or landing page.',h)
h=rep(h,'All 14 apps are saved here',f'All {len(now)} apps are saved here'); h=rep(h,'Audio, videos and the league still need a connection.','Videos still need a connection.')
h=rep(h,', unless you join the Khatm30days league','')
if mock:
    h=re.sub(r"<script>if\('serviceWorker'.*?</script>",'',h,flags=re.S)
    h=re.sub(r'<link rel="(icon|apple-touch-icon|manifest)"[^>]*>','',h); h=re.sub(r'href="/([^"]*)"',rf'href="https://{DEV}/\1"',h).replace('location.protocol.startsWith(\'http\')','false')
    out.mkdir(parents=True,exist_ok=True); (out/'index.html').write_text(h); sys.exit()
if out.exists(): shutil.rmtree(out)
out.mkdir(parents=True)
(out/'index.html').write_text(live(h))
for f in ['apple-touch-icon.png','favicon.ico','manifest.webmanifest']: shutil.copy(src/f,out/f)
shutil.copytree(src/'icons',out/'icons')
for a in now+['about']: shutil.copytree(src/a,out/a)
s=(src/'screentime/index.html').read_text()
s=rep(s,"Sultan's Shield","Rabb Reconnect",0)
s=rep(s," Wealth Reconnect, Dua Reconnect and Seerah Reconnect don't keep a count at all."," Wealth Reconnect doesn't keep a count at all."); s,n=re.subn(r'<p class="s">Until 28 December 2026.*?</p>','',s); assert n==1
u=rep((src/'support/index.html').read_text(),"Sultan's Shield","Rabb Reconnect",0); (out/'support').mkdir(); (out/'support/index.html').write_text(u)
(out/'screentime').mkdir(); (out/'screentime/index.html').write_text(s)
w=(src/'sw.js').read_text()
w,n=re.subn(r'APPS=\[[^\]]*\]','APPS='+repr(now),w); assert n==1
w=rep(w,"C='sultans-shield-v1'","C='rabb-reconnect-v1'"); w=rep(w,"startsWith('sultans-shield-')","startsWith('rabb-reconnect-')")
w=rep(w,"every Sultan's Shield app","every live Rabb Reconnect app"); (out/'sw.js').write_text(w)
(out/'404.html').write_text(f'''<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found · Rabb Reconnect</title><style>:root{{color-scheme:light dark}}body{{margin:0;min-height:100vh;display:grid;place-content:center;padding:24px;font:18px/1.5 system-ui,sans-serif;background:light-dark(#f7f8f6,#0c1413);color:light-dark(#14211f,#eaf1ee)}}a{{color:light-dark(#b8264f,#ff8fa9)}}</style></head><body><h1>Page not found</h1><p><a href="/">Go to all the apps</a></p></body></html>''')
# Links inside the apps to something not launched yet land on the Coming soon panel.
(out/'_redirects').write_text(''.join(f'/{a} /#soon 302\n/{a}/* /#soon 302\n' for a in soon))
for p in out.rglob('*'):
    if p.suffix in('.html','.js','.webmanifest') and 'pdfjs' not in p.parts: p.write_text(live(p.read_text()))
# no-transform stops Cloudflare adding its visitor analytics script to the pages. Ariff's rule: no usage counts, ever.
(out/'_headers').write_text('/*\n  Cache-Control: public, max-age=0, must-revalidate, no-transform\n')
# Progress is kept per address, so www and http always move to the plain https address.
W="<script>if(/rabbreconnect/.test(location.hostname)&&(location.hostname.startsWith('www.')||location.protocol==='http:'))location.replace('https://"+LIVE+"'+location.pathname+location.hash)</script>"
for p in out.rglob('*.html'):
    if 'pdfjs' not in p.parts: p.write_text(rep(p.read_text(),'<meta charset="utf-8">','<meta charset="utf-8">'+W))
bad=[str(p) for p in out.rglob('*') if p.is_file() and p.suffix in('.html','.js','.webmanifest') and DEV in p.read_text(errors='ignore')]
assert not bad,bad
print('live now:',now,'| coming soon:',soon)
