import os,json,math,random,datetime as dt,urllib.request as U
USER="GeneralErwin"; SITE=f"https://generalerwin.github.io/{USER}/terminal.html"
P={ # sky top, sky bottom, far, mid, near, accent, ink
"winter":("#0b1a33","#6f9fd0","#a9c8e8","#d5e8f8","#f7fbff","#a9dcff","#f2f8ff"),
"spring":("#35366b","#f2b5c8","#9c8fc0","#6fa58a","#2f6b4f","#ffb7d0","#fff5f8"),
"summer":("#075a80","#8fe0d6","#3f9e9a","#1d7468","#0d4a45","#ffd166","#fffbea"),
"autumn":("#2b1220","#e8894a","#9a4a32","#6b2b22","#3a1512","#ffa94d","#fff1df")}
def season(d): return ["winter","winter","spring","spring","spring","summer","summer","summer","autumn","autumn","autumn","winter"][d.month-1]
now=dt.datetime.now(dt.timezone(dt.timedelta(hours=3,minutes=30))); S=os.environ.get("SEASON") or season(now)
top,bot,far,mid,near,acc,ink=P[S]; BG="#0c1420" if S=="winter" else {"spring":"#1d1a2e","summer":"#062a30","autumn":"#1f100e"}[S]
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
def svg(name,w,h,body,css=""):
    open(f"assets/{name}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="{MONO}"><style>{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>')
def banner():
    r=random.Random(7)
    def ridge(base,amp,col,step):
        pts=" ".join(f"{x},{base-r.random()*amp:.0f}" for x in range(0,1201+step,step))
        return f'<polygon points="0,320 {pts} 1200,320" fill="{col}"/>'
    b=f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="{bot}"/></linearGradient><clipPath id="c"><rect width="1200" height="320" rx="18"/></clipPath></defs><g clip-path="url(#c)"><rect width="1200" height="320" fill="url(#s)"/><circle cx="930" cy="90" r="42" fill="{ink}" opacity=".92"/>'
    b+=ridge(230,130,far,120)+ridge(268,80,mid,90)+ridge(300,45,near,60)
    for i in range(80):
        x,y,d,dl=r.randrange(1200),r.randrange(300),r.uniform(6,14),r.uniform(0,14)
        if S=="winter": e=f'<circle cx="{x}" r="{r.uniform(1,3.5):.1f}" fill="#fff"'
        elif S=="spring": e=f'<ellipse cx="{x}" rx="5" ry="3" fill="{acc}"'
        elif S=="autumn": e=f'<path d="M{x} -7l7 7-7 7-7-7z" fill="{r.choice([acc,"#d9482b","#e6b13c"])}"'
        else: b+=f'<circle cx="{x}" cy="{y}" r="2.5" fill="{acc}" class="g" style="animation-delay:-{dl:.1f}s"/>'; continue
        b+=e+f' class="f" style="animation-duration:{d:.1f}s;animation-delay:-{dl:.1f}s"/>'
    svg("banner",1200,320,b+"</g>",".f{animation:f linear infinite}@keyframes f{from{transform:translate(0,-20px)}to{transform:translate(60px,340px)}}.g{animation:g 4s ease-in-out infinite}@keyframes g{50%{opacity:.1;transform:translate(14px,-18px)}}")
def terminal():
    lines=["$ uname -sr","Linux 6.8.0-generic","$ ls","Documents  Downloads  notes.txt","$ █"]
    b=f'<rect width="900" height="290" rx="14" fill="{BG}" stroke="{acc}" stroke-width="2"/><g fill="{acc}"><circle cx="26" cy="24" r="6"/><circle cx="48" cy="24" r="6" opacity=".6"/><circle cx="70" cy="24" r="6" opacity=".3"/></g><path d="M0 46H900" stroke="{acc}" opacity=".3"/>'
    for i,l in enumerate(lines):
        b+=f'<text x="28" y="{86+i*36}" font-size="21" xml:space="preserve" fill="{acc if l[0]=="$" else ink}" class="l" style="animation-delay:{i*.9}s">{l}</text>'
    b+=f'<rect x="648" y="226" width="224" height="42" rx="8" fill="{acc}"/><text x="760" y="253" text-anchor="middle" font-size="18" fill="{BG}">open terminal</text>'
    svg("terminal",900,290,b,".l{animation:t .7s steps(24) both}@keyframes t{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}")
def year():
    s=dt.date(now.year,1,1); n=(dt.date(now.year+1,1,1)-s).days; today=(now.date()-s).days
    b=f'<rect width="900" height="150" rx="14" fill="{BG}"/>'
    for i in range(n):
        d=s+dt.timedelta(i); c=P[season(d)][5]
        b+=f'<rect x="{24+(i//7)*16}" y="{20+(i%7)*16}" width="11" height="11" rx="3" fill="{c}" opacity="{1 if i<=today else .18}"'+(' class="n" stroke="#fff" stroke-width="2"' if i==today else "")+"/>"
    svg("year",900,150,b,".n{animation:p 1.4s infinite}@keyframes p{50%{opacity:.2}}")
def api(path):
    h={"User-Agent":USER}
    if os.environ.get("GITHUB_TOKEN"): h["Authorization"]="Bearer "+os.environ["GITHUB_TOKEN"]
    return json.load(U.urlopen(U.Request("https://api.github.com"+path,headers=h),timeout=20))
def code():
    try:
        repos=[r for r in api(f"/users/{USER}/repos?per_page=100") if not r["fork"]]; L={}
        for r in repos:
            for k,v in api(f"/repos/{r['full_name']}/languages").items(): L[k]=L.get(k,0)+v
    except Exception as e: print("stats skipped:",e); return os.path.exists("assets/code.svg")
    top5=sorted(L.items(),key=lambda x:-x[1])[:5]; T=sum(v for _,v in top5) or 1; x=24
    cols=[acc,ink,bot,far,"#8b93a7"]; b=f'<rect width="900" height="130" rx="14" fill="{BG}"/>'
    for i,(k,v) in enumerate(top5):
        w=852*v/T; b+=f'<rect x="{x:.0f}" y="26" width="{max(w-3,2):.0f}" height="26" rx="5" fill="{cols[i]}"/><circle cx="{34+i*172}" cy="88" r="7" fill="{cols[i]}"/><text x="{48+i*172}" y="94" font-size="16" fill="{ink}">{k} {v*100/T:.0f}%</text>'; x+=w
    svg("code",900,130,b); return True
os.makedirs("assets",exist_ok=True)
banner(); terminal(); year(); has=code()
a=lambda n:f'<img src="./assets/{n}.svg?s={S}" width="100%" alt="{n}">'
R=f'<div align="center">\n\n{a("banner")}\n\n<a href="{SITE}">{a("terminal")}</a>\n\n{a("year")}\n\n'+(a("code")+"\n\n" if has else "")
R+=f'<table><tr><td width="50%">\n<a href="https://discord.com/users/1229741033265299506"><img src="https://lanyard.cnrad.dev/api/1229741033265299506?bg={BG[1:]}&borderRadius=14px&animated=true" width="100%" alt="Discord"></a>\n</td><td width="50%">\n<a href="https://open.spotify.com/user/31sq63dnxufdfwkvttd22eawyu64"><img src="https://spotify-github-profile.kittinanx.com/api/view?uid=31sq63dnxufdfwkvttd22eawyu64&cover_image=true&theme=default&show_offline=true&background_color={BG[1:]}&bar_color={acc[1:]}&bar_color_cover=false" width="100%" alt="Spotify"></a>\n</td></tr></table>\n\n</div>\n'
open("README.md","w").write(R)
