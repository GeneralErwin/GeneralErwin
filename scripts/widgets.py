import os,re,math,json,subprocess,tempfile,datetime as dt,urllib.request as U
from generate import *   # builds the original widgets first
def card(h,body=""): return f'<rect width="900" height="{h}" rx="14" fill="{BG}"/>'+body
def T(x,y,s,size=16,c=None,a="middle",op=1): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c or ink}" text-anchor="{a}" opacity="{op}">{s}</text>'
def icon(n,x,y,s,c):
    try:
        raw=U.urlopen(f"https://cdn.jsdelivr.net/npm/simple-icons@11.15.0/icons/{n}.svg",timeout=20).read().decode()
        d=re.search(r' d="([^"]+)"',raw)[1]
        return f'<path transform="translate({x-s/2:.0f} {y-s/2:.0f}) scale({s/24:.3f})" fill="{c}" d="{d}"/>'
    except Exception as e: print(n,e); return T(x,y+5,n,11,c)
def languages():
    b=card(420); cx,cy=450,210
    for names,rx,ry,dur in ((["rust","python","c"],170,75,26),(["cplusplus","javascript","typescript","html5","css3"],380,165,48)):
        path=f"M{cx-rx} {cy}a{rx} {ry} 0 1 1 {2*rx} 0a{rx} {ry} 0 1 1 {-2*rx} 0"
        b+=f'<path d="{path}" fill="none" stroke="{acc}" opacity=".25" stroke-dasharray="3 7"/>'
        for i,n in enumerate(names):
            b+=f'<g><circle r="30" fill="{BG}" stroke="{acc}" stroke-width="2"/>{icon(n,0,0,32,ink)}<animateMotion dur="{dur}s" begin="-{dur*i/len(names):.1f}s" repeatCount="indefinite" path="{path}"/></g>'
    b+=f'<circle cx="{cx}" cy="{cy}" r="38" fill="{acc}" class="s"/><circle cx="{cx}" cy="{cy}" r="54" fill="{acc}" opacity=".15" class="s"/>'
    svg("orbit",900,420,b,".s{animation:s 3s ease-in-out infinite}@keyframes s{50%{opacity:.5}}")
def tools():
    b=card(130)
    for i,n in enumerate(["nodedotjs","git","github","docker","gnubash","visualstudiocode","linux","windows11"]):
        x=75+i*107
        b+=f'<g class="h" style="animation-delay:-{i*.35:.2f}s"><rect x="{x-42}" y="23" width="84" height="84" rx="18" fill="{acc}" fill-opacity=".1" stroke="{acc}" stroke-opacity=".5"/>{icon(n,x,65,42,acc)}</g>'
    svg("tools",900,130,b,".h{animation:h 3s ease-in-out infinite}@keyframes h{50%{transform:translateY(-8px)}}")
def clock():
    b=card(170)
    for i in range(24):
        day=6<=i<18
        b+=f'<rect x="{30+i*35}" y="62" width="30" height="46" rx="7" fill="{acc if day else far}" opacity="{.85 if day else .22}"/>'+T(45+i*35,128,f"{i:02}",12,op=.6)
    b+=T(30,40,"Tehran  UTC+3:30",18,a="start")+T(870,40,"tap to compare with your time",16,acc,"end")
    svg("clock",900,170,b)
def count():
    lines=letters=0
    try:
        for r in api(f"/users/{USER}/repos?per_page=100"):
            if r["fork"] or r["name"]==USER: continue
            d=tempfile.mkdtemp()
            subprocess.run(["git","clone","-q","--depth","1",r["clone_url"],d],check=True,timeout=600)
            for f in subprocess.check_output(["git","-C",d,"ls-files","-z"]).decode(errors="ignore").split("\0"):
                p=os.path.join(d,f)
                if not re.search(r"\.(rs|py|c|h|cc|cpp|hpp|js|jsx|ts|tsx|html|css|sh)$",f) or re.search(r"(^|/)(node_modules|vendor|target|dist|build)/|\.min\.",f): continue
                if os.path.islink(p) or os.path.getsize(p)>500000: continue
                s=open(p,errors="ignore").read(); lines+=len(s.splitlines()); letters+=sum(map(str.isalpha,s))
    except Exception as e: print("count skipped:",e); return
    for name,v,label in (("lines",lines,"lines of code"),("letters",letters,"letters of code")):
        b=f'<rect width="440" height="170" rx="14" fill="{BG}"/><g class="n">{T(220,98,format(v,","),54,acc)}</g>'+T(220,140,label,17,op=.75)
        svg(name,440,170,b,".n{animation:n 1.6s ease-out both}@keyframes n{from{opacity:0;transform:translateY(24px)}}")
def calendar():
    q='{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount weekday}}}}}}'%USER
    req=U.Request("https://api.github.com/graphql",json.dumps({"query":q}).encode(),{"Authorization":"Bearer "+os.environ["GITHUB_TOKEN"],"User-Agent":USER})
    return json.load(U.urlopen(req,timeout=30))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
def eater():
    if S=="winter": return f'<circle r="10" fill="#fff"/><circle cy="-13" r="7" fill="#fff"/><circle cx="3" cy="-14" r="1.5" fill="{BG}"/><path d="M6 -12l9 2-9 2z" fill="#ff9d4d"/>'
    if S=="spring": return '<ellipse cx="-3" cy="-9" rx="6" ry="9" fill="#fff" opacity=".8"/><ellipse rx="12" ry="8" fill="#ffd84d"/><path d="M-3 -8v16M4 -7v14" stroke="#222" stroke-width="3"/>'
    if S=="summer": return f'<path d="M-13 2h26l-6 9h-14z" fill="{acc}"/><path d="M0 1v-18l12 15z" fill="#fff"/>'
    return '<ellipse rx="11" ry="9" fill="#c9702c"/><path d="M-12 -3Q0 -20 12 -3z" fill="#6b3a1e"/><circle cx="4" cy="2" r="2" fill="#111"/>'
def contributions():
    try: cal=calendar()
    except Exception as e: print("calendar skipped:",e); return
    weeks=cal["weeks"]; days=[d for x in weeks for d in x["contributionDays"]]; top=max([d["contributionCount"] for d in days]+[1])
    n=len(weeks); D=n*.55; b=card(190); path=""
    for i,x in enumerate(weeks):
        cx=30+i*16
        y1,y2=(32,128) if i%2==0 else (128,32)
        path+=f'{"M" if i==0 else "L"}{cx+0} {y1+6}L{cx} {y2+6}'
        for d in x["contributionDays"]:
            row=d["weekday"]; c=d["contributionCount"]
            t=(i*112+16*(row if i%2==0 else 6-row))/(n*112-16)*.95
            op=.12 if not c else .35+.65*min(1,c/top*2)
            anim=f'<animate attributeName="opacity" dur="{D:.1f}s" repeatCount="indefinite" calcMode="discrete" keyTimes="0;{t:.4f};0.98" values="{op:.2f};.08;{op:.2f}"/>' if c else ""
            b+=f'<rect x="{cx-6}" y="{32+row*16}" width="12" height="12" rx="3" fill="{acc}" opacity="{op:.2f}">{anim}</rect>'
    b+=f'<g>{eater()}<animateMotion dur="{D:.1f}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;1;1" keyTimes="0;0.95;1" path="{path}"/></g>'
    b+=T(30,172,f'{cal["totalContributions"]:,} contributions this year',16,a="start",op=.8)
    svg("contrib",900,190,b)
    cur=best=run=0
    for d in days:
        run=run+1 if d["contributionCount"] else 0; best=max(best,run)
    for d in reversed(days[:-1] if not days[-1]["contributionCount"] else days):
        if not d["contributionCount"]: break
        cur+=1
    wk=[sum(d["contributionCount"] for d in days if d["weekday"]==k) for k in range(7)]; m=max(wk+[1])
    b=card(190)
    for x,v,l in ((110,cur,"day streak"),(290,best,"best streak")): b+=T(x,105,v,52,acc)+T(x,140,l,15,op=.75)
    for k,v in enumerate(wk):
        h=8+110*v/m; x=460+k*58
        b+=f'<rect class="u" x="{x}" y="{150-h:.0f}" width="36" height="{h:.0f}" rx="8" fill="{acc}" style="transform-origin:0 150px;animation-delay:{k*.1:.1f}s"/>'+T(x+18,172,"SMTWTFS"[k],13,op=.6)
    svg("rhythm",900,190,b,".u{animation:u 1s ease-out both}@keyframes u{from{transform:scaleY(0)}}")
def constellation():
    try: repos=sorted([r for r in api(f"/users/{USER}/repos?per_page=100") if not r["fork"] and r["name"]!=USER],key=lambda r:r["pushed_at"],reverse=True)[:9]
    except Exception as e: print(e); return
    pts=[(900*(i+1)//(len(repos)+1),(70,150,95,185,60,140,200,85,160)[i]) for i in range(len(repos))]
    b=card(250)+f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{acc}" opacity=".35"/>'
    for i,(r,(x,y)) in enumerate(zip(repos,pts)):
        rad=5+min(14,math.log2(r["size"]+2))
        b+=f'<circle class="s" cx="{x}" cy="{y}" r="{rad:.0f}" fill="{acc}" style="animation-delay:-{i*.4:.1f}s"/>'+T(x,y+rad+20,r["name"][:18 if len(repos)<6 else 11],12)
    svg("stars",900,250,b,".s{animation:s 3s infinite}@keyframes s{50%{opacity:.4}}")
for f in (languages,tools,clock,count,contributions,constellation): f()
def img(n,w="100%"): return f'<img src="./assets/{n}.svg?s={S}" width="{w}" alt="{n}">' if os.path.exists(f"assets/{n}.svg") else ""
page=f"https://generalerwin.github.io/{USER}/clock.html"
extra="\n\n".join([img("orbit"),img("tools"),f'<a href="{page}">{img("clock")}</a>',img("lines","49%")+" "+img("letters","49%"),img("contrib"),img("rhythm"),img("stars")])
R=open("README.md").read().replace("<table>",extra+"\n\n<table>",1)
open("README.md","w").write(R)
