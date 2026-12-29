"use strict";
const el = selector => document.querySelector(selector);
const repo = "https://github.com/Matthew-Eucaristo/math-problems";
const search = el("#search"), sort = el("#sort"), modal = el("dialog");
const params = new URLSearchParams(location.search);
let records = [], filter = params.get("filter") || "All";
const options = [...document.querySelectorAll("#filters button")];
if (!options.some(b => b.dataset.filter === filter)) filter = "All";
search.value = params.get("q") || "";
if (["alpha","asc"].includes(params.get("sort"))) sort.value = params.get("sort");

function drawGraph() {
  const svg = el("#diagram svg");
  const point = (i,n,r) => [210+r*Math.sin(2*Math.PI*i/n),101-r*Math.cos(2*Math.PI*i/n)];
  const outer = Array.from({length:5},(_,i)=>point(i,5,95));
  const ring = Array.from({length:10},(_,i)=>point(i,10,58));
  const inner = outer.map((_,i)=>point(i+.5,5,29));
  function add(type,attrs) {
    const obj = document.createElementNS(svg.namespaceURI,type);
    for (const [key,value] of Object.entries(attrs)) obj.setAttribute(key,value);
    svg.append(obj);
  }
  function edge([x1,y1],[x2,y2]) {
    add("line",{x1,y1,x2,y2,stroke:"#b5cadf","stroke-width":1.25});
  }
  for (const nodes of [outer,ring,inner]) nodes.forEach((p,i)=>edge(p,nodes[(i+1)%nodes.length]));
  outer.forEach((p,i)=>{edge(p,ring[i*2]);edge(inner[i],ring[i*2+1]);});
  for (const nodes of [outer,ring,inner]) nodes.forEach(([cx,cy],i)=>
    add("circle",{cx,cy,r:4.2,fill:nodes===ring && i%2?"#fff5e9":"#ff714c",stroke:"#13243a","stroke-width":1.4}));
}
drawGraph();

function node(tag, text, cls) {
  const n = document.createElement(tag);
  if (text != null) n.textContent = text;
  if (cls) n.className = cls;
  return n;
}
function link(label,href) {
  const a = node("a",label);
  a.href = href;
  return a;
}
const displayDate = iso => new Date(iso+"T00:00:00Z").toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric",timeZone:"UTC"});
const lean = r => r.files.filter(name=>name.endsWith(".lean"));
const doi = r => "10.48550/arXiv."+r.id;
const newlyCovered = r => r.theorem && r.edition==="December 2026";
const narrow = matchMedia("(max-width:650px)");
function placeholder() {
  search.placeholder = !onNotes ? (narrow.matches ? "Question, Q number or OEIS ID…" : "Search a question, Q number, author, arXiv ID or OEIS sequence…") : narrow.matches ? "DOI, arXiv ID, title or author…" : "Search DOI, arXiv ID, author, title or question…";
}
narrow.addEventListener("change",placeholder);
const clean = text => text.normalize("NFKD").replace(/\p{M}/gu,"").toLowerCase()
  .replace(/(?:https?:\/\/)?(?:(?:www\.)?arxiv\.org\/(?:abs|pdf)\/|(?:dx\.)?doi\.org\/|arxiv:|doi:)/g," ")
  .replace(/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?/g,"$1")
  .replace(/[^\p{L}\p{N}]+/gu," ").trim();
function label(r) {
  const tags = node("div",null,"tags");
  tags.append(node("span",r.kind,"tag "+r.kind));
  if (r.theorem) tags.append(node("span","✓ Lean verified","tag Verified"));
  else if (r.check && lean(r).length) tags.append(node("span","Lean lemmas","tag Checked"));
  else if (r.check) tags.append(node("span","Written argument","tag"));
  else if (lean(r).length) tags.append(node("span","Lean files","tag"));
  return tags;
}
const entriesButton=el("#entries-view"), notesButton=el("#notes-view");
let entries=[], category=params.get("status") || "All";
let onNotes=params.get("view")==="notes" ||
  (!params.has("view") && ["filter","q","sort"].some(key=>params.has(key)));

function showPicks() {
  const picks = window.proofGuides?.daily;
  if (!picks) return;
  const day = Math.floor((Date.now() - Date.UTC(2026,11,27)) / 86400000);
  for (let i=0; i<3; i++) {
    const p = picks[((day*3+i) % picks.length + picks.length) % picks.length];
    const item = link(null,"explore/"+p.key+".html");
    const img = node("img");
    img.alt = "";
    img.src = "explore/"+p.key+".png";
    img.width = 1200;
    img.height = 630;
    const caption = node("div");
    caption.append(node("small",p.label.split(" · ")[0]+" · "+p.status), node("span",p.title));
    item.append(img,caption);
    el("#picks").append(item);
  }
}

