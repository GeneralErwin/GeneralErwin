import {createShell} from "./shell.js";
import {expandedCommandCatalogue} from "./command-expansions.js";
const term=new window.Terminal({cursorBlink:true,cursorStyle:"bar",fontFamily:'"DM Mono", monospace',fontSize:12,lineHeight:1.55,scrollback:3000,convertEol:true,theme:{background:"#080b10",foreground:"#d8e0e9",cursor:"#a3e635",selectionBackground:"#a3e63535",green:"#a3e635",blue:"#82aaff",cyan:"#89ddff",red:"#f07178",yellow:"#e6c46a"}});
const fit=new window.FitAddon.FitAddon();term.loadAddon(fit);term.open(document.getElementById("terminal"));
const shell=createShell(term,{directory:p=>document.getElementById("cwd").textContent=p,status:s=>document.getElementById("status").textContent=s});
function resize(){try{fit.fit()}catch{}}window.addEventListener("resize",resize);setTimeout(resize,80);
document.getElementById("clear").onclick=()=>{term.clear();shell.prompt();term.focus()};
document.querySelectorAll("[data-cmd]").forEach(b=>b.onclick=()=>{term.focus();shell.external(b.dataset.cmd)});
document.getElementById("browse").onclick=()=>{document.getElementById("catalogue").classList.add("open");document.getElementById("catalogue").scrollIntoView({behavior:"smooth"})};
document.getElementById("close").onclick=()=>document.getElementById("catalogue").classList.remove("open");
const data=[...shell.catalogue(),...expandedCommandCatalogue],cat=document.getElementById("category"),search=document.getElementById("search"),results=document.getElementById("results");
document.getElementById("count").textContent=data.length.toLocaleString();
[...new Set(data.map(x=>x.category))].sort().forEach(x=>{const o=document.createElement("option");o.value=x;o.textContent=x;cat.append(o)});
function render(){const q=search.value.toLowerCase().trim(),c=cat.value,all=data.filter(x=>(c==="all"||x.category===c)&&(!q||x.name.toLowerCase().includes(q)||x.description.toLowerCase().includes(q))),shown=all.slice(0,180);results.replaceChildren();shown.forEach(x=>{const row=document.createElement("div");row.className="item";const n=document.createElement("code"),d=document.createElement("span"),s=document.createElement("em");n.textContent=x.name;d.textContent=x.description;s.textContent=x.level==="built"?"BUILT-IN":x.level==="simulated"?"SIMULATED":"INDEXED";if(x.level==="built")s.className="built";row.append(n,d,s);results.append(row)});document.getElementById("more").textContent=all.length>shown.length?"Showing "+shown.length+" of "+all.length+" results. Refine your search.":all.length+" matching commands."}
search.oninput=render;cat.onchange=render;render();term.focus();