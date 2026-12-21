const { Plugin, ItemView, Notice, SuggestModal, addIcon, setIcon, getIcon } = require("obsidian");
const HOME_ICON="vestigium-mark";
const HOME_SVG="<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 100 100\"><path fill=\"currentColor\" d=\"M66.83,58.74 L65.42,58.15 L63.43,58.03 L61.08,59.32 L59.91,61.20 L59.91,64.13 L60.50,65.19 L60.50,65.89 L58.39,68.47 L58.39,68.94 L57.80,69.29 L57.10,70.58 L56.74,70.82 L54.28,70.82 L53.11,71.41 L51.58,73.05 L51.00,74.69 L51.00,76.33 L51.23,76.33 L51.82,78.09 L53.58,79.62 L57.10,79.85 L58.86,78.91 L60.03,77.15 L60.38,75.63 L60.03,73.52 L59.44,72.46 L60.03,71.41 L60.38,71.29 L63.08,67.42 L63.43,67.18 L63.78,67.42 L63.90,67.18 L64.02,67.42 L66.60,66.83 L68.00,65.66 L68.94,63.90 L68.94,61.32 L68.36,60.62 L68.36,60.15 Z M33.17,56.28 L31.64,58.50 L31.64,59.44 L31.41,59.44 L31.64,61.32 L32.58,62.96 L34.11,64.13 L34.93,64.49 L37.04,64.49 L39.97,68.94 L40.32,69.06 L40.56,70.47 L39.74,71.99 L39.74,73.75 L39.97,73.75 L39.97,74.57 L40.32,74.69 L40.68,75.75 L41.50,76.57 L43.61,77.51 L45.13,77.51 L46.77,76.92 L47.13,76.33 L48.18,75.75 L49.00,73.63 L49.00,71.99 L48.77,71.05 L48.18,70.47 L48.18,69.29 L51.58,64.49 L53.81,64.49 L54.75,64.13 L56.16,62.96 L57.10,61.44 L57.10,58.39 L56.39,57.21 L54.63,55.69 L53.34,55.34 L51.58,55.34 L49.71,56.28 L48.65,57.45 L48.06,58.86 L48.06,61.20 L48.89,62.49 L48.89,63.31 L48.53,63.43 L45.48,68.12 L43.26,68.24 L39.85,63.31 L39.85,62.49 L40.44,61.79 L40.79,60.62 L40.79,59.21 L39.85,57.10 L38.09,55.69 L36.80,55.34 L34.69,55.45 L34.93,55.57 Z M28.48,44.78 L26.72,45.60 L25.78,46.54 L25.19,47.60 L24.96,50.06 L25.43,51.58 L26.72,53.11 L28.95,54.05 L30.24,54.05 L32.46,53.11 L33.64,51.70 L34.22,50.18 L34.22,48.53 L33.29,46.54 L32.35,45.60 L30.35,44.78 Z M57.21,44.43 L55.45,45.60 L54.28,47.36 L54.28,50.53 L56.04,52.87 L56.63,52.87 L57.45,53.46 L60.03,53.46 L62.02,52.29 L62.73,51.35 L62.73,50.88 L63.31,50.18 L63.31,47.83 L62.73,46.54 L61.20,45.02 L60.03,44.43 Z M80.20,35.51 L79.15,35.51 L79.03,35.28 L77.74,35.28 L75.86,36.10 L74.69,37.27 L74.10,38.45 L74.10,41.38 L74.69,42.32 L74.69,43.14 L72.93,45.84 L72.34,46.19 L70.94,48.30 L68.36,48.30 L66.48,49.47 L65.78,50.29 L65.89,50.53 L65.19,51.58 L65.19,54.05 L66.13,55.81 L67.07,56.74 L68.47,57.33 L71.17,57.33 L72.81,56.39 L73.99,54.98 L74.34,53.58 L74.34,51.82 L73.75,50.06 L76.68,45.60 L77.74,44.55 L80.32,44.31 L82.31,42.79 L83.14,41.03 L83.14,38.80 L82.31,37.16 Z M30.24,29.65 L29.06,30.71 L28.48,31.64 L28.36,32.58 L28.12,32.58 L28.12,34.46 L28.71,35.98 L29.53,36.69 L29.65,37.16 L30.59,37.74 L32.35,38.33 L33.64,38.09 L36.69,42.67 L36.69,43.49 L35.87,45.13 L35.87,46.89 L36.45,48.42 L37.63,49.59 L39.15,50.18 L39.38,50.53 L41.61,50.53 L42.55,50.18 L43.72,49.35 L44.90,47.60 L45.13,46.66 L44.90,44.19 L43.96,42.67 L42.08,41.50 L40.91,41.14 L39.15,41.38 L36.34,37.16 L36.34,36.34 L37.16,35.28 L37.39,33.75 L37.16,32.00 L35.98,30.24 L34.69,29.30 L33.52,28.95 L31.88,28.95 Z M83.02,25.19 L82.08,25.66 L81.96,26.01 L81.49,26.01 L80.67,26.95 L79.73,28.95 L79.73,30.59 L80.32,32.00 L81.85,33.64 L82.90,33.87 L83.02,34.22 L85.83,34.22 L86.07,33.87 L87.01,33.64 L88.53,31.88 L88.88,30.94 L88.88,28.36 L87.94,26.60 L87.36,26.01 L86.89,26.01 L86.77,25.66 L85.48,25.19 Z M73.63,22.14 L71.41,21.91 L68.71,23.32 L67.54,25.43 L67.54,27.66 L68.24,29.18 L67.89,30.59 L65.42,33.75 L64.37,33.52 L62.02,33.75 L59.91,35.51 L59.32,36.69 L59.32,39.50 L60.15,41.03 L61.44,42.20 L62.96,42.79 L64.60,42.79 L66.25,42.20 L66.95,41.61 L68.36,39.50 L68.36,36.69 L67.77,35.98 L67.77,35.16 L69.53,33.05 L70.58,31.17 L73.87,30.94 L75.75,29.42 L76.68,27.66 L76.68,25.43 L75.75,23.67 Z M13.93,21.56 L12.41,22.49 L11.23,24.14 L11.00,27.07 L11.59,28.59 L13.58,30.24 L16.40,30.71 L19.21,35.75 L19.21,36.92 L18.39,38.45 L18.39,40.44 L19.21,42.32 L20.38,43.37 L21.67,43.96 L24.14,43.96 L25.54,43.37 L26.48,42.55 L27.42,41.03 L27.42,39.97 L27.66,39.85 L27.42,37.86 L25.54,35.51 L25.08,35.51 L24.37,34.93 L22.49,34.93 L22.03,34.46 L19.33,29.18 L20.27,26.72 L20.27,25.43 L19.68,23.67 L17.92,21.91 L15.93,21.32 Z M23.67,20.97 L22.49,22.73 L22.26,25.08 L22.85,26.72 L23.90,28.01 L25.43,28.83 L27.42,29.06 L29.18,28.59 L29.30,28.24 L30.35,27.66 L31.53,25.31 L31.53,23.32 L31.29,23.32 L30.71,21.56 L28.36,20.03 L25.43,20.03 Z\"/></svg>";
const VIEW = "vestigium-universe-view";
// Each vault ships the same plugin; only vault.json (next to this file) differs.
// A vault holds one galaxy. Regions inside it are its top-level folders (or the
// "sections" rules in vault.json). The shared registry lists every vault so notes
// can be sent between them.
const DEFAULT_CONFIG={
  name:"Vestigium",title:"VESTIGIUM",tagline:"",color:[255,192,112],radius:420,
  icon:"vestigium-mark",eventsFile:"07_HISTORIA/AGENT_RUNS/universe-events.jsonl",
  inbox:"90_INBOX",noteClass:"",noteClassPrefix:"",logo:"",logoStroke:2.2,
  registry:"../vaults.json",
  sections:[],spaces:[],hide:[]
};
let CFG=DEFAULT_CONFIG,EVENT_FILE=CFG.eventsFile,REALMS=[],SPACES=[],SECTION_RULES=[],HIDE=[];
function applyConfig(cfg){
  CFG={...DEFAULT_CONFIG,...(cfg||{})};EVENT_FILE=CFG.eventsFile;
  REALMS=[{name:CFG.name,color:CFG.color,center:[0,0,0],radius:CFG.radius,helix:[0,0,0]}];
  SPACES=(CFG.spaces||[]).map(([n,re])=>[n,new RegExp(re,"i")]);
  SECTION_RULES=(CFG.sections||[]).map(([n,re])=>[n,new RegExp(re,"i")]);
  HIDE=(CFG.hide||[]).map(re=>new RegExp(re,"i"));
}
applyConfig(DEFAULT_CONFIG);
const TAU=Math.PI*2;
function hash(s){let h=2166136261;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619);}return h>>>0;}
function random(s){let x=hash(s);return()=>{x=(Math.imul(x,1664525)+1013904223)>>>0;return x/4294967296;};}
function realmFor(p){return HIDE.some(r=>r.test(p))?null:0;}
function prettyFolder(f){
  const s=f.replace(/^\d+[_ -]*/,"").replace(/[_-]+/g," ").trim()||f;
  return s===s.toUpperCase()?s.charAt(0)+s.slice(1).toLowerCase():s;
}
function sectionOf(path){
  const p=path.replaceAll("\\","/");
  for(const [name,re] of SECTION_RULES)if(re.test(p))return name;
  const parts=p.split("/");return parts.length>1?prettyFolder(parts[0]):"Core";
}
function rgba(rgb,a){return ["rgba(",rgb.join(","),",",a.toFixed(3),")"].join("");}
class UniverseView extends ItemView {
  getViewType(){return VIEW;}
  getDisplayText(){return CFG.name;}
  getIcon(){return CFG.icon||HOME_ICON;}
  async onOpen(){
    this.nodes=[];this.byId=new Map();this.links=[];this.events=[];
    this.mode="logo";this.motion=true;this.swing=0;this.bob=0;this.dustOn=true;this.linksOn=false;
    this.selected=null;this.selectedRealm=null;this.hover=null;this.filter="all";this.time=0;this.last=null;
    this.target=[0,0,0];this.distance=this.home();this.yaw=.08;this.pitch=.66;
    this.root=this.containerEl.children[1];this.root.empty();this.root.addClass("vestigium-universe");
    this.canvas=this.root.createEl("canvas",{cls:"vu-canvas",attr:{tabindex:"0","aria-label":"3D knowledge universe. Drag to orbit, shift-drag to pan, scroll to zoom."}});
    this.ctx=this.canvas.getContext("2d");
    const header=this.root.createDiv({cls:"vu-header"});
    const brand=header.createDiv({cls:"vu-brand"});
    setIcon(brand.createDiv({cls:"vu-mark"}),CFG.icon||HOME_ICON);
    const title=brand.createDiv();
    title.createEl("strong",{text:CFG.title||CFG.name});
    if(CFG.tagline)title.createDiv({cls:"vu-eyebrow",text:CFG.tagline});
    this.root.style.setProperty("--vu-gold","rgb("+CFG.color.join(",")+")");
    this.root.style.setProperty("--vu-accent-rgb",CFG.color.join(","));
    const tools=header.createDiv({cls:"vu-tools"});
    const btn=(parent,label,fn)=>{const b=parent.createEl("button",{text:label});b.onclick=fn;return b;};
    btn(tools,"Overview",()=>this.reset());
    this.modeButton=btn(tools,"Galaxy view",()=>this.changeMode());
    this.motionButton=btn(tools,"Motion on",()=>{this.motion=!this.motion;this.motionButton.textContent=this.motion?"Motion on":"Motion off";});
    this.linkButton=btn(tools,"Links off",()=>{this.linksOn=!this.linksOn;this.linkButton.textContent=this.linksOn?"Links on":"Links off";});
    this.dustButton=btn(tools,"Dust on",()=>{this.dustOn=!this.dustOn;this.dustButton.textContent=this.dustOn?"Dust on":"Dust off";});
    btn(tools,"Activity",()=>this.showActivity());
    btn(tools,"Vaults",()=>this.showVaults());
    btn(tools,"Inspector",()=>this.panel.toggleClass("is-hidden",!this.panel.hasClass("is-hidden")));
    const search=this.root.createDiv({cls:"vu-search"});
    this.input=search.createEl("input",{attr:{placeholder:"Find a note…","aria-label":"Find a note"}});
    this.results=search.createDiv({cls:"vu-results"});
    this.input.oninput=()=>this.search();
    this.input.onkeydown=e=>{if(e.key==="Escape"){this.results.empty();this.input.blur();}};
    this.panel=this.root.createDiv({cls:"vu-panel"});
    this.nav=this.root.createDiv({cls:"vu-nav"});
    const navHead=this.nav.createDiv({cls:"vu-eyebrow",text:"REGIONS OF "+CFG.name.toUpperCase()});
    this.tabs=this.nav.createDiv({cls:"vu-tabs"});
    this.tabButtons=new Map();
    const tab=(id,label,color)=>{
      const b=btn(this.tabs,label,()=>this.selectTab(id));this.tabButtons.set(id,b);
      if(color){b.addClass("vu-region-tab");b.style.setProperty("--realm-color","rgb("+color.join(",")+")");}
    };
    this.tab=tab;this.btn=btn;
    this.renderTabs([]);
    this.sections=this.root.createDiv({cls:"vu-sections"});
    this.legend=this.root.createDiv({cls:"vu-legend",text:"Drag orbit  ·  Shift-drag pan  ·  Scroll zoom  ·  Double-click focus"});
    this.bind();this.makeAtmosphere();this.size();
    this.resize=new ResizeObserver(()=>this.size());this.resize.observe(this.root);
    const frame=t=>{
      this.frame=requestAnimationFrame(frame);
      try{this.draw(t);}catch(e){console.error("VESTIGIUM Universe",e);cancelAnimationFrame(this.frame);}
    };
    this.frame=requestAnimationFrame(frame);
    this.describe(null);
    try{await this.buildLogo();}catch(e){console.warn("VESTIGIUM logo",e);}
    if(!this.logo){this.mode="orbit";this.modeButton.textContent="Helix view";}
    this.reset();
    try{await this.rebuild();}catch(e){
      console.error("VESTIGIUM atlas index",e);
      this.panel.empty();this.panel.createEl("p",{text:"Index error: "+e.message});
    }
    await this.readEvents();this.updateTabs();
    this.registerEvent(this.app.vault.on("create",()=>this.queueRebuild()));
    this.registerEvent(this.app.vault.on("delete",()=>this.queueRebuild()));
    this.registerEvent(this.app.vault.on("rename",()=>this.queueRebuild()));
    this.registerEvent(this.app.metadataCache.on("changed",()=>this.queueRebuild()));
    this.registerEvent(this.app.workspace.on("vestigium:message",e=>this.addEvent(e)));
    this.poll=setInterval(()=>this.readEvents(),2000);
  }
  async onClose(){
    cancelAnimationFrame(this.frame);clearInterval(this.poll);clearTimeout(this.timer);
    if(this.resize)this.resize.disconnect();
  }
  queueRebuild(){clearTimeout(this.timer);this.timer=setTimeout(()=>this.rebuild(),600);}
  async rebuild(){
    const old=this.selected?.id;
    if(!this.catalogLoaded){
      this.catalogLoaded=true;
      try{
        const p=this.app.vault.configDir+"/plugins/vestigium-universe/catalog.json";
        if(await this.app.vault.adapter.exists(p))this.catalog=JSON.parse(await this.app.vault.adapter.read(p));
      }catch(e){console.warn("VESTIGIUM catalog",e);}
    }
    const files=this.app.vault.getFiles();
    const rows=files.map(f=>({id:f.path,name:f.basename,path:f.path,galaxy:realmFor(f.path),file:f}));
    rows.push(...(this.catalog||[]));
    this.nodes=rows.filter(n=>Number.isInteger(n.galaxy)&&REALMS[n.galaxy]).map(row=>{
      const r=random(row.id),folder=row.path.replaceAll("\\","/").split("/").slice(0,-1).join("/");
      const g=random(folder||String(row.galaxy));
      const radius=REALMS[row.galaxy].radius*(.10+.86*Math.pow(r(),.78));
      const arm=r()<.72?Math.floor(g()*3):Math.floor(r()*3);
      return {...row, radius:Math.max(8,radius),angle:arm*TAU/3+radius/REALMS[row.galaxy].radius*4.9+(r()-.5)*.62,
        height:(r()-.5)*REALMS[row.galaxy].radius*.19,seed:r(),size:.75+r()*.95,lp:this.logoPoint(r,g)};
    });
    this.byId=new Map(this.nodes.map(n=>[n.id,n]));
    this.density=Math.min(1,Math.max(.38,Math.sqrt(900/Math.max(1,this.nodes.length))));this.selected=this.byId.get(old)||null;
    this.links=[];
    for(const f of files){
      const cache=this.app.metadataCache.getFileCache(f);
      for(const l of [...(cache?.links||[]),...(cache?.embeds||[])]){
        const dest=l.link&&this.app.metadataCache.getFirstLinkpathDest(l.link,f.path);
        if(dest&&this.byId.has(dest.path)&&dest.path!==f.path)this.links.push([f.path,dest.path]);
      }
    }
    this.renderTabs([...new Set(this.nodes.map(n=>this.sectionFor(n)))]);
    this.describe(this.selected);this.renderSections();
  }
  home(){return Math.round(REALMS[0].radius*(this.portrait&&this.w?(this.portrait()?3.6:3.2):3.2));}
  renderTabs(sections){
    const key=sections.join("|");if(this.tabKey===key)return;this.tabKey=key;
    this.tabs.empty();this.tabButtons=new Map();
    this.tab("all","Overview");
    const order=s=>{const p=this.nodes.find(n=>this.sectionFor(n)===s)?.path||s;return p;};
    for(const s of sections.slice().sort((a,b)=>order(a).localeCompare(order(b))))this.tab("section:"+s,s,REALMS[0].color);
    if(SPACES.length){
      this.spaceSelect=this.tabs.createEl("select",{attr:{"aria-label":"Core spaces"}});
      this.spaceSelect.createEl("option",{text:"Core spaces",attr:{value:""}});
      SPACES.forEach(([name],i)=>this.spaceSelect.createEl("option",{text:name,attr:{value:"space:"+i}}));
      this.spaceSelect.onchange=()=>{if(this.spaceSelect.value)this.selectTab(this.spaceSelect.value);};
    }else this.spaceSelect=null;
    this.updateTabs();
  }
  center(i){return this.mode==="helix"?REALMS[i].helix:REALMS[i].center;}
  // The vault's own logo, extruded into a 3D slab. Its pixels come from the
  // ribbon icon (vault.json "logo", else "icon"), drawn onto a small canvas.
  async buildLogo(){
    this.logo=null;this.logoDust=[];
    const name=CFG.logo||CFG.icon||HOME_ICON,S=180;
    let svg;
    if(name===HOME_ICON)svg=HOME_SVG;
    else{
      const el=getIcon&&getIcon(name);if(!el)return;
      el.setAttribute("stroke-width",String(CFG.logoStroke||2.2));
      svg=new XMLSerializer().serializeToString(el);
    }
    if(!/xmlns=/.test(svg))svg=svg.replace("<svg","<svg xmlns=\"http://www.w3.org/2000/svg\"");
    svg=svg.replace(/currentColor/g,"#ffffff").replace(/<svg([^>]*)>/,(m,a)=>"<svg"+a.replace(/\s(width|height)="[^"]*"/g,"")+" width=\""+S+"\" height=\""+S+"\">");
    const img=new Image();
    await new Promise((ok,fail)=>{img.onload=ok;img.onerror=()=>fail(new Error("logo image"));img.src="data:image/svg+xml;charset=utf-8,"+encodeURIComponent(svg);});
    const cv=document.createElement("canvas");cv.width=cv.height=S;
    const x=cv.getContext("2d");x.drawImage(img,0,0,S,S);
    const d=x.getImageData(0,0,S,S).data,inside=(i,j)=>i>=0&&j>=0&&i<S&&j<S&&d[(j*S+i)*4+3]>110;
    const fill=[],edge=[];let lo=[S,S],hi=[0,0];
    for(let i=0;i<S;i++)for(let j=0;j<S;j++){
      if(!inside(i,j))continue;
      fill.push([i,j]);lo=[Math.min(lo[0],i),Math.min(lo[1],j)];hi=[Math.max(hi[0],i),Math.max(hi[1],j)];
      if(!inside(i-1,j)||!inside(i+1,j)||!inside(i,j-1)||!inside(i,j+1))edge.push([i,j]);
    }
    if(fill.length<40)return;
    const R=REALMS[0].radius,k=R*1.9/Math.max(hi[0]-lo[0]+1,hi[1]-lo[1]+1),cx=(lo[0]+hi[0]+1)/2,cy=(lo[1]+hi[1]+1)/2;
    const depth=R*.13,world=(px,r)=>[(px[0]+r()-cx)*k,-(px[1]+r()-cy)*k];
    this.logo={fill,edge,k,depth,world};
    const r=random(CFG.name+" logo");
    for(let n=0;n<9000;n++){
      const u=r();let px,z,bin;
      if(u<.44){px=fill[Math.floor(r()*fill.length)];const front=r()<.55;z=front?depth:-depth;bin=front?2:0;}
      else if(u<.66){px=edge[Math.floor(r()*edge.length)];const front=r()<.6;z=front?depth:-depth;bin=front?2:1;}
      else if(u<.84){px=edge[Math.floor(r()*edge.length)];z=(r()*2-1)*depth;bin=1;}
      else{px=fill[Math.floor(r()*fill.length)];z=(r()*2-1)*depth*.9;bin=0;}
      const [a,b]=world(px,r);this.logoDust.push({galaxy:0,lp:[a,b,z],bin});
    }
  }
  logoPoint(r,g){
    const L=this.logo;if(!L)return null;
    const N=L.fill.length;
    // Notes in the same folder cluster: columns of the logo, ordered left to right.
    const i=r()<.72?Math.floor(g()*N+(r()-.5)*N*.16):Math.floor(r()*N);
    const [a,b]=L.world(L.fill[Math.min(N-1,Math.max(0,i))],r);
    return [a,b,(r()*2-1)*L.depth*.82];
  }
  position(n){
    if(this.mode==="logo"&&n.lp)return n.lp;
    const c=this.center(n.galaxy),r=REALMS[n.galaxy].radius;
    if(this.mode==="helix"){
      const v=n.seed*2-1,a=n.angle+v*3.5+this.time*.000018;
      const width=r*.64*Math.sqrt(Math.max(.03,1-v*v))*(.25+.75*n.radius/r);
      return [c[0]+Math.cos(a)*width,c[1]+v*r*.66+n.height*.2,c[2]+Math.sin(a)*width*.8];
    }
    const a=n.angle+this.time*.000018;
    return [c[0]+Math.cos(a)*n.radius,c[1]+n.height,c[2]+Math.sin(a)*n.radius*.76];
  }
  size(){
    const r=this.root.getBoundingClientRect();this.w=r.width;this.h=r.height;
    if(!this.initialSize&&this.w&&this.h){this.initialSize=true;this.distance=this.home();}
    this.dpr=Math.min(devicePixelRatio||1,2);
    this.canvas.width=Math.max(1,Math.round(r.width*this.dpr));
    this.canvas.height=Math.max(1,Math.round(r.height*this.dpr));
  }
  portrait(){return this.mode==="orbit"&&this.h>this.w*1.24;}
  view(){
    // In logo view the camera sways around the logo so it reads as a 3D object.
    return this.mode==="logo"?[this.yaw+this.swing,this.pitch+this.bob]:[this.yaw,this.pitch];
  }
  focal(){
    if(this.mode==="helix")return Math.min(this.w*.95,this.h*.72)*1.34;
    return (this.portrait()?Math.min(this.h/1.38,this.w):Math.min(this.w/1.38,this.h))*1.34;
  }
  project(p){
    const x=p[0]-this.target[0],y=p[1]-this.target[1],z=p[2]-this.target[2];
    const [yaw,pitch]=this.view();
    if(!this.cam||this.cam.yaw!==yaw||this.cam.pitch!==pitch)
      this.cam={yaw,pitch,cy:Math.cos(yaw),sy:Math.sin(yaw),cp:Math.cos(pitch),sp:Math.sin(pitch)};
    const {cy,sy,cp,sp}=this.cam;
    const xx=cy*x-sy*z,zz=sy*x+cy*z,yy=cp*y-sp*zz,depth=sp*y+cp*zz;
    const d=this.distance-depth;if(d<Math.max(8,this.distance*.025))return null;
    const f=this.focal()/d;
    return this.portrait()
      ?{x:this.w/2+yy*f,y:this.h/2+xx*f,d,scale:f}
      :{x:this.w/2+xx*f,y:this.h/2-yy*f,d,scale:f};
  }
  glow(c,x,y,r,col,alpha){
    if(!Number.isFinite(r)||r<=0)return;
    const g=c.createRadialGradient(x,y,0,x,y,r);
    g.addColorStop(0,rgba(col,alpha));
    g.addColorStop(.16,rgba(col,alpha*.65));
    g.addColorStop(.42,rgba(col,alpha*.22));
    g.addColorStop(.72,rgba(col,alpha*.05));
    g.addColorStop(1,rgba(col,0));
    c.fillStyle=g;c.beginPath();c.arc(x,y,r,0,TAU);c.fill();
  }
  makeAtmosphere(){
    const r=random(CFG.name+" atmosphere");this.dust=[];this.stars=[];
    for(let i=0;i<REALMS.length;i++){
      for(let j=0;j<7200;j++){
        const rad=Math.pow(r(),.68)*REALMS[i].radius, arm=Math.floor(r()*3);
        const spread=(r()+r()+r()-1.5)*(.25+rad/REALMS[i].radius*.48);
        this.dust.push({galaxy:i,radius:rad,angle:arm*TAU/3+rad/REALMS[i].radius*4.9+spread,
          height:(r()+r()-1)*REALMS[i].radius*.13,seed:r(),bin:Math.floor(r()*3)});
      }
    }
    for(let i=0;i<500;i++)this.stars.push({x:r(),y:r(),a:.12+r()*.4,s:.45+r()*1.05,phase:r()*TAU});
    this.outerDust=[];
    for(let i=0;i<5200;i++){
      const rad=Math.pow(r(),.66)*1100,angle=Math.floor(r()*4)*TAU/4+rad/1100*4.2+(r()+r()-1)*.48;
      this.outerDust.push({x:Math.cos(angle)*rad,y:(r()+r()-1)*100,z:Math.sin(angle)*rad*.8});
    }
  }
  reset(){
    this.filter="all";this.selected=null;this.selectedRealm=null;this.hover=null;
    this.section=null;
    this.moveTo([0,0,0],this.mode==="orbit"?this.home():Math.round(REALMS[0].radius*3.2),this.mode==="logo"?0:.08,this.mode==="orbit"?.66:this.mode==="logo"?.1:.18);
    this.updateTabs();this.renderSections();this.describe(null);
  }
  moveTo(target,distance,yaw=this.yaw,pitch=this.pitch){this.goal={target:target.slice(),distance,yaw,pitch};}
  changeMode(){
    const order=this.logo?["logo","orbit","helix"]:["orbit","helix"];
    this.mode=order[(order.indexOf(this.mode)+1)%order.length];
    const next=order[(order.indexOf(this.mode)+1)%order.length];
    this.modeButton.textContent={logo:"Logo view",orbit:"Galaxy view",helix:"Helix view"}[next];
    this.reset();
  }
  inFilter(n){
    if(this.filter==="all")return true;
    if(this.filter.startsWith("section:"))return this.sectionFor(n)===this.filter.slice(8);
    if(this.filter.startsWith("realm:")){
      return n.galaxy===Number(this.filter.split(":")[1])&&(!this.section||this.section===this.sectionFor(n));
    }
    const s=SPACES[Number(this.filter.split(":")[1])];return !!s&&s[1].test(n.path);
  }
  sectionFor(n){return n.section||(n.section=sectionOf(n.path));}
  selectTab(id){
    if(id==="all"){this.reset();return;}
    this.filter=id;this.section=null;this.selected=null;this.selectedRealm=null;
    if(id.startsWith("realm:")){
      const i=Number(id.split(":")[1]);this.moveTo(this.center(i),REALMS[i].radius*3.5);
    }else this.fit(this.nodes.filter(n=>this.inFilter(n)));
    this.updateTabs();this.renderSections();this.describe(null);
  }
  fit(nodes){
    if(!nodes.length)return;
    const pts=nodes.map(n=>this.position(n)),lo=[Infinity,Infinity,Infinity],hi=[-Infinity,-Infinity,-Infinity];
    for(const p of pts)for(let i=0;i<3;i++){lo[i]=Math.min(lo[i],p[i]);hi[i]=Math.max(hi[i],p[i]);}
    const center=lo.map((v,i)=>(v+hi[i])/2);
    let radius=0;for(const p of pts)radius=Math.max(radius,Math.hypot(...p.map((v,i)=>v-center[i])));
    this.moveTo(center,Math.max(220,radius*3.5));
  }
  updateTabs(){
    for(const [id,b] of this.tabButtons){
      const active=id===this.filter;b.toggleClass("is-active",active);b.setAttribute("aria-pressed",String(active));
    }
    if(this.spaceSelect)this.spaceSelect.value=this.filter.startsWith("space:")?this.filter:"";
  }
  renderSections(){
    this.sections.empty();
    if(!this.filter.startsWith("realm:"))return;
    const i=Number(this.filter.split(":")[1]);
    const groups=[...new Set(this.nodes.filter(n=>n.galaxy===i).map(n=>this.sectionFor(n)))].sort((a,b)=>{const rank=x=>x==="Workshop"?0:x==="Reference"?1:2;return rank(a)-rank(b)||a.localeCompare(b);});
    for(const s of [null,...groups]){
      const b=this.sections.createEl("button",{text:s||"All sections"});
      b.toggleClass("is-active",this.section===s||(!this.section&&s===null));
      b.onclick=()=>{this.section=s;this.selected=null;this.selectedRealm=null;this.renderSections();this.describe(null);
        if(s)this.fit(this.nodes.filter(n=>this.inFilter(n)));
        else this.moveTo(this.center(i),REALMS[i].radius*3.5);};
    }
  }
  draw(t){
    if(!this.w||!this.h||!this.ctx)return;
    if(this.last!==null&&t-this.last<32)return;
    const dt=this.last===null?0:Math.min(100,t-this.last);this.last=t;
    if(this.motion)this.time+=dt;
    this.swing=Math.sin(this.time*.00021)*.62;this.bob=Math.sin(this.time*.00013)*.09;
    if(this.goal){
      const g=this.goal,k=1-Math.exp(-dt/140);
      this.target=this.target.map((v,i)=>v+(g.target[i]-v)*k);
      this.distance+=(g.distance-this.distance)*k;
      this.yaw+=(g.yaw-this.yaw)*k;this.pitch+=(g.pitch-this.pitch)*k;
      if(Math.abs(this.distance-g.distance)<.1&&Math.hypot(...this.target.map((v,i)=>v-g.target[i]))<.1&&
        Math.abs(this.yaw-g.yaw)+Math.abs(this.pitch-g.pitch)<.001)this.goal=null;
    }
    const c=this.ctx,w=this.w,h=this.h;
    c.setTransform(this.dpr,0,0,this.dpr,0,0);
    c.fillStyle="#000000";c.fillRect(0,0,w,h);
    for(const s of this.stars){
      c.fillStyle="rgba(185,208,238,"+(s.a*(.76+.24*Math.sin(s.phase+this.time*.0008))).toFixed(2)+")";
      c.fillRect(s.x*w,s.y*h,s.s,s.s);
    }
    if(this.dustOn){
      if(this.mode==="orbit"&&(this.filter==="all"||this.filter.startsWith("section:"))){
        c.fillStyle="rgba(145,172,206,.20)";c.beginPath();
        for(const n of this.outerDust){
          const p=this.project([n.x,n.y,n.z]);
          if(p&&p.x>0&&p.x<w&&p.y>0&&p.y<h)c.rect(p.x,p.y,.9,.9);
        }
        c.fill();
      }
      // Soft light behind each region gives the fine points a shared atmosphere.
      c.globalCompositeOperation="lighter";
      for(let i=0;i<REALMS.length;i++){
        if(this.filter.startsWith("realm:")&&Number(this.filter.split(":")[1])!==i)continue;
        const p=this.project(this.center(i));if(!p)continue;
        const s=Math.min(Math.max(w,h)*2,REALMS[i].radius*p.scale*2.1);
        this.glow(c,p.x,p.y,s/2,REALMS[i].color,.22);
      }
      c.globalAlpha=1;c.globalCompositeOperation="source-over";
      this.drawFilaments(c);
      const bins=Array.from({length:REALMS.length*3},()=>[]);
      for(const n of this.mode==="logo"?this.logoDust:this.dust){
        if(this.filter.startsWith("realm:")&&Number(this.filter.split(":")[1])!==n.galaxy)continue;
        const p=this.project(this.position(n));
        if(!p||p.x<0||p.y<0||p.x>w||p.y>h)continue;
        bins[n.galaxy*3+n.bin].push(p.x,p.y);
      }
      for(let i=0;i<bins.length;i++){
        const b=bins[i],col=REALMS[Math.floor(i/3)].color;
        c.fillStyle=rgba(col,(this.mode==="logo"?[.2,.36,.6]:[.16,.27,.42])[i%3]);c.beginPath();
        const s=[.75,1,1.35][i%3];
        for(let j=0;j<b.length;j+=2)c.rect(b[j],b[j+1],s,s);
        c.fill();
      }
    }
    this.screen=new Map();const visible=[];
    for(const n of this.nodes){
      if(!this.inFilter(n))continue;
      const p=this.project(this.position(n));if(!p)continue;
      this.screen.set(n.id,p);
      if(p.x>-12&&p.x<w+12&&p.y>-12&&p.y<h+12)visible.push([n,p]);
    }
    if(this.linksOn||this.selected){
      c.lineWidth=.65;c.strokeStyle="rgba(153,189,216,.16)";c.beginPath();
      for(const [a,b] of this.links){
        if(!this.linksOn&&a!==this.selected?.id&&b!==this.selected?.id)continue;
        const p=this.screen.get(a),q=this.screen.get(b);
        if(p&&q){c.moveTo(p.x,p.y);c.lineTo(q.x,q.y);}
      }c.stroke();
      if(this.selected){
        c.strokeStyle=rgba(REALMS[0].color.map(v=>Math.min(255,v+40)),.72);c.lineWidth=1.15;c.beginPath();
        for(const [a,b] of this.links){
          if(a!==this.selected.id&&b!==this.selected.id)continue;
          const p=this.screen.get(a),q=this.screen.get(b);
          if(p&&q){c.moveTo(p.x,p.y);c.lineTo(q.x,q.y);}
        }c.stroke();
      }
    }
    visible.sort((a,b)=>b[1].d-a[1].d);
    c.globalCompositeOperation="source-over";
    for(const [n,p] of visible){
      const col=REALMS[n.galaxy].color,active=n===this.selected||n===this.hover;
      const dn=this.density||1,s=active?3.3:Math.max(.55,Math.min(3,n.size*Math.pow(p.scale,.23)*dn));
      if(active||n.seed>.985){
        const glow=s*(active?11:5);
        this.glow(c,p.x,p.y,glow/2,col,active?1:.45);
      }
      c.fillStyle=active?"#fff9e9":rgba(col,(.68+n.seed*.3)*(.45+.55*dn));
      c.beginPath();c.arc(p.x,p.y,s,0,TAU);c.fill();
      if(active){
        c.strokeStyle=rgba(col,.9);c.lineWidth=1;c.beginPath();
        c.arc(p.x,p.y,8+Math.sin(this.time*.002)*1.5,0,TAU);c.stroke();
      }
    }
    c.globalCompositeOperation="source-over";
    const now=Date.now();
    for(const e of this.events){
      const f=(now-e.at)/e.duration;
      if(f<0||f>1)continue;
      const a=this.screen.get(e.from),b=this.screen.get(e.to);if(!a||!b)continue;
      const x=a.x+(b.x-a.x)*f,y=a.y+(b.y-a.y)*f-Math.sin(f*Math.PI)*18;
      c.strokeStyle=rgba(REALMS[0].color,.48);c.lineWidth=1;c.beginPath();
      c.moveTo(a.x,a.y);c.quadraticCurveTo((a.x+b.x)/2,(a.y+b.y)/2-36,b.x,b.y);c.stroke();
      c.fillStyle="#fff2d9";c.beginPath();c.arc(x,y,3,0,TAU);c.fill();
    }
    if(this.filter==="all"||this.filter.startsWith("realm:")){
      c.font="600 10px var(--font-interface, sans-serif)";c.textAlign="center";
      for(let i=0;i<REALMS.length;i++){
        if(this.filter!=="all"&&this.filter!=="realm:"+i)continue;
        const p=this.project(this.center(i));if(!p||p.x<35||p.x>w-35||p.y<85||p.y>h-95)continue;
        const col=REALMS[i].color;
        if(this.dustOn&&this.mode!=="logo"){
          const s=Math.min(90,Math.max(22,52*p.scale));
          c.globalCompositeOperation="lighter";
          this.glow(c,p.x,p.y,s/2,col,1);
          c.strokeStyle=rgba(col,.68);c.lineWidth=.8;c.beginPath();
          c.moveTo(p.x-s*.26,p.y);c.lineTo(p.x+s*.26,p.y);
          c.moveTo(p.x,p.y-s*.18);c.lineTo(p.x,p.y+s*.18);c.stroke();
          c.fillStyle="#fff4df";c.beginPath();c.arc(p.x,p.y,1.8,0,TAU);c.fill();
          c.globalCompositeOperation="source-over";
        }
        if(this.selectedRealm===i){
          c.fillStyle=rgba(col,.96);
          c.fillText(REALMS[i].name,p.x,Math.max(18,p.y-22));
        }
      }
    }
    const n=this.selected,p=n&&this.screen.get(n.id);
    if(p){
      c.font="12px var(--font-interface, sans-serif)";c.textAlign="left";
      const label=n.name.length>42?n.name.slice(0,40)+"…":n.name;
      const tw=c.measureText(label).width,x=Math.min(w-tw-20,Math.max(8,p.x+12)),y=Math.max(18,p.y-12);
      c.fillStyle=rgba(REALMS[n.galaxy].color,.98);c.fillText(label,x,y);
    }
  }
  drawFilaments(c){
    if(this.mode==="logo")return;
    if(this.mode==="helix"&&this.filter==="all"){
      for(let arm=0;arm<3;arm++){
        c.strokeStyle=rgba(REALMS[0].color,.34);c.lineWidth=1;c.beginPath();
        for(let j=0;j<=220;j++){
          const u=j/220,a=u*TAU*1.65+arm*TAU/3+this.time*.000018;
          const r=85+70*Math.sin(u*Math.PI);
          const p=this.project([Math.cos(a)*r,(u*2-1)*540,Math.sin(a)*r*.8]);
          if(!p)continue;
          if(j===0)c.moveTo(p.x,p.y);else c.lineTo(p.x,p.y);
        }c.stroke();
      }
      return;
    }
    for(let i=0;i<REALMS.length;i++){
      if(this.filter.startsWith("realm:")&&Number(this.filter.split(":")[1])!==i)continue;
      const r=REALMS[i].radius,center=this.center(i),col=REALMS[i].color;
      c.lineWidth=.75;c.strokeStyle=rgba(col,.18);c.beginPath();
      for(let arm=0;arm<3;arm++){
        let pen=false;
        for(let j=0;j<=90;j++){
          const u=.08+j/90*.92,a=arm*TAU/3+u*4.9+this.time*.000018;
          const p=this.mode==="orbit"
            ?[center[0]+Math.cos(a)*u*r,center[1],center[2]+Math.sin(a)*u*r*.76]
            :[center[0]+Math.cos(a)*r*Math.sin(u*Math.PI)*.7,center[1]+(u*2-1)*r*.86,center[2]+Math.sin(a)*r*Math.sin(u*Math.PI)*.56];
          const q=this.project(p);if(!q){pen=false;continue;}
          if(pen)c.lineTo(q.x,q.y);else{c.moveTo(q.x,q.y);pen=true;}
        }
      }c.stroke();
      if(this.mode==="orbit"){
        c.strokeStyle=rgba(col,.13);c.setLineDash([2,6]);c.beginPath();
        for(let j=0;j<=120;j++){
          const a=j/120*TAU,p=this.project([center[0]+Math.cos(a)*r*1.06,center[1],center[2]+Math.sin(a)*r*.81]);
          if(p){if(j===0)c.moveTo(p.x,p.y);else c.lineTo(p.x,p.y);}
        }c.stroke();c.setLineDash([]);
      }
    }
  }
  realmAt(x,y){
    if(this.filter!=="all"&&!this.filter.startsWith("realm:"))return null;
    let best=null,d=18;
    for(let i=0;i<REALMS.length;i++){
      if(this.filter!=="all"&&this.filter!=="realm:"+i)continue;
      const p=this.project(this.center(i));if(!p)continue;
      const v=Math.hypot(p.x-x,p.y-y);
      if(v<d){d=v;best=i;}
    }
    if(best!==null||this.distance<800)return best;
    // At overview scale, the colored points also act as the spiral's surface.
    d=45;
    for(const n of this.nodes){
      const p=this.screen?.get(n.id);if(!p)continue;
      const v=Math.hypot(p.x-x,p.y-y);
      if(v<d){d=v;best=n.galaxy;}
    }
    return best;
  }
  nearest(x,y){
    let best=null,d=12;
    for(const n of this.nodes){
      const p=this.screen?.get(n.id);if(!p)continue;
      const v=Math.hypot(p.x-x,p.y-y);if(v<d){d=v;best=n;}
    }return best;
  }
  focus(n){
    if(!n)return;
    if(!this.inFilter(n)){this.filter="all";this.section=null;this.updateTabs();this.renderSections();}
    this.selected=n;this.selectedRealm=null;this.moveTo(this.position(n),Math.min(this.distance,320));this.describe(n);
  }
  describe(n){
    if(!this.panel)return;
    if(n)this.panel.removeClass("is-hidden");
    this.panel.toggleClass("is-selected",!!n);
    this.panel.empty();
    if(n)this.panel.createDiv({cls:"vu-eyebrow",text:"NOTE INSPECTOR"});
    if(n){
      this.panel.createEl("h3",{text:n.name});
      this.panel.createEl("p",{text:n.path});
      const actions=this.panel.createDiv({cls:"vu-actions"});
      const open=actions.createEl("button",{text:"Open file"});
      open.onclick=async()=>{
        if(n.file)await this.app.workspace.getLeaf(false).openFile(n.file);
        else if(n.external){const err=await require("electron").shell.openPath(n.external);if(err)new Notice(err);}
      };
      actions.createEl("button",{text:"Focus"}).onclick=()=>this.focus(n);
      actions.createEl("button",{text:"Index"}).onclick=()=>{this.selected=null;this.selectedRealm=null;this.describe(null);};
      const related=new Set();
      for(const [a,b] of this.links){
        if(a===n.id)related.add(b);
        if(b===n.id)related.add(a);
      }
      if(related.size){
        this.panel.createDiv({cls:"vu-eyebrow",text:related.size+" CONNECTED NOTES"});
        const list=this.panel.createDiv({cls:"vu-related"});
        for(const id of [...related].slice(0,8)){
          const other=this.byId.get(id);if(!other)continue;
          list.createEl("button",{text:other.name}).onclick=()=>this.focus(other);
        }
      }
    }else{
      this.panel.createEl("h3",{text:CFG.name});
      this.panel.createEl("p",{text:this.nodes.length.toLocaleString()+" files · "+this.links.length.toLocaleString()+" vault links"});
      const key=this.panel.createDiv({cls:"vu-key"});
      const counts=new Map();for(const n of this.nodes){const s=this.sectionFor(n);counts.set(s,(counts.get(s)||0)+1);}
      for(const [s,count] of [...counts].sort((a,b)=>b[1]-a[1]).slice(0,12)){
        const b=key.createEl("button",{text:s+" · "+count});
        b.style.setProperty("--realm-color","rgb("+REALMS[0].color.join(",")+")");
        b.onclick=()=>this.selectTab("section:"+s);
      }
    }
  }
  showVaults(){
    this.panel.removeClass("is-hidden");this.panel.addClass("is-selected");
    this.panel.empty();this.panel.createDiv({cls:"vu-eyebrow",text:"VAULTS"});
    const reg=this.plugin?.registry;
    if(!reg){this.panel.createEl("p",{text:"Vault registry not found."});return;}
    const key=this.panel.createDiv({cls:"vu-key vu-vaults"});
    for(const v of reg.vaults){
      const b=key.createEl("button",{text:v.name+(v.name===CFG.name?" (here)":"")});
      b.style.setProperty("--realm-color","rgb("+(v.color||[200,200,200]).join(",")+")");
      b.title=v.holds||"";
      b.onclick=()=>{if(v.name!==CFG.name)window.open("obsidian://open?vault="+encodeURIComponent(v.name)+"&file="+encodeURIComponent(v.home||"Home"));};
    }
    const f=this.selected?.file||this.app.workspace.getActiveFile();
    if(f&&f.extension==="md"){
      this.panel.createDiv({cls:"vu-eyebrow",text:"SEND “"+f.basename+"”"});
      const act=this.panel.createDiv({cls:"vu-actions"});
      for(const v of reg.vaults.filter(v=>v.name!==CFG.name))
        act.createEl("button",{text:"→ "+v.name}).onclick=()=>this.plugin.sendTo(f,v,false);
    }
    this.panel.createEl("button",{text:"Index"}).onclick=()=>this.describe(this.selected);
  }
  showActivity(){
    this.panel.removeClass("is-hidden");this.panel.addClass("is-selected");
    this.panel.empty();this.panel.createDiv({cls:"vu-eyebrow",text:"RECORDED ACTIVITY"});
    const recent=this.events.slice(-10).reverse();
    if(!recent.length)this.panel.createEl("p",{text:"No recorded messages available."});
    for(const e of recent){
      const a=this.byId.get(e.from),b=this.byId.get(e.to);
      this.panel.createEl("p",{text:(a?.name||e.from)+" → "+(b?.name||e.to)+(e.file?" · "+e.file:"")});
    }
    this.panel.createEl("button",{text:"Index"}).onclick=()=>this.describe(this.selected);
  }
  addEvent(e){
    if(!e||typeof e.from!=="string"||typeof e.to!=="string")return;
    const at=typeof e.at==="number"?e.at:Date.parse(e.at||"");
    if(!Number.isFinite(at))return;
    this.events.push({...e,at,duration:Math.max(500,Math.min(30000,Number(e.duration)||5000))});
    this.events=this.events.slice(-300);
  }
  async readEvents(){
    try{
      const a=this.app.vault.adapter;if(!await a.exists(EVENT_FILE))return;
      const s=await a.read(EVENT_FILE);if(s===this.lastEvents)return;
      const prev=this.lastEvents||"",fresh=s.startsWith(prev)?s.slice(prev.length):s;
      this.lastEvents=s;
      for(const line of fresh.split("\n"))try{if(line.trim())this.addEvent(JSON.parse(line));}catch(_){}
    }catch(e){console.warn("VESTIGIUM events",e);}
  }
  search(){
    this.results.empty();const q=this.input.value.trim().toLowerCase();if(!q)return;
    const found=this.nodes.filter(n=>(n.name+" "+n.path).toLowerCase().includes(q)).slice(0,12);
    if(!found.length)this.results.createDiv({cls:"vu-no-results",text:"No matching notes"});
    for(const n of found){
      const b=this.results.createEl("button");
      b.createEl("strong",{text:n.name});b.createDiv({cls:"vu-eyebrow",text:n.path});
      b.onclick=()=>{this.focus(n);this.results.empty();this.input.value=n.name;this.input.blur();};
    }
  }
  bind(){
    let drag=null,moved=false;
    this.canvas.addEventListener("pointerdown",e=>{
      this.goal=null;drag={x:e.clientX,y:e.clientY,pan:e.shiftKey||e.button===2};moved=false;
      this.canvas.setPointerCapture(e.pointerId);
    });
    this.canvas.addEventListener("pointermove",e=>{
      if(!drag){
        const r=this.canvas.getBoundingClientRect();this.hover=this.nearest(e.clientX-r.left,e.clientY-r.top);return;
      }
      const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
      if(Math.abs(dx)+Math.abs(dy)>1)moved=true;
      if(drag.pan){
        const k=this.distance/Math.max(1,this.focal()),cy=Math.cos(this.yaw),sy=Math.sin(this.yaw),cp=Math.cos(this.pitch),sp=Math.sin(this.pitch);
        const ux=this.portrait()?dy:dx,uy=this.portrait()?-dx:dy;
        this.target[0]-=ux*k*cy+uy*k*sy*sp;
        this.target[1]-=uy*k*cp;
        this.target[2]+=ux*k*sy-uy*k*cy*sp;
      }else{this.yaw+=dx*.006;this.pitch=Math.max(-1.45,Math.min(1.45,this.pitch+dy*.006));}
      drag.x=e.clientX;drag.y=e.clientY;this.hover=null;
    });
    this.canvas.addEventListener("pointerup",e=>{
      if(drag&&!moved){
        const r=this.canvas.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
        const file=this.nearest(x,y);
        this.selectedRealm=file?null:this.realmAt(x,y);
        this.selected=file;
        this.describe(this.selected);
      }drag=null;
    });
    this.canvas.addEventListener("pointercancel",()=>{drag=null;});
    this.canvas.addEventListener("pointerleave",()=>{this.hover=null;});
    this.canvas.addEventListener("contextmenu",e=>e.preventDefault());
    this.canvas.addEventListener("dblclick",e=>{
      const r=this.canvas.getBoundingClientRect();this.focus(this.nearest(e.clientX-r.left,e.clientY-r.top));
    });
    this.canvas.addEventListener("wheel",e=>{
      e.preventDefault();this.goal=null;
      const old=this.distance,next=Math.max(25,Math.min(15000,old*Math.exp(e.deltaY*.0012)));
      const r=this.canvas.getBoundingClientRect(),f=Math.max(1,this.focal());
      const sx=e.clientX-r.left-this.w/2,syy=e.clientY-r.top-this.h/2;
      const dx=(this.portrait()?syy:sx)*(old-next)/f,dy=(this.portrait()?sx:-syy)*(old-next)/f;
      const cy=Math.cos(this.yaw),sy=Math.sin(this.yaw),cp=Math.cos(this.pitch),sp=Math.sin(this.pitch);
      this.target[0]+=cy*dx-sy*sp*dy;this.target[1]+=cp*dy;this.target[2]+=-sy*dx-cy*sp*dy;
      this.distance=next;
    },{passive:false});
    this.canvas.addEventListener("keydown",e=>{
      if(e.key==="Home"){e.preventDefault();this.reset();}
      if(e.key==="+"||e.key==="=")this.distance=Math.max(25,this.distance*.8);
      if(e.key==="-")this.distance=Math.min(15000,this.distance*1.25);
      if(e.key==="ArrowLeft")this.yaw-=.1;
      if(e.key==="ArrowRight")this.yaw+=.1;
    });
  }
}