function loadEntries({questions,papers},series) {
  const sources=new Map(papers.map(r=>[r.id,r]));
  const questionID=n=>"Q"+String(n).padStart(3,"0");
  const byNumber=new Map(questions.flatMap(q=>[q.number,...(q.aliases||[])].map(n=>[n,"q"+q.number])));
  entries=questions.map(q=>{
    const paper=sources.get(q.id);
    const byline=[q.id,q.section, paper?.authors.join(", ") || q.source].join(" · ");
    const lead=window.proofGuides?.titles["q"+q.number];
    const text=clean([lead,q.question,byline,q.status,q.group,q.slug,q.why,q.test,paper?.title].join(" "));
    return {id:questionID(q.number),key:byNumber.get(q.number),title:lead||q.question,byline,text,
      status:q.status,group:q.group,recent:q.recent,round:q.round || 2};
  }).sort((a,b)=>Number(!!b.recent)-Number(!!a.recent) || b.round-a.round);
  for (const r of series) entries.push({
    id:r.id,key:r.id,status:"Identity",group:r.group,
    title:"Sum of "+r.source+"(k) × exp(−πk) for k ≥ 0",
    byline:"OEIS sequence by "+r.author+" · Shared evaluation theorem",
    text:clean([r.id,r.source,r.group,r.author,"OEIS series identity empirical"].join(" "))
  });
  entriesButton.querySelector("span").textContent=entries.length;
  const groups={All:"All entries",Answer:"Answers",Partial:"Partial",Open:"Open here",Identity:"Series"};
  if(!Object.hasOwn(groups,category)) category="All";
  for (const [status,label] of Object.entries(groups)) {
    const count=entries.filter(e=>status==="All" || e.status===status).length;
    const button=node("button",label+" "+count);
    button.dataset.status=status;
    button.onclick=()=>{category=status;update()};
    el("#entry-filters").append(button);
  }
  function select() {
    const words=clean(search.value).split(" ");
    const q=search.value.trim().match(/^q\s*0*(\d+)$/i);
    const range=search.value.trim().match(/^q(\d+)\s*[-–]\s*q?(\d+)$/i);
    const inRange=range && new Set([...byNumber].filter(([n])=>n>=Number(range[1]) &&
      n<=Number(range[2])).map(([,key])=>key));
    const selected=entries.filter(e=>(category==="All" || category===e.status) &&
      (inRange ? inRange.has(e.key) : q ? e.key===byNumber.get(Number(q[1])) : words.every(w=>e.text.includes(w))));
    const n=selected.length;
    el("#count").textContent=n+" "+(n===1?"entry":"entries")+" / "+entries.length;
    el("#clear").hidden=!search.value && category==="All";
    for (const b of el("#entry-filters").children)
      b.setAttribute("aria-pressed",b.dataset.status===category);
    el("#summary").textContent=questions.length+" research questions and "+series.length+
      " series evaluations using one theorem. Answers include prior work with attribution. ";
    el("#summary").append(link("Two Kneser conjectures", "?view=entries&q=Q361-Q362"),
      " · ",link("Find the nine missing triples", "explore/q362.html"),". ");
    el("#summary").append(link("Five questions about anonymous sensors", "?view=entries&q=Q356-Q360"),
      " · ",link("Try turning off a sensor", "explore/q358.html"),". ");
    el("#summary").append(link("12 graph spectrum questions", "?view=entries&q=Q344-Q355"),
      " include a ",link("correction to a printed example", "explore/q350.html"),". ");
    el("#summary").append(link("Six results on graphs and box colorings", "?view=entries&q=Q338-Q343"),
      " include a ",link("52-layer counterexample", "explore/q339.html"),". ");
    el("#summary").append(link("Baca rangkuman dalam bahasa Indonesia", "cerita/desember.html"), " · ");
    el("#summary").append(link("15 questions from five December papers", "?view=entries&q=Q323-Q337"),
      " include 14 proposed answers and one partial result. ");
    el("#summary").append(link("100 binary board problems", "?view=entries&q=binary+boards"),
      " share a transfer matrix proof. ", link("Download boards and code (ZIP)", "binary-boards.zip"));
    const rows=selected.map(e=>{
      const a=link(null,"explore/"+e.key+".html");
      a.className="entry catalog";
      const info=node("div",e.id,"number");
      info.append(node("span",e.group));
      const title=node("div",e.title,"name");
      title.append(node("span",e.byline,"byline"));
      const tags=node("div",null,"tags");
      tags.append(node("span",e.status==="Identity"?"Series":e.status,"tag "+e.status));
      if(e.recent) tags.append(node("span","Latest","tag Counterexample"));
      a.append(info,title,tags,node("span","↗","arrow"));
      return a;
    });
    const switchView=node("button","Search paper notes ↗");
    switchView.onclick=()=>notesButton.click();
    el("#results").replaceChildren(...(n?rows:[node("p","No matches in these entries."),switchView]));
  }
  return select;
}

let displayEntries;
function update() {
  const url=new URL(location.href);
  const view=onNotes?"notes":(search.value || category!=="All"?"entries":"");
  const state={view,q:search.value,status:!onNotes && category!=="All"?category:"",
    filter:onNotes && filter!=="All"?filter:"",sort:onNotes && sort.value!=="desc"?sort.value:""};
  for (const [key,value] of Object.entries(state))
    value ? url.searchParams.set(key,value) : url.searchParams.delete(key);
  history.replaceState(history.state,"",url);
  entriesButton.setAttribute("aria-pressed",!onNotes);
  notesButton.setAttribute("aria-pressed",onNotes);
  el("#entry-filters").hidden=onNotes;
  el(".tools").hidden=!onNotes;
  el("#scope").hidden=!onNotes || filter!=="Verified";
  el("#new-scope").hidden=!onNotes || filter!=="New";
  el("#featured").hidden = onNotes || !!search.value || category!=="All";
  placeholder();
  if(!onNotes) return displayEntries();
  const papers=new Set(records.map(r=>r.id)).size;
  el("#summary").textContent=records.length+" notes on "+papers+" papers. A paper can have several notes. Open a note to check the exact proof and code.";
  if(!entries.length) el("#summary").append(" Entries unavailable. ",link("Open the offline reader ↗","research.html"));
  showNotes();
}

