"""Portrait-sized animated artwork for GitHub profile screens under 768px."""
import base64
import json
import math
from pathlib import Path
import re
import sys
import textwrap

from lab import A, P, FONT, MONO, text, panel, write, short_name

ROOT = Path(__file__).resolve().parents[1]
W = 440

def card(x,y,w,h,color='#ffffff'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="13" fill="#11183a" stroke="{color}" stroke-opacity=".23"/>'

def lines(x,y,values,size=17,color='#e7e9f6',spacing=25,weight=500):
    return ''.join(text(x,y+i*spacing,v,size,color,FONT,weight=weight) for i,v in enumerate(values))

def mobile_panel(h,title,body,subtitle=''):
    return panel(h,title,subtitle,body,W)

def header_panel(title,subtitle=''):
    return mobile_panel(62,title,'',subtitle)

def hero():
    body=text(26,111,'Aryan Sen',47,'#ffffff',FONT,weight=800)
    body+=lines(28,151,['AI / ML Developer','M.Tech CSE (AI) · VIT University','Building with LLMs'],19,'#d0d7f4',27)
    body+=f'<rect x="26" y="222" width="165" height="34" rx="17" fill="{A}"/>{text(108,244,"@aryanvector",16,"#111525",MONO,"middle",700)}'
    for i,(r,c) in enumerate(zip((20,34,49),P)):
        body+=f'<g transform="translate(350 208)"><circle r="{r}" fill="none" stroke="{c}" stroke-opacity=".5"/><g><circle cx="{r}" r="4.5" fill="{c}"/><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{5+3*i}s" repeatCount="indefinite"/></g></g>'
    return mobile_panel(280,'~ $ whoami',body,'AI engineering')

def about():
    body=lines(26,88,['Building practical AI systems.'],23,'#ffffff',27,700)
    body+=lines(26,133,textwrap.wrap('AI and ML developer at VIT University, building practical applications with machine learning, computer vision, generative AI and retrieval-augmented generation.',40),18,'#dce1f3',27)
    body+=card(20,283,400,92,A)+text(36,309,'RIGHT NOW',13,A,MONO)+lines(36,337,['Exploring LLM applications','and scalable AI systems.'],17,'#ffffff',23)
    return mobile_panel(394,'~/about',body)

def neural():
    body=card(20,68,400,215,P[0])+text(36,96,'aryan@lab:~',16,A,MONO)
    for i,(label,color) in enumerate([('> focus --list','#e7e9f6'),('  AI/ML · retrieval · reasoning',P[0]),('> systems --build','#e7e9f6'),('  grounded answers · scalable APIs',P[1]),('> status','#e7e9f6'),('  exploring deep learning and MLOps',P[3])]):
        y=127+i*25
        body+=text(36,y,label,16,color,MONO)
    body+=f'<rect x="36" y="264" width="8" height="12" fill="{A}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>'
    cols=[[(59,y) for y in (338,390,442)],[(165,y) for y in (319,365,411,457)],[(268,y) for y in (338,390,442)],[(378,390)]]
    for k,(left,right) in enumerate(zip(cols,cols[1:])):
        for i,(x,y) in enumerate(left):
            for j,(xx,yy) in enumerate(right):
                path=f'M{x} {y} C{x+42} {y}, {xx-42} {yy}, {xx} {yy}'
                body+=f'<path d="{path}" fill="none" stroke="{P[k]}" stroke-opacity=".26"/>'
                if (i+j)%2==0:
                    body+=f'<circle r="3" fill="{P[k]}"><animateMotion path="{path}" dur="{2+0.3*i}s" begin="{(j+k)*.3}s" repeatCount="indefinite"/></circle>'
    for k,nodes in enumerate(cols):
        for x,y in nodes:
            body+=f'<circle cx="{x}" cy="{y}" r="9" fill="#11183a" stroke="{P[k]}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="3.5" fill="{P[k]}"/>'
    body+=text(220,492,'input → representation → output',13,'#a6b4d7',MONO,'middle')
    return mobile_panel(518,'~/research-lab',body,'neural network')

def pipeline(title,nodes,color,footer):
    body=''
    for i,(name,desc) in enumerate(nodes):
        y=65+i*72
        body+=card(24,y,392,54,color)+text(40,y+23,name,19,'#ffffff',FONT,weight=700)+text(40,y+43,desc,14,'#b9c6e2')
        if i<len(nodes)-1:
            body+=f'<path d="M220 {y+54} V{y+72}" stroke="{color}" stroke-width="2"/><circle r="3.5" fill="{color}"><animateMotion path="M220 {y+54} V{y+72}" dur="1.3s" begin="{i*.25}s" repeatCount="indefinite"/></circle>'
    end=65+len(nodes)*72
    body+=lines(24,end+10,textwrap.wrap(footer,46),14,'#aab8d5',20)
    return mobile_panel(end+20+20*len(textwrap.wrap(footer,46)),title,body)

def milestones():
    entries=[('Education','Integrated M.Tech CSE (AI) · VIT University'),('JanSansad','Parliamentary research and evidence-linked AI'),('Corporate Decoder','Agentic retrieval and web fallback'),('CutLink + Fractal Cosmos','Analytics infrastructure and WebGL exploration')]
    body=''
    for i,(name,desc) in enumerate(entries):
        y=65+i*78
        body+=card(20,y,400,68,P[i])+f'<circle cx="40" cy="{y+25}" r="6" fill="{P[i]}"/>'+text(55,y+28,name,19,'#ffffff',FONT,weight=700)+text(35,y+51,desc,14,'#b7c5e6')
    return mobile_panel(396,'~/milestones',body)

def tools_mobile():
    import xml.etree.ElementTree as ET
    source=(ROOT/'assets/tools.svg').read_text(encoding='utf-8')
    encoded=re.search(r'data:image/svg\+xml;base64,([^"]+)',source)[1]
    icons=ET.fromstring(base64.b64decode(encoded))
    names=['Python','PyTorch','TensorFlow','OpenCV','scikit-learn','FastAPI','Flask','MySQL','AWS','Kubernetes','Git','VS Code']
    body=''
    for i,(icon,name) in enumerate(zip(icons,names)):
        svg=next(iter(icon))
        encoded=base64.b64encode(ET.tostring(svg,encoding='utf-8')).decode()
        x=37+(i%4)*103;y=70+(i//4)*96
        body+=f'<image x="{x}" y="{y}" width="65" height="65" href="data:image/svg+xml;base64,{encoded}"/>'
        body+=text(x+32.5,y+83,name,12,'#b8c6e2',FONT,'middle')
    return mobile_panel(370,'~/tools',body)

def mobile_project(pr):
    name=short_name(pr['repo'])
    body=text(22,89,name,29,'#ffffff',FONT,weight=800)
    body+=lines(22,126,textwrap.wrap(pr['description'],37),19,'#c5d1e9',25)
    y=202
    body+=f'<circle cx="29" cy="{y-5}" r="5" fill="{pr["language_color"]}"/>'+text(43,y,pr['language'],15,'#b9c5e0')+text(416,y,'open repo →',15,A,MONO,'end')
    return mobile_panel(226,'~/project',body)

def mobile_link(link):
    width=180
    body=text(15,30,link['label'],14,'#a8b8d6',FONT)+text(15,57,link['handle'],16,'#ffffff',FONT,weight=700)
    return panel(78,'','',body,width)


def static():
    write('hero-mobile.svg',hero())
    write('about-mobile.svg',about())
    write('research-lab-mobile.svg',neural())
    write('header-work-mobile.svg',header_panel('~/featured-work','selected projects'))
    write('jan-workflow-mobile.svg',pipeline('~/jansansad',[('Ask','Parliamentary question and scope'),('Retrieve','Qdrant and source records'),('Filter','House, relevance and evidence'),('Answer','Evidence-linked AI explanation')],P[1],'Source records remain available to inspect.'))
    write('corporate-workflow-mobile.svg',pipeline('~/corporate-decoder',[('Ask','Route an IT support question'),('Retrieve','Search the private knowledge base'),('Grade','Evaluate internal evidence'),('Fallback','Weak evidence → web search / retry'),('Answer','Grounded reply with cited sources')],P[3],'Strong private evidence goes directly to the answer.'))
    write('cutlink-architecture-mobile.svg',pipeline('~/cutlink',[('Visitor','Resolve a short URL'),('Express','Redirect API'),('Redis','Check the cache'),('MongoDB','Resolve on cache miss'),('BullMQ','Asynchronous click analytics')],P[0],'Redirect resolves first; analytics runs in the background.'))
    write('fractal-architecture-mobile.svg',pipeline('~/fractal-cosmos',[('Input','Mouse or webcam'),('Controls','Pointer and optional MediaPipe gestures'),('Scene','Three.js rendering'),('Particles','Procedural universe'),('Camera','Animated zoom transition')],P[1],'Each zoom generates another particle universe.'))
    write('milestones-mobile.svg',milestones())
    write('tools-mobile.svg',tools_mobile())
    profile=json.loads((ROOT/'profile.json').read_text(encoding='utf-8-sig'))
    for i,pr in enumerate(profile['projects'],1): write(f'project-{i}-mobile.svg',mobile_project(pr))
    for i,link in enumerate(profile['links'],1): write(f'link-{i}-mobile.svg',mobile_link(link))

def orbit_mobile(repos):
    visible=repos[:6]
    cx,cy=220,212
    body=''
    for i in range(45):
        body+=f'<circle cx="{(i*137+17)%410+15}" cy="{72+(i*71)%265}" r="1.4" fill="#ffffff" opacity=".25"><animate attributeName="opacity" values=".1;.55;.1" dur="{2+i%4}s" repeatCount="indefinite"/></circle>'
    body+=f'<circle cx="{cx}" cy="{cy}" r="20" fill="{A}"/>{text(cx,cy+5,"AV",14,"#101525",MONO,"middle",800)}'
    maximum=max([r.get('size',0) for r in visible]+[1])
    for i,r in enumerate(visible):
        rx=39+i*29;ry=17+i*20
        color=P[i]; rad=5+10*math.sqrt(r.get('size',0)/maximum)
        body+=f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{color}" stroke-opacity=".38"/>'
        path=f'M{cx+rx} {cy} A{rx} {ry} 0 1 1 {cx-rx} {cy} A{rx} {ry} 0 1 1 {cx+rx} {cy}'
        body+=f'<circle r="{rad}" fill="{color}" stroke="#ffffff" stroke-opacity=".45"><animateMotion path="{path}" begin="-{i*2}s" dur="{8+i*4}s" repeatCount="indefinite"/></circle>'
        y=366+i*42
        body+=f'<circle cx="32" cy="{y-6}" r="6" fill="{color}"/>'+text(49,y,short_name(r['name']),18,'#ffffff',FONT,weight=700)+text(410,y,r.get('language') or 'Repo',13,'#aeb9d4',MONO,'end')
    body+=lines(25,366+42*len(visible),['Orbits: recent push order','Planet size: repository size'],14,'#a4b4d4',21)
    return mobile_panel(407+42*len(visible),'~/repository-orbits',body,f'{len(repos)} repos')

def dashboard_mobile(repos):
    numbers=[('PROJECTS',len(repos)),('PRIMARY LANGUAGES',len({r.get('language') for r in repos if r.get('language')})),('STARS',sum(r['stargazers_count'] for r in repos)),('FORKS',sum(r['forks_count'] for r in repos))]
    body=''
    for i,(name,value) in enumerate(numbers):
        x=20+(i%2)*205;y=70+(i//2)*85
        body+=card(x,y,195,75,P[i])+text(x+13,y+24,name,12,'#b7c8e1',MONO)+text(x+13,y+58,value,29,P[i],FONT,weight=800)
    body+=text(20,263,'RECENT PUSHES',15,A,MONO)
    for i,r in enumerate(repos[:4]):
        y=300+i*58
        body+=card(20,y-22,400,50,P[i])+text(32,y,short_name(r['name']),17,'#ffffff',FONT,weight=700)+text(32,y+19,r.get('language') or 'Repository',12,'#aabbd7',MONO)+text(406,y+19,(r.get('pushed_at') or '')[:10],12,'#aabbd7',MONO,'end')
    body+=text(22,535,'Daily refresh · public project repositories',12,'#9aabca',MONO)
    return mobile_panel(555,'~/activity-monitor',body)

def city_mobile(data):
    from city import countup, level
    body=countup(25,102,data['total'],.3,44,'#ffffff')+text(25,130,f'{data["active"]} active days · last 12 months',17,'#b7c6e2')
    cells=[(c,d['weekday'],d['contributionCount']) for c,w in enumerate(data['weeks']) for d in w['contributionDays']]
    max_cnt=max((v for _,_,v in cells),default=1) or 1
    n=len(data['weeks'])
    def pt(c,r,h=0): return (65+c*6.5-r*6.5,205+c*2.5+r*2.5-h)
    def points(ps): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in ps)
    for c,r,v in sorted(cells,key=lambda e:(e[0]+e[1],e[0])):
        h=1 if not v else 6+62*(v/max_cnt)**.65
        hue=(110-c/max(n-1,1)*260)%360
        light=18 if not v else 45+level(v)*5
        def faces(z):
            a,b,d,e=pt(c,r,z),pt(c+1,r,z),pt(c,r+1,z),pt(c+1,r+1,z)
            return [points([a,b,e,d]),points([b,e,pt(c+1,r+1),pt(c+1,r)]),points([d,e,pt(c+1,r+1),pt(c,r+1)])]
        for j,(low,high) in enumerate(zip(faces(0),faces(h))):
            color=f'hsl({hue:.0f},72%,{max(7,light-j*12)}%)'
            body+=f'<polygon points="{high}" fill="{color}"><animate attributeName="points" from="{low}" to="{high}" begin="{.25+c*.026:.2f}s" dur=".65s" fill="freeze"/></polygon>'
    body+=text(25,372,'Peak day: '+str(data['peak']['contributionCount'])+' contributions',15,A,MONO)
    vals=[('Commits',data['commits']),('Pull requests',data['prs']),('Stars',data['stars']),('Forks',data['forks']),('Public repos',data['repos']),('Best streak',data['streak'])]
    for i,(name,value) in enumerate(vals):
        x=20+(i%2)*205;y=394+(i//2)*82
        body+=card(x,y,195,72,P[i])+text(x+13,y+24,name,15,'#b3c3dd')
        if value is None: body+=text(x+13,y+57,'—',28,P[i],FONT,weight=800)
        else: body+=countup(x+13,y+57,value,.5+i*.2,27,P[i])
    body+=text(25,670,'TOP LANGUAGES',15,A,MONO)
    total=sum(v[0] for _,v in data['langs']) or 1
    for i,(name,(size,color)) in enumerate(data['langs'][:5]):
        y=702+i*35
        body+=text(25,y,name,15,'#f0f4ff')+text(415,y,f'{size/total*100:.1f}%',15,'#aabddb',MONO,'end')
        body+=f'<rect x="25" y="{y+8}" width="390" height="5" rx="2.5" fill="#ffffff" opacity=".1"/><rect x="25" y="{y+8}" width="{390*size/total:.2f}" height="5" rx="2.5" fill="{color}"/>'
    return mobile_panel(895,'~/year-in-code',body,'daily activity')

def fish_mobile(weeks,total):
    from fish import route_through_empty, smooth, fish_shape, palette
    body='<defs><linearGradient id="fb" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffb347"/><stop offset="1" stop-color="#ff6a3d"/></linearGradient></defs>'
    colors=palette(A)
    active=sum(bool(d['contributionCount']) for w in weeks for d in w['contributionDays'])
    body+=text(24,83,f'{total:,} contributions · {active} active days',17,'#dfeafa')
    half=(len(weeks)+1)//2
    for row,group in enumerate((weeks[:half],weeks[half:])):
        gy=125+row*154
        days={(c,d['weekday']):d['contributionCount'] for c,w in enumerate(group) for d in w['contributionDays']}
        empty={k for k,v in days.items() if not v}
        def center(c,r): return (27+c*14.6,gy+r*14.6)
        for (c,r),v in days.items():
            x,y=center(c,r)
            color=colors[min(4,1+(v>=3)+(v>=6)+(v>=10))] if v else '#1d2948'
            body+=f'<rect x="{x-5.5:.1f}" y="{y-5.5:.1f}" width="11" height="11" rx="2.2" fill="{color}"/>'
        if empty:
            order=route_through_empty(empty,(-25,gy+45))
            pts=[(-50,gy+45)]+[center(*k) for k in order]+[(W+45,gy+45)]
            path,length,at=smooth(pts)
            duration=length/48+2
            eaten={}
            for i,k in enumerate(order): eaten.setdefault(k,at[i+1]/48/duration)
            for k,t in eaten.items():
                x,y=center(*k)
                body+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.9" fill="#9fe8ff"><animate attributeName="opacity" values="1;1;0;0;1" keyTimes="0;{t:.4f};{min(t+.002,.985):.4f};.99;1" dur="{duration:.2f}s" repeatCount="indefinite"/></circle>'
            body+=f'<g><g transform="scale(.85)">{fish_shape()}</g><animateMotion path="{path}" rotate="auto" dur="{duration:.2f}s" repeatCount="indefinite"/></g>'
    body+=text(24,407,'Fish eats empty days. Contributions stay.',15,'#aabed8')
    return mobile_panel(432,'~/fish-tank',body,'daily refill')

def write_dynamic(data,repos):
    write('city-mobile.svg',city_mobile(data),'profile')
    write('fish-mobile.svg',fish_mobile(data['weeks'],data['total']),'profile')
    write('repository-orbits-mobile.svg',orbit_mobile(repos),'profile')
    write('activity-monitor-mobile.svg',dashboard_mobile(repos),'profile')

if __name__=='__main__':
    if '--static' in sys.argv: static()
    if '--data' in sys.argv:
        p=Path(sys.argv[sys.argv.index('--data')+1])
        data=json.loads(p.read_text(encoding='utf-8'))
        from lab import repos_for
        write_dynamic(data,repos_for('aryanvector',None))
    else:
        from city import fetch
        from lab import repos_for
        import os
        token=os.environ.get('GITHUB_TOKEN')
        if token: write_dynamic(fetch(sys.argv[1],token),repos_for(sys.argv[1],token))