const fs=(()=>{try{return require("fs");}catch(_){return null;}})();
const pathMod=(()=>{try{return require("path");}catch(_){return null;}})();
function stamp(){return new Date().toISOString().slice(0,10);}
class VaultPicker extends SuggestModal {
  constructor(app,vaults,pick){super(app);this.vaults=vaults;this.pick=pick;this.setPlaceholder("Send to which vault?");}
  getSuggestions(q){q=q.toLowerCase();return this.vaults.filter(v=>v.name.toLowerCase().includes(q));}
  renderSuggestion(v,el){el.createEl("div",{text:v.name});el.createEl("small",{text:v.holds||""});}
  onChooseSuggestion(v){this.pick(v);}
}
module.exports=class VestigiumUniverse extends Plugin {
  async loadVaultConfig(){
    const a=this.app.vault.adapter,p=this.app.vault.configDir+"/plugins/"+this.manifest.id+"/vault.json";
    let cfg={};
    try{if(await a.exists(p))cfg=JSON.parse(await a.read(p));}catch(e){console.warn("Universe vault.json",e);}
    applyConfig(cfg);
    // A relative registry path is read from the vault folder (default: ../vaults.json).
    if(pathMod&&!pathMod.isAbsolute(CFG.registry)&&a.basePath)CFG.registry=pathMod.resolve(a.basePath,CFG.registry);
    this.registry=null;
    try{if(fs&&fs.existsSync(CFG.registry))this.registry=JSON.parse(fs.readFileSync(CFG.registry,"utf8"));}catch(e){console.warn("Universe registry",e);}
  }
  vaultPath(v){return pathMod.join(pathMod.dirname(CFG.registry),v.folder||v.name);}
  async sendTo(file,target,move){
    if(!fs||!this.registry){new Notice("Vault registry not found");return;}
    const dir=pathMod.join(this.vaultPath(target),...(target.inbox||"90_INBOX").split("/"));
    if(!fs.existsSync(this.vaultPath(target))){new Notice("Vault folder missing: "+this.vaultPath(target));return;}
    fs.mkdirSync(dir,{recursive:true});
    let name=file.basename,dest=pathMod.join(dir,name+".md"),k=2;
    while(fs.existsSync(dest))dest=pathMod.join(dir,name+" ("+(k++)+").md");
    let body=(await this.app.vault.read(file)).replace(/\r\n/g,"\n");
    const back="obsidian://open?vault="+encodeURIComponent(CFG.name)+"&file="+encodeURIComponent(file.path.replace(/\.md$/,""));
    const meta="from_vault: "+CFG.name+"\nsent: "+stamp()+"\nsource: \""+(move?"moved from ":"")+back+"\"\n";
    body=body.startsWith("---\n")?"---\n"+meta+body.slice(4):"---\n"+meta+"---\n"+body;
    fs.writeFileSync(dest,body,"utf8");
    const rel=pathMod.relative(this.vaultPath(target),dest).split(pathMod.sep).join("/");
    this.logExchange(CFG.name,target.name,rel,move?"moved":"copied");
    try{
      const ev=pathMod.join(this.vaultPath(target),...(target.events||"").split("/"));
      if(target.events){fs.mkdirSync(pathMod.dirname(ev),{recursive:true});
        fs.appendFileSync(ev,JSON.stringify({from:(target.inbox||"90_INBOX")+"/INBOX.md",to:rel,at:new Date().toISOString(),duration:6000,file:"from "+CFG.name})+"\n");}
    }catch(e){console.warn("Universe event",e);}
    if(move)await this.app.vault.trash(file,true);
    new Notice((move?"Moved":"Sent")+" “"+file.basename+"” to "+target.name+" / "+rel);
  }
  logExchange(from,to,rel,how){
    const reg=this.registry;if(!reg?.exchangeLog)return;
    const log=pathMod.join(pathMod.dirname(CFG.registry),...reg.exchangeLog.split("/"));
    try{if(fs.existsSync(log))fs.appendFileSync(log,"- "+stamp()+" · "+from+" → "+to+" · ["+rel+"](obsidian://open?vault="+encodeURIComponent(to)+"&file="+encodeURIComponent(rel.replace(/\.md$/,""))+") · "+how+" from the vault view\n");}
    catch(e){console.warn("Universe exchange log",e);}
  }
  pickAndSend(move){
    const file=this.app.workspace.getActiveFile();
    if(!file||file.extension!=="md"){new Notice("Open a note first");return;}
    if(!this.registry){new Notice("Vault registry not found");return;}
    new VaultPicker(this.app,this.registry.vaults.filter(v=>v.name!==CFG.name),v=>this.sendTo(file,v,move)).open();
  }
  updateNoteStyle(){
    for(const type of ["markdown","canvas","bases"]){
      for(const leaf of this.app.workspace.getLeavesOfType(type)){
        const view=leaf.view;
        if(!view?.containerEl)continue;
        const path=view.file?.path||"";
        view.containerEl.toggleClass(CFG.noteClass||"vu-note",!!CFG.noteClass&&path.startsWith(CFG.noteClassPrefix||""));
      }
    }
  }
  async onload(){
    await this.loadVaultConfig();
    this.registerView(VIEW,leaf=>{const v=new UniverseView(leaf);v.plugin=this;return v;});
    this.registerEvent(this.app.workspace.on("layout-change",()=>this.updateNoteStyle()));
    this.registerEvent(this.app.workspace.on("file-open",()=>this.updateNoteStyle()));
    this.app.workspace.onLayoutReady(()=>this.updateNoteStyle());
    addIcon(HOME_ICON,HOME_SVG);
    this.addRibbonIcon(CFG.icon||HOME_ICON,CFG.name,()=>this.open());
    this.addCommand({id:"open-universe",name:"Open "+CFG.name,callback:()=>this.open()});
    this.addCommand({id:"send-note",name:"Send note to another vault (copy)",callback:()=>this.pickAndSend(false)});
    this.addCommand({id:"move-note",name:"Move note to another vault",callback:()=>this.pickAndSend(true)});
  }
  async open(){
    const leaf=this.app.workspace.getLeavesOfType(VIEW)[0]||this.app.workspace.getLeaf("tab");
    await leaf.setViewState({type:VIEW,active:true});
    this.app.workspace.revealLeaf(leaf);
    if(leaf.view instanceof UniverseView)leaf.view.reset();
  }
  onunload(){
    this.app.workspace.detachLeavesOfType(VIEW);
    for(const type of ["markdown","canvas","bases"])
      for(const leaf of this.app.workspace.getLeavesOfType(type))
        leaf.view?.containerEl?.removeClass(CFG.noteClass||"vu-note");
  }
};