function showNotes() {
  options.forEach(b=>b.setAttribute("aria-pressed",String(b.dataset.filter===filter)));
  const words = clean(search.value).split(" ");
  const target = search.value.trim().toLowerCase();
  const matches = r => r.theorem?.toLowerCase()===target || r.related?.some(([name])=>name.toLowerCase()===target);
  const byTheorem = records.some(matches);
  const selected = records.filter(r=>
    (filter==="All" || filter===r.kind || (filter==="Verified" && r.theorem) ||
      (filter==="New" && newlyCovered(r)) || (filter==="Lean" && lean(r).length) ||
      (filter==="Checked" && (r.theorem || (r.check && lean(r).length)))) &&
    (byTheorem ? matches(r) : words.every(w=>r.text.includes(w))));
  if(sort.value==="alpha") selected.sort((a,b)=>a.name.localeCompare(b.name));
  if(sort.value==="asc") selected.reverse();
  const papers = new Set(selected.map(r=>r.id)).size;
  el("#count").textContent = selected.length+" note"+(selected.length===1?"":"s")+"  /  "+papers+" paper"+(papers===1?"":"s");
  el("#clear").hidden = !search.value && filter==="All" && sort.value==="desc";
  const rows = selected.map(r=>{
    const a=link(null,"#"+r.slug);
    a.className="entry";
    const info=node("div",r.id,"number");
    info.append(node("span",displayDate(r.date)));
    const title=node("div",r.name,"name");
    if (r.theorem) title.append(node("span",r.section,"target"));
    title.append(node("span",r.authors.join(", "),"byline"));
    a.append(info,title,label(r),node("span","↗","arrow"));
    return a;
  });
  el("#results").replaceChildren(...(rows.length?rows:[node("p","No matches. Try a surname, an arXiv ID or a shorter phrase.")]));
}

function details(text) {
  const d=node("details");
  d.append(node("summary",text));
  return d;
}
const tilingColors=["#93d3bc","#ffb296","#afc9ee","#f4d477"];
function drawTiling(picture,n,parts,labels,description) {
  function add(type,attrs) {
    const obj=document.createElementNS(picture.namespaceURI,type);
    for(const [key,value] of Object.entries(attrs)) obj.setAttribute(key,value);
    picture.append(obj);
    return obj;
  }
  const point=([u,v])=>[180+170*(Number(v)+Number(u)/2)/n,158-85*Math.sqrt(3)*Number(u)/n];
  picture.replaceChildren();
  picture.setAttribute("aria-label",description);
  const colors=tilingColors;
  const transform="matrix("+[85/n,-85*Math.sqrt(3)/n,170/n,0,180,158].join(" ")+")";
  parts.forEach((poly,i)=>add("polygon",{...(n>100 ? {points:poly.map(point).join(" ")} : {points:poly.join(" "),transform}),fill:colors[i],
    stroke:"#13243a","stroke-width":1.7,"vector-effect":"non-scaling-stroke"}));
  if(n<=24) {
    for(let i=1-n;i<n;i++) {
      const l=Math.max(-n,-n-i), r=Math.min(n,n-i);
      for(const ends of [[[i,l],[i,r]],[[l,i],[r,i]],[[l,-i-l],[r,-i-r]]]) {
        const [[x1,y1],[x2,y2]]=ends.map(point);
        add("line",{x1,y1,x2,y2,stroke:"#13243a","stroke-opacity":0.19,"stroke-width":0.7});
      }
    }
  }
  parts.forEach((poly,i)=>{
    const [x,y]=[0,1].map(k=>poly.reduce((sum,p)=>sum+point(p)[k],0)/poly.length);
    add("text",{x,y,"text-anchor":"middle","dominant-baseline":"central",stroke:colors[i],
      "stroke-width":5,"paint-order":"stroke",fill:"#13243a"}).textContent=labels[i];
  });
}

function integerRoot(value) {
  let lo=0n, hi=value+1n;
  while(hi-lo>1n) {
    const mid=(lo+hi)/2n;
    if(mid*mid<=value) lo=mid;
    else hi=mid;
  }
  return lo;
}

