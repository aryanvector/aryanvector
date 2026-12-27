"""Draw the research lab profile panels and refresh the public repository dashboard."""
import datetime as dt
import html
import json
import math
import os
from pathlib import Path
import sys
import urllib.request

A = '#d7ff3c'
P = ('#3de0ff', '#9e85ff', '#ff9e63', '#6ce6b4', '#e879f9', '#78a9ff')
FONT = 'font-family="Segoe UI,Arial,sans-serif"'
MONO = 'font-family="Consolas,monospace"'
ROOT = Path(__file__).resolve().parents[1]

def esc(value):
    return html.escape(str(value), quote=True)

def text(x, y, value, size=17, color='#e7e9f6', font=FONT, anchor='start', weight=500):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" {font} text-anchor="{anchor}" font-weight="{weight}">{esc(value)}</text>'

def panel(height, title, subtitle, body, width=1200):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{esc(title + ' '+subtitle)}">
<defs><radialGradient id="bg" cx=".2" cy=".1" r="1"><stop stop-color="#1a2050"/><stop offset=".65" stop-color="#0b1030"/><stop offset="1" stop-color="#080b18"/></radialGradient><pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="1" fill="#ffffff" fill-opacity=".07"/></pattern><filter id="glow"><feGaussianBlur stdDeviation="4"/></filter><clipPath id="clip"><rect width="{width}" height="{height}" rx="18"/></clipPath></defs>
<g clip-path="url(#clip)"><rect width="{width}" height="{height}" fill="url(#bg)"/><rect width="{width}" height="{height}" fill="url(#grid)"/>{text(34,42,title,17,A,MONO)}{text(width-34,42,subtitle,14,'#9da6cb',MONO,'end')}{body}
<rect x="0" y="{height-3}" width="160" height="3" fill="{A}" opacity=".65"><animate attributeName="x" from="-160" to="{width}" dur="6s" repeatCount="indefinite"/></rect></g><rect x=".75" y=".75" width="{width-1.5}" height="{height-1.5}" rx="18" fill="none" stroke="#ffffff" stroke-opacity=".13"/></svg>'''

def write(name, svg, directory='assets'):
    path = ROOT / directory / name
    path.write_text(svg, encoding='utf-8')

def neuron_panel():
    out = []
    columns = [[(725,y) for y in (126,190,254)],[(855,y) for y in (100,156,212,268)],[(985,y) for y in (126,190,254)],[(1112,190)]]
    for layer,(left,right) in enumerate(zip(columns,columns[1:])):
        for i,(x,y) in enumerate(left):
            for j,(xx,yy) in enumerate(right):
                path=f'M{x},{y} C{x+48},{y} {xx-48},{yy} {xx},{yy}'
                out.append(f'<path d="{path}" fill="none" stroke="{P[layer]}" stroke-opacity=".25" stroke-width="1.6"/>')
                if (i+j)%2==0:
                    out.append(f'<circle r="3" fill="{P[layer]}"><animateMotion path="{path}" dur="{1.5+(i+j)*.22}s" begin="{(i+j+layer)*.3}s" repeatCount="indefinite"/></circle>')
    for layer,nodes in enumerate(columns):
        for i,(x,y) in enumerate(nodes):
            c=P[layer]
            out.append(f'<circle cx="{x}" cy="{y}" r="16" fill="{c}" opacity=".18" filter="url(#glow)"><animate attributeName="r" values="12;22;12" dur="3s" begin="{i*.3}s" repeatCount="indefinite"/></circle><circle cx="{x}" cy="{y}" r="8" fill="#101638" stroke="{c}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="3" fill="{c}"/>')
    body = f'<rect x="34" y="70" width="625" height="230" rx="16" fill="#080b18" stroke="#ffffff" stroke-opacity=".13"/>{text(55,104,"aryan@lab:~",16,A,MONO)}'
    lines=[('> focus --list', '#e7e9f6'),('  AI/ML · retrieval · reasoning',P[0]),('> systems --build', '#e7e9f6'),('  grounded answers · scalable APIs',P[1]),('> status', '#e7e9f6'),('  exploring deep learning and MLOps',P[3])]
    for i,(line,color) in enumerate(lines):
        y=138+i*27
        body+=text(55,y,line,18,color,MONO)
        body+=f'<rect x="51" y="{y-19}" width="596" height="24" fill="#080b18"><animate attributeName="width" values="596;596;0;0;596" keyTimes="0;.06;.18;.94;1" begin="{i*.18}s" dur="9s" repeatCount="indefinite"/></rect>'
    body+=f'<rect x="55" y="281" width="9" height="14" fill="{A}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>'
    body+=''.join(out)+text(918,306,'input → representation → output',14,'#9da6cb',MONO,'middle')
    return panel(330,'~/research-lab','AI / ML · terminal and neural network',body)

def architecture(title, subtitle, nodes, color, footer):
    body=''
    width=1200
    n=len(nodes)
    left=42
    gap=30
    w=(width-2*left-(n-1)*gap)/n
    for i,(a,b) in enumerate(nodes):
        x=left+i*(w+gap)
        body+=f'<rect x="{x}" y="76" width="{w}" height="91" rx="13" fill="#111a3c" stroke="{color}" stroke-opacity=".35"/>'
        body+=text(x+w/2,108,a,18,'#ffffff',FONT,'middle',650)+text(x+w/2,135,b,13,'#a5b2d2',FONT,'middle')
        if i<n-1:
            start=x+w; end=start+gap
            body+=f'<path d="M{start} 122 H{end}" stroke="{color}" stroke-opacity=".65" stroke-width="2"/><circle r="3.7" fill="{color}"><animateMotion path="M{start} 122 H{end}" begin="{i*.35}s" dur="1.3s" repeatCount="indefinite"/></circle>'
    body+=text(42,210,footer,15,'#a8afd0',MONO)
    return panel(235,title,subtitle,body)

def milestone_panel():
    items=[('Education','Integrated M.Tech CSE (AI) · VIT University'),('JanSansad','Cross-House parliamentary research and cited AI answers'),('Corporate Decoder','Agentic retrieval with evidence grading and web fallback'),('CutLink + Fractal Cosmos','Analytics infrastructure and WebGL exploration')]
    body=''
    for i,(title,detail) in enumerate(items):
        x=42+(i%2)*565;y=72+(i//2)*83
        body+=f'<rect x="{x}" y="{y}" width="550" height="72" rx="12" fill="#12193b" stroke="#ffffff" stroke-opacity=".12"/><circle cx="{x+26}" cy="{y+36}" r="8" fill="{P[i]}"/>{text(x+49,y+28,title,19,"#ffffff",FONT,weight=700)}{text(x+49,y+51,detail,14,"#aeb8d7")}'
    return panel(260,'~/milestones','selected engineering work',body)

def request(path, token):
    headers={'User-Agent':'aryanvector-profile','Accept':'application/vnd.github+json'}
    if token: headers['Authorization']=f'Bearer {token}'
    req=urllib.request.Request('https://api.github.com'+path, headers=headers)
    return json.load(urllib.request.urlopen(req, timeout=30))

def repos_for(login, token):
    repos=[]
    for page in range(1,11):
        result=request(f'/users/{login}/repos?per_page=100&page={page}&sort=pushed',token)
        repos.extend(r for r in result if not r['fork'] and r['name'].lower()!=login.lower())
        if len(result)<100: break
    return sorted(repos,key=lambda r:r['pushed_at'] or '',reverse=True)

def short_name(name):
    return {'Travel-Tourism-Customer-Support-Multi-Agent-System':'Travel Support Agent','corporate-decoder-agentic-rag':'Corporate Decoder','-CodeBook---The-Social-Media-for-Coders':'CodeBook','personal_website-':'Portfolio','fractal-cosmos':'Fractal Cosmos'}.get(name,name)

def orbit_panel(repos):
    visible=repos[:6]
    body=''
    cx,cy=400,270
    for i in range(74):
        x=(i*179+51)%770;y=70+(i*101+7)%400
        body+=f'<circle cx="{x}" cy="{y}" r="{1+i%3*.3}" fill="#ffffff" opacity=".22"><animate attributeName="opacity" values=".1;.55;.12" begin="{i%5*.2}s" dur="{3+i%4}s" repeatCount="indefinite"/></circle>'
    body+=f'<circle cx="{cx}" cy="{cy}" r="55" fill="{A}" opacity=".11" filter="url(#glow)"/><circle cx="{cx}" cy="{cy}" r="31" fill="{A}" stroke="#f8ffe5" stroke-width="2"/>{text(cx,cy+6,"AV",20,"#101320",MONO,"middle",800)}'
    top_size=max([r.get('size',0) for r in visible]+[1])
    for i,r in enumerate(visible):
        rx=66+i*49;ry=28+i*24
        c=P[i]
        radius=8+min(16,18*math.sqrt(r.get('size',0)/top_size))
        body+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-opacity=".29"/>'
        orbit=f'M{cx+rx} {cy} A{rx} {ry} 0 1 1 {cx-rx} {cy} A{rx} {ry} 0 1 1 {cx+rx} {cy}'
        body+=f'<g><circle r="{radius+3}" fill="{c}" opacity=".13" filter="url(#glow)"/><circle r="{radius}" fill="{c}" stroke="#ffffff" stroke-opacity=".4"/><ellipse cx="{-radius*.25}" cy="{-radius*.3}" rx="{radius*.38}" ry="{radius*.22}" fill="#ffffff" opacity=".25"/><animateMotion path="{orbit}" dur="{8+i*4}s" begin="-{i*2}s" repeatCount="indefinite"/></g>'
        x,y=795,100+i*57
        body+=f'<circle cx="{x}" cy="{y-5}" r="7" fill="{c}"/>{text(x+22,y,short_name(r["name"]),19,"#e7e9f6",FONT,weight=700)}{text(x+22,y+21,r.get("language") or "Repository",13,"#a4aecf",MONO)}'
    body+=text(42,480,'Orbit = latest push order  ·  planet size = repository size',15,'#98a7d0',MONO)
    return panel(505,'~/repository-orbits',f'{len(repos)} public project repositories',body)

def dashboard_panel(repos):
    body=''
    for i,(name,val) in enumerate([('PUBLIC PROJECT REPOS',len(repos)),('PRIMARY LANGUAGES',len({r.get('language') for r in repos if r.get('language')})),('STARS',sum(r['stargazers_count'] for r in repos)),('FORKS',sum(r['forks_count'] for r in repos))]):
        x=34+i*291
        body+=f'<rect x="{x}" y="70" width="275" height="92" rx="12" fill="#141c40" stroke="{P[i]}" stroke-opacity=".27"/>{text(x+15,98,name,12,"#a5b2d2",MONO)}{text(x+15,140,val,34,P[i],FONT,weight=800)}'
    body+=text(35,196,'RECENT REPOSITORY PUSHES',15,A,MONO)
    for i,r in enumerate(repos[:4]):
        y=228+i*39
        body+=f'<circle cx="44" cy="{y-5}" r="4.5" fill="{P[i]}"><animate attributeName="opacity" values=".4;1;.4" dur="2s" begin="{i*.3}s" repeatCount="indefinite"/></circle>'
        body+=text(60,y,short_name(r['name']),18,'#eef0ff',FONT,weight=650)+text(660,y,r.get('language') or 'Repository',15,'#a6b0ce',MONO)+text(1165,y,(r.get('pushed_at') or '')[:10] or 'Unknown',15,'#a6b0ce',MONO,'end')
    body+=text(35,405,'Auto-refreshed daily · data from GitHub REST API · profile repository excluded',13,'#7786b1',MONO)
    return panel(430,'~/activity-monitor','public development activity',body)

def main():
    login=sys.argv[1] if len(sys.argv)>1 else 'aryanvector'
    repos=repos_for(login,os.environ.get('GITHUB_TOKEN'))
    write('repository-orbits.svg',orbit_panel(repos),'profile')
    write('activity-monitor.svg',dashboard_panel(repos),'profile')
    if '--static' in sys.argv:
        write('research-lab.svg',neuron_panel())
        write('milestones.svg',milestone_panel())
        write('cutlink-architecture.svg',architecture('~/cutlink','request and analytics path',[('Visitor','Short URL'),('Express','Redirect API'),('Redis','Cache lookup'),('MongoDB','Cache-miss lookup'),('BullMQ','Click worker')],P[0],'Redirect resolves first · analytics persists asynchronously'))
        write('fractal-architecture.svg',architecture('~/fractal-cosmos','interactive rendering pipeline',[('Input','Mouse / webcam'),('Controls','Pointer / MediaPipe'),('Scene','Three.js'),('Particles','Procedural world'),('Camera','Zoom transition')],P[1],'Each zoom generates another particle universe'))
    print(f'Updated lab panels for {login}: {len(repos)} public project repos')

if __name__=='__main__':
    main()