function pellView() {
  const panel=node("section",null,"chart pell");
  const label=node("label","Side length");
  label.htmlFor="pell-side";
  const input=node("input");
  Object.assign(input,{id:"pell-side",type:"text",inputMode:"numeric",value:"12",autocomplete:"off"});
  const tools=node("div",null,"pell-tools"), examples=node("div");
  for(const n of [12,13,456,17316]) {
    const pick=node("button",String(n));
    pick.onclick=()=>{input.value=String(n);render();};
    examples.append(pick);
  }
  tools.append(label,input,examples);
  const row=node("div",null,"tiling-row");
  const picture=document.createElementNS("http://www.w3.org/2000/svg","svg");
  picture.setAttribute("viewBox","0 0 360 316");
  picture.setAttribute("role","img");
  const info=node("div",null,"pell-info"), sizes=node("div",null,"pell-sizes");
  const result=node("output"), reason=node("p");
  result.htmlFor.add(input.id);
  info.append(result,reason,sizes);
  panel.append(node("h3","Four pieces · test any side"),
    node("p","Defect two occurs exactly when n = 2m and 10m² + 1 is a square. Choose an example or enter up to 36 digits."),tools,row);
  function render() {
    const raw=input.value.trim();
    for(const button of examples.children) button.setAttribute("aria-pressed",String(raw===button.textContent));
    sizes.replaceChildren();
    row.replaceChildren(info);
    row.classList.add("single");
    if(!/^\d{1,36}$/.test(raw) || BigInt(raw)===0n) {
      result.textContent="Enter a positive integer.";
      reason.textContent="Use up to 36 digits.";
      return;
    }
    const n=BigInt(raw), m=n/2n, v=10n*m*m+1n, x=integerRoot(v);
    if(n===1n) {
      result.textContent="No admissible four-piece tiling";
      reason.textContent="Six cells leave too few different shapes.";
      return;
    }
    if(n%2n!==0n || x*x!==v) {
      const y=integerRoot(5n*n*n/2n);
      const below=5n*n*n-2n*y*y, above=2n*(y+1n)*(y+1n)-5n*n*n;
      const e=y+1n>=2n*n || below<=above ? below : above;
      const bound=(2n*e+2n)/3n;
      const floor=bound<n?bound:n;
      result.textContent="Defect at least "+(floor<3n?3n:floor);
      reason.textContent=(n%2n!==0n?"An odd side cannot equal 2m.":v+" lies between "+x+"² and "+(x+1n)+"².")+
        " The general lower bound uses e = "+e+". The exact minimum may be larger.";
      return;
    }
    row.classList.remove("single");
    row.prepend(picture);
    const a=6n*m*m, areas=[a+1n,a-1n,a,a];
    const l=n, u=2n*n-x, w=n/4n;
    const parts=[[[u,-l],[l,-l],[l,0],[u,l-u]],[[0,-l],[u,-l],[u,l-u],[0,l]],
      [[-l,w],[0,w],[0,l],[-l,l]],[[-l,0],[0,-l],[0,w],[-l,w]]];
    drawTiling(picture,Number(n),parts,"ABCD","Side "+n+", areas "+areas.join(", "));
    result.textContent="Minimum defect 2";
    reason.textContent="With m = "+m+", the square is "+x+"². Two pieces share an area and have different shapes.";
    areas.forEach((area,i)=>{
      const entry=node("div"), letter=node("span","ABCD"[i]);
      letter.style.background=tilingColors[i];
      entry.append(letter,node("b",String(area)));
      sizes.append(entry);
    });
  }
  input.oninput=render;
  render();
  return panel;
}
function hexagonView() {
  const panel=node("section",null,"chart tiling");
  panel.append(node("h3","Three pieces · compare the cuts"));
  const row=node("div",null,"tiling-row");
  const picture=document.createElementNS("http://www.w3.org/2000/svg","svg");
  picture.setAttribute("viewBox","0 0 360 316");
  picture.setAttribute("role","img");
  const controls=node("div");
  const title=node("label");
  title.htmlFor="side-length";
  const range=node("input");
  Object.assign(range,{id:"side-length",type:"range",min:"2",max:"100",value:"11"});
  const comparison=node("div"), report=node("output"), caption=node("p");
  controls.append(title,range,comparison,report,caption);
  row.append(picture,controls);
  panel.append(row);
  function render() {
    const n=range.valueAsNumber, x=Math.floor(Math.sqrt(3*n*n));
    title.textContent="Side length  "+n;
    comparison.replaceChildren();
    const vertices=[[n,0],[0,n],[-n,n],[-n,0],[0,-n],[n,-n]];
    function clip(poly,axis,mark,sign) {
      const out=[];
      poly.forEach((p,i)=>{
        const q=poly[(i+1)%poly.length];
        const a=sign*(p[axis]-mark), b=sign*(q[axis]-mark);
        if(a>=0) out.push(p);
        if(a*b<0) out.push(p.map((z,k)=>z+(q[k]-z)*a/(a-b)));
      });
      return out;
    }
    function candidate(y,parallel) {
      const u=2*n-y, w=Math.floor((y-n+1)/4), mark=parallel ? y+1-2*n : w;
      const above=clip(vertices,0,u,1), rest=clip(vertices,0,u,-1);
      const parts=[above,clip(rest,parallel?0:1,mark,1),clip(rest,parallel?0:1,mark,-1)];
      const area=y*y-n*n, remaining=6*n*n-area;
      const last=parallel ? (y+1)**2-n*n : (remaining-(n+u)*(y-n-4*w))/2;
      const sizes=[area,remaining-last,last];
      const diff=Math.max(...sizes)-Math.min(...sizes);
      return {label:parallel?"Parallel cuts":"T-cut at length "+y,parts,sizes,diff};
    }
    const options=[candidate(x,false)];
    if(n>=4) options.push(candidate(x+1,false),candidate(x,true));
    const best=Math.min(...options.map(p=>p.diff));
    options.forEach(({label,parts,sizes,diff})=>{
      const choice=node("button");
      choice.append(label,node("b","Δ "+diff));
      choice.onclick=()=>{
        for(const b of comparison.children) b.setAttribute("aria-pressed",String(b===choice));
        drawTiling(picture,n,parts,sizes,label+", piece areas "+sizes.join(", "));
        report.textContent="Minimum defect  "+best;
        caption.textContent=diff===best?"This cut attains the minimum. Areas count unit triangles.":"This cut is "+(diff-best)+" above the minimum.";
      };
      comparison.append(choice);
    });
    comparison.children[options.findIndex(p=>p.diff===best)].click();
  }
  range.oninput=render;
  render();
  return panel;
}
function leadChart() {
  const points=[];
  let states=new Map([[0,1n]]);
  const outcomes=[[0,253n],[1,105n]];
  for(let n=1;n<=87;n++) {
    const next=new Map();
    for(const [key,mass] of states) {
      const suffix=key&31, score=key>>5;
      for(const [bit,weight] of outcomes) {
        const word=2*suffix+bit;
        const change=n<6 ? 0 : Number(word===0b100001)-Number(word===0b001100);
        const k=32*(score+change)+(word&31);
        next.set(k,(next.get(k)||0n)+weight*mass);
      }
    }
    states=next;
    if(n<80) continue;
    let margin=0n;
    for(const [key,mass] of states) margin+=BigInt(Math.sign(key>>5))*mass;
    points.push({n,margin,lead:Number(margin)/Number(358n**BigInt(n))});
  }
  const scale=Math.max(...points.map(p=>Math.abs(p.lead)));
  const panel=node("section",null,"chart");
  const bars=node("div",null,"bars");
  const result=node("output"), fraction=details("Exact signed difference");
  result.setAttribute("aria-live","polite");
  const exact=node("p");
  fraction.append(exact);
  for(const {n,margin,lead} of points) {
    const player=margin>0n?"Alice":"Bob";
    const item=node("button",null,player);
    const bar=node("span");
    bar.style.height=(46*Math.abs(lead)/scale)+"px";
    item.append(bar,node("b",n));
    item.setAttribute("aria-label",n+" tosses, "+player+" leads");
    item.setAttribute("aria-pressed","false");
    item.onclick=()=>{
      for(const b of bars.children) b.setAttribute("aria-pressed",String(b===item));
      result.textContent=n+" tosses · "+player+" leads by ≈ "+Math.abs(lead).toExponential(4);
      exact.textContent=margin.toString()+" / 358^"+n;
    };
    bars.append(item);
  }
  panel.append(node("h3","Alice’s win probability minus Bob’s"),bars,result,
    node("p","Select a toss count. The chart counts overlapping matches with exact integers. Lean checks the comparisons at 81, 82, 85 and 86."),fraction);
  bars.children[2].click();
  return panel;
}
function picker(row,label,values,start) {
  const field=node("label",label), select=node("select");
  for (const value of values) select.append(node("option",value));
  select.value=String(start);
  field.append(select);
  row.append(field);
  return select;
}
function reversalView() {
  const panel=node("section",null,"chart graph");
  const controls=node("div",null,"pickers");
  const points=[[129,25],[291,195],[129,110],[291,25],[129,195],[291,110],
    [25,48],[395,48],[25,172],[395,172]];
  const vertices=points.map((_,i)=>i);
  const adj=vertices.map(i=>vertices.filter(j=>i!==j &&
    (i<6&&j<6 ? (i+3)%6===j : i%2===j%2)));
  const start=picker(controls,"From",vertices,6), end=picker(controls,"To",vertices,9);
  const picture=document.createElementNS("http://www.w3.org/2000/svg","svg");
  picture.setAttribute("viewBox","0 0 420 220");
  picture.setAttribute("role","img");
  const result=node("output"), credit=node("p");
  const routes=details("List the shortest paths"), paths=node("p");
  routes.append(paths);
  panel.append(node("h3","Who gets credit for the shortest path?"),controls,
    picture,result,credit,routes);
  function add(tag,attrs) {
    const e=document.createElementNS(picture.namespaceURI,tag);
    for (const [k,v] of Object.entries(attrs)) e.setAttribute(k,v);
    picture.append(e);
    return e;
  }
  function render() {
    const s=Number(start.value), t=Number(end.value);
    for(const opt of start.options) opt.disabled=Number(opt.value)===t;
    for(const opt of end.options) opt.disabled=Number(opt.value)===s;
    const queue=[[s]], found=[];
    for(const path of queue) {
      if(found.length && path.length>found[0].length) break;
      const last=path.at(-1);
      if(last===t) found.push(path);
      else for(const i of adj[last]) if(!path.includes(i)) queue.push([...path,i]);
    }
    const used=i=>found.filter(path=>path.includes(i)).length;
    const interior=vertices.filter(i=>i!==s && i!==t && used(i));
    const description=found.length+" shortest path"+(found.length>1?"s":"")+
      " · distance "+(found[0].length-1);
    result.textContent=description;
    credit.textContent=interior.length ? "Path credit by vertex" :
      "The vertices are adjacent. No other vertex receives credit.";
    for(const i of interior) {
      const badge=node("span",null,"share");
      badge.append(node("b",i),node("span",used(i)+"/"+found.length));
      credit.append(badge);
    }
    paths.textContent=found.map(p=>p.join(" → ")).join("\n");
    picture.replaceChildren();
    picture.setAttribute("aria-label","From "+s+" to "+t+". "+description+". "+paths.textContent);
    for(const active of [false,true]) for(const i of vertices) for(const j of adj[i]) {
      if(i>j || found.some(p=>p.includes(i) && p.includes(j))!==active) continue;
      const [x1,y1]=points[i], [x2,y2]=points[j];
      add("line",{x1,y1,x2,y2,stroke:active?"#206953":"#c6ced2","stroke-width":active?4:1.6});
    }
    points.forEach(([cx,cy],i)=>{
      const endpoint=i===s || i===t;
      add("circle",{cx,cy,r:17,fill:endpoint?"#13243a":used(i)?"#c5efdc":"#faf9f6",
        stroke:endpoint?"#ff704d":used(i)?"#206953":"#9daab3","stroke-width":endpoint?4:2});
      add("text",{x:cx,y:cy+6,fill:endpoint?"white":"#13243a","text-anchor":"middle"}).textContent=i;
    });
  }
  start.onchange=end.onchange=render;
  render();
  return panel;
}
function cryView() {
  const panel=node("section",null,"chart cry");
  const controls=node("div",null,"pickers"), grid=node("div",null,"progression");
  function orders(chars) {
    if(!chars.length) return [""];
    return chars.flatMap(x=>orders(chars.filter(y=>x!==y)).map(tail=>x+tail));
  }
  const core=picker(controls,"Order of 3–6",orders(["3","4","5","6"]),"3465");
  const one=picker(controls,"Position of 1",[1,2,3,4,5,6],6);
  const summary=node("output");
  panel.append(node("h3","Move 2 through the permutation"),controls,grid,summary,
    node("p","Read each row as one insertion of 2. Change the position of 1 to check that all five counts stay fixed."));
  function render() {
    const letters=[...core.value];
    const demands=letters.map((_,i)=>letters.slice(0,letters.indexOf(String(i+3)))
      .filter(x=>Number(x)>i+3).length);
    let base=0, slope=0;
    function assign(due,from=due.length-2) {
      if(due.length===2) {
        base+=1+due[1];
        slope++;
      } else if(from<0) assign(due.slice(0,-1));
      else for(let send=0;send<=due.at(-1);send++) {
        const next=due.slice();
        next[from]+=send;
        next[next.length-1]-=send;
        assign(next,from-1);
      }
    }
    assign([0,0,...demands]);
    grid.replaceChildren();
    for(let j=0;j<=4;j++) {
      const perm=letters.slice();
      perm.splice(j,0,"2");
      perm.splice(Number(one.value)-1,0,"1");
      const item=node("div"), word=node("span"), track=node("span");
      const value=base+j*slope;
      for(const token of perm) word.append(node(token==="2"?"b":"span",token));
      track.append(node("span"));
      track.firstChild.style.width=(100*value/(base+4*slope))+"%";
      item.append(word,track,node("strong",value));
      grid.append(item);
    }
    summary.textContent="Common difference +"+slope+" · first value "+base;
  }
  one.onchange=core.onchange=render;
  render();
  return panel;
}
function preimages(f) {
  const index=new Map();
  for (let F=f;F<=2*f;F++) {
    const S=new Set([0]);
    function visit(i) {
      if (i===F) {
        const deleted=[];
        for (let g=1;g<F;g++) {
          if (S.has(g)) continue;
          let special=true;
          for (const s of S) {
            if (s>0 && g+s<=F && !S.has(g+s)) {special=false;break;}
          }
          if (special) deleted.push(g);
        }
        if (F-deleted.length!==f || 2*(F+1-S.size)!==F+deleted.length+1) return;
        const target=[...S].map(s=>s-deleted.filter(g=>g<s).length).join(",");
        if (!index.has(target)) index.set(target,{F,source:[...S],deleted});
        return;
      }
      let forced=false;
      for (const a of S) {
        if (a>0 && S.has(i-a)) {forced=true;break;}
      }
      if (!forced) visit(i+1);
      if (2*i!==F && !S.has(F-i)) {
        S.add(i);
        visit(i+1);
        S.delete(i);
      }
    }
    visit(1);
  }
  return index;
}

function symmetryView() {
  const panel=node("section",null,"chart symmetry");
  const tools=node("div",null,"pickers"), cells=node("div",null,"cells");
  const select=picker(tools,"Last gap f",[1,3,5,7,9,11,13],9);
  const count=node("span"), hint=node("p"), result=node("div",null,"witness");
  result.setAttribute("aria-live","polite");
  tools.append(count);
  panel.append(node("h3","Does this set have a preimage?"),tools,hint,cells,result);
  function reset() {
    const f=Number(select.value), index=preimages(f);
    const chosen=new Set([0]);
    for (let i=1;2*i<f;i++) chosen.add(f===9&&i===3?i:f-i);
    count.textContent=index.size+" of "+2**((f-1)/2)+" targets occur";
    hint.textContent=f===1?"Only 0 occurs before the final gap.":
      "Select a position to swap it with its mirror. Filled squares belong to the set. All integers above "+f+" belong too.";
    cells.replaceChildren();
    function render() {
      const key=[...chosen].sort((a,b)=>a-b).join(",");
      const found=index.get(key);
      for (const [i,cell] of [...cells.children].entries()) {
        cell.setAttribute("aria-pressed",String(chosen.has(i)));
      }
      const output=node("output",found?"In the image · smallest F = "+found.F:"Outside the image");
      result.replaceChildren(output);
      if (!found) {
        result.append(node("p",chosen.has(1)?"Every image misses 1. This set contains 1.":
          "No source works through F = "+2*f+". The cutoff theorem rules out every larger source."));
        return;
      }
      const row=node("div",null,"cells");
      row.setAttribute("role","img");
      row.setAttribute("aria-label","Members through "+found.F+": "+found.source.join(", ")+
        ". Deleted gaps: "+(found.deleted.join(", ")||"none")+".");
      for (let i=0;i<=found.F;i++) {
        const type=found.source.includes(i)?"member":found.deleted.includes(i)?"deleted":"gap";
        row.append(node("span",i,type));
      }
      result.append(node("p","Source before compression, ending at its last gap."),row,
        node("p",found.deleted.length?"Delete "+found.deleted.join(", ")+" and renumber from 0 to recover the target above.":
          "The target is a symmetric semigroup. It maps to itself."));
    }
    for (let i=0;i<=f;i++) {
      const cell=node("button",i);
      cell.type="button";
      cell.disabled=i===0 || i===f;
      cell.setAttribute("aria-label",cell.disabled?i+" fixed":"Swap "+i+" and "+(f-i));
      cell.onclick=()=>{
        const old=chosen.has(i)?i:f-i;
        chosen.delete(old);
        chosen.add(f-old);
        render();
      };
      cells.append(cell);
    }
    render();
  }
  select.onchange=reset;
  reset();
  return panel;
}
function markedPartitions(n) {
  const entries=[];
  function collect(left,parts) {
    if (left===0) {
      let missing=1;
      while (parts.includes(missing)) missing++;
      entries.push({parts,missing,pairs:[]});
    }
    for (let i=parts.at(-1)??1;i<=left;i++) collect(left-i,[...parts,i]);
  }
  collect(n,[]);
  function staircase(parts,d) {
    const rest=parts.slice();
    for (let i=1;i<=d;i++) rest.splice(rest.indexOf(i),1);
    const pad=n+d+1-rest.length;
    const beads=new Set(Array.from({length:n+d+1},(_,j)=>j+(j<pad?0:rest[j-pad])));
    const a=[...beads].filter(x=>x>n).map(x=>x-n), b=[];
    for (let j=1;j<=n;j++) if (!beads.has(n-j)) b.push(j);
    return [a,b];
  }
  const key=([a,b])=>a.join(",")+"|"+b.join(",");
  let previous=new Map();
  for (let d=n;d>=0;d--) {
    const current=new Map();
    for (const entry of entries) {
      if (entry.missing<=d || (entry.missing-d)%2===0) continue;
      let pair=staircase(entry.parts,d);
      while (pair[0].length-pair[1].length>d) pair=staircase(previous.get(key(pair)),d);
      current.set(key(pair),entry.parts);
      entry.pairs[d]=pair;
    }
    previous=current;
  }
  return entries;
}
function mexView() {
  const panel=node("section",null,"chart mex"), tools=node("div",null,"pickers");
  const size=picker(tools,"Sum n",Array.from({length:15},(_,i)=>i),6);
  const part=picker(tools,"Partition",[],0);
  const help=node("p"), marks=node("div",null,"cells"), result=node("div",null,"witness");
  marks.setAttribute("role","group");
  marks.setAttribute("aria-label","Choose a mark j");
  result.setAttribute("aria-live","polite");
  panel.append(node("h3","Turn a marked partition into two colors"),tools,help,marks,result);
  function choose({missing,pairs}) {
    help.textContent="The first missing positive part is "+missing+". "+
      (missing===1?"Only mark 0 is possible.":"Choose a mark j to change the length difference.");
    function render(j) {
      for (const button of marks.children) button.setAttribute("aria-pressed",String(Number(button.textContent)===j));
      const gap=2*j+1-missing, pair=pairs[Math.abs(gap)];
      const [a,b]=gap<0?[pair[1],pair[0]]:pair;
      result.replaceChildren();
      for (const [title,parts] of [["A",a],["B",b]]) {
        const row=node("div",null,"cells color-"+title);
        row.append(node("b",title));
        if (!parts.length) row.append(node("em","Empty"));
        for (const x of parts) row.append(node("span",x));
        result.append(row);
      }
      const singles=[...a,...b].filter(x=>a.includes(x)!==b.includes(x));
      const first=Math.min(...singles);
      result.append(node("output","|A| − |B| = "+a.length+" − "+b.length+" = "+gap),
        node("p",singles.length===0?"Equal colors give a diagonal pair with no signed correction.":
          "The smallest unpaired part is "+first+". "+(a.includes(first)?"Keep this order":"Swap A and B")+
          " to count the pair once. Its sign is "+(singles.length%2?"−1":"+1")+
          " because "+singles.length+(singles.length===1?" size appears":" sizes appear")+" in just one color."));
    }
    marks.replaceChildren();
    for (let j=0;j<missing;j++) {
      const mark=node("button",j);
      mark.type="button";
      mark.onclick=()=>render(j);
      marks.append(mark);
    }
    render(0);
  }
  function reset() {
    const n=Number(size.value), entries=markedPartitions(n);
    part.replaceChildren();
    for (const {parts} of entries) {
      const label=[...new Set(parts)].map(x=>{
        const count=parts.filter(y=>x===y).length;
        return count>2?count+" × "+x:Array(count).fill(x).join(" + ");
      });
      part.append(node("option",label.join(" + ")||"Empty"));
    }
    part.selectedIndex=n===6?entries.findIndex(e=>e.parts.join()==="1,1,2,2"):0;
    part.onchange=()=>choose(entries[part.selectedIndex]);
    choose(entries[part.selectedIndex]);
  }
  size.onchange=reset;
  reset();
  return panel;
}
function showRecord(article,r) {
  const path="/problems/"+r.slug+"/";
  const revision=r.revision || "main";
  const embedded=["round2","round3","round4","26dec2026"].includes(r.collection);
  const note="research.html#"+r.slug;
  const source=embedded ? note+"-" : repo+"/blob/"+revision+path;
  const meta=node("div",r.section,"meta");
  meta.append(...label(r).children);
  article.append(meta,node("h2",r.name),node("h3","Question"),node("p",r.question,"question"),node("h3","Answer"),node("p",r.answer));
  const guides = window.proofGuides?.notes[r.slug] || [];
  for (const key of guides) {
    const name = window.proofGuides.titles[key] || "See the illustrated guide";
    article.append(link(name+" →","explore/"+key+".html"),node("br"));
  }
  if (r.slug==="hexagon-three-pieces") article.append(hexagonView(),pellView());
  if (r.slug==="litt-two-reversals") article.append(leadChart());
  if (r.slug==="two-degree-reversal") article.append(reversalView());
  if (r.slug==="cry-index") article.append(cryView());
  if (r.slug==="almost-symmetric-symmetrization-image") article.append(symmetryView());
  if (r.slug==="mex-color-bijection") article.append(mexView());
  if (r.theorem) {
    const proof=node("div",null,"proof");
    proof.append(node("h3","Final theorem · Lean "+r.version),
      node("code",r.theorem),node("p",r.check),link("Read "+r.source+" ↗",source+r.source));
    if (r.related) {
      const more=node("div",null,"related");
      for(const [name,file,scope] of r.related) {
        const entry=node("div");
        entry.append(node("span",scope),link(name+" ↗",source+file));
        more.append(entry);
      }
      proof.append(more);
    }
    article.append(proof);
  }
  if (r.topics) {
    article.append(node("h3","By question"));
    for(const [title,answer] of r.topics) {
      const d=details(title);
      d.append(node("p",answer));
      article.append(d);
    }
  }
  const links=node("div",null,"links");
  links.append(link("Read full note ↗",embedded ? note : repo+"/tree/"+revision+path));
  if (r.paperVersion) links.append(link("Paper v"+r.paperVersion+" ↗","https://arxiv.org/pdf/"+r.id+"v"+r.paperVersion));
  for (const f of ["proof.pdf","proof.tex","PROOF.md","verify.py","image_test.py"])
    if (r.files.includes(f)) links.append(link(f+" ↗",source+f));
  article.append(links,node("h3",r.theorem?"Lean source":"Verification"));
  if (!r.theorem) article.append(node("p",r.check || (lean(r).length ?
    "Lean files are archived here. They have not been rechecked for this edition. The full note distinguishes formal results from computational evidence." :
    "No Lean verification is recorded for this note. See the full argument for assumptions, checks and remaining questions.")));
  if (r.revision) {
    const record=node("p",null,"number");
    record.append(r.version ? "Lean "+r.version+" · " : "",embedded ? "Checked revision "+revision.slice(0,7) : link("Checked revision "+revision.slice(0,7)+" ↗",repo+"/commit/"+revision));
    article.append(record);
  }
  for (const file of lean(r).sort((a,b)=>Number(b===r.source)-Number(a===r.source))) {
    if (embedded) {
      article.append(link("Read "+file+" ↗",source+file),node("br"));
      continue;
    }
    const d=details(file);
    d.append(link("Open on GitHub ↗",source+file));
    d.addEventListener("toggle",async()=>{
      if (!d.open || d.querySelector("pre")) return;
      const pre=node("pre","Loading source…");
      d.append(pre);
      try {
        const res=await fetch("https://raw.githubusercontent.com/Matthew-Eucaristo/math-problems/"+revision+path+file);
        if(!res.ok) throw new Error(res.status);
        pre.textContent=await res.text();
      } catch (err) { pre.textContent="Source unavailable here. Open on GitHub. ("+err.message+")"; }
    });
    article.append(d);
  }
  const files=details("All proof and code files ("+r.files.length+")");
  r.files.forEach(f=>files.append(link(f+" ↗",source+f)));
  const paper=node("section",null,"paper");
  const abstract=details("Paper abstract");
  abstract.append(node("p",r.abstract));
  paper.append(node("h3","Source paper · "+displayDate(r.date)),
    node("strong",r.title.replace(/\$/g,"").replace("\\mathcal{P}","𝒫").replace("\\sqrt{m}","√m")),
    node("p",r.authors.join(", ")),link("arXiv:"+r.id,"https://arxiv.org/abs/"+r.id)," · ",
    link(doi(r),"https://doi.org/"+doi(r)));
  if (r.abstract) paper.append(abstract);
  article.append(files,paper);
}
function route() {
  const slug=location.hash.slice(1);
  const record=records.find(r=>r.slug===slug);
  if(!slug) { modal.close(); return; }
  const article=el("article");
  article.replaceChildren();
  if(record) showRecord(article,record);
  else if(slug==="about") {
    article.append(node("h2","About this index"),
      node("p","I’m Matthew Eucaristo. I collect my work on questions in mathematics here, alongside formalizations of existing results. The names under each note identify the source paper’s authors. Dates refer to the first arXiv submission."),
      node("h3","Reading the labels"),
      node("p","Proof and counterexample describe the argument in the linked note. Partial means that some of the source question remains. Conditional marks a result that relies on specified assumptions. Formalization revisits a known theorem."),
      node("p","The Lean verified count includes each paper once, even when it has several verified answers. Each entry names the target, final theorem, Lean version and source revision. The audit allows only the standard axioms of propositional extensionality, classical choice and quotient soundness. Related claims in the same note may have a different scope."),
      node("p","Lean lemmas marks intermediate results. All Lean checks includes both categories. Lean files indicates that source is available. Kernel verification applies to the formal statement. It does not establish priority, peer review or the correspondence with a paper’s wording."),
      node("p","Search includes the authors, title, abstract, DOI, arXiv ID, date, question, answer and file names. The DOI is the preprint DOI."),
      link("arXiv descriptive metadata · CC0 ↗","https://info.arxiv.org/help/api/tou.html"));
  } else article.append(node("h2","Note not found"),node("p","Return to the index to search all notes."));
  article.querySelector("h2").id="heading";
  el("#copy").textContent="Copy link";
  if (!modal.open) modal.showModal();
  modal.scrollTop=0;
}
function closeNote() {
  if(history.state?.fromIndex) history.back();
  else { history.replaceState(null,"",location.pathname+location.search); route(); }
}
el("#close").onclick=closeNote;
modal.oncancel=e=>{e.preventDefault();closeNote();};
modal.onclick=e=>{
  const b=modal.getBoundingClientRect();
  if(e.target===modal && (e.clientX<b.left || e.clientX>b.right || e.clientY<b.top || e.clientY>b.bottom)) closeNote();
};
el("#copy").onclick=async()=>{
  try { await navigator.clipboard.writeText(location.href); el("#copy").textContent="Copied"; }
  catch { el("#copy").textContent="Copy the address bar"; }
};
function openNote(hash) {
  history.pushState({fromIndex:true},"",hash);
  route();
}
el("#about").onclick=()=>openNote("#about");
document.addEventListener("click",e=>{
  const a=e.target.closest('a[href^="#"]');
  if(a && !e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey) {e.preventDefault();openNote(a.hash);}
});
document.addEventListener("keydown",e=>{
  if(e.key==="/" && !modal.open && document.activeElement!==search) {e.preventDefault();search.focus();}
});
window.addEventListener("hashchange",route);
el("form").onsubmit=e=>e.preventDefault();
function setup(data,catalog) {
  showPicks();
  notesButton.querySelector("span").textContent=data.length;
  if(catalog) displayEntries=loadEntries(...catalog);
  else {
    onNotes=true;
    entriesButton.disabled=true;
  }
  entriesButton.onclick=()=>{onNotes=false;update()};
  notesButton.onclick=()=>{onNotes=true;update()};
  records=data;
  el("#verified-count").textContent=records.filter(r=>r.theorem).length;
  el("#new-count").textContent=records.filter(newlyCovered).length;
  for(const r of data) r.text=clean([...Object.values(r),doi(r)].join(" "));
  search.oninput=sort.onchange=update;
  options.forEach(b=>b.onclick=()=>{filter=b.dataset.filter;update();});
  el("#clear").onclick=()=>{category=filter="All";search.value="";sort.value="desc";update();};
  update();
  route();
}
async function readData(path) {
  const response=await fetch(path);
  if(!response.ok) throw new Error(path+" "+response.status);
  return response.json();
}
Promise.all([readData("records.json"),
  Promise.all([readData("questions.json"),readData("series-index.json")]).catch(()=>null)
]).then(([data,catalog])=>setup(data,catalog)).catch(err=>{
  el("#count").textContent="Archive unavailable";
  el("#results").append(link("Open the offline reader ↗","research.html"));
  console.error(err);
});
