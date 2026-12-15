# Render: for s in 2 3 4 5 6 7 8; do python3 diagrams/render.py $s $PWD/chain-$s.png; done  (vanuit shows/20261215-prompt-naar-productie)
# Each column is its own mermaid diagram (so its top-to-bottom direction holds);
# edges between columns are drawn afterwards as an SVG overlay.
import sys,json,subprocess,glob,re,os
C=sorted(glob.glob('/home/dimitri/.cache/puppeteer/chrome/*/*/chrome'))[-1]
s=sys.argv[1]; out=sys.argv[2] if len(sys.argv)>2 else None
data=json.loads(subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'gen.py'),s],capture_output=True,text=True).stdout)
cfg='{startOnLoad:false,themeVariables:{fontSize:"22px",fontFamily:"Arial, Helvetica, sans-serif"},flowchart:{useMaxWidth:false,rankSpacing:34,nodeSpacing:30,padding:10}}'
html=f'''<!doctype html><body style="margin:0;background:#fff;display:inline-block">
<div id=d style="position:relative;display:flex;align-items:center;gap:70px;padding:4px"></div>
<link rel=stylesheet href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css"><i class="fa fa-user" style="position:absolute;left:-99px"></i><script src="https://cdn.jsdelivr.net/npm/mermaid@11.4.0/dist/mermaid.min.js"></script><script>
mermaid.initialize({cfg});
const findBox=(id)=>document.getElementById("col-"+id)||document.querySelector('g.node[id*="flowchart-'+id+'-"]');
(async()=>{{try{{
 await document.fonts.ready; const data={json.dumps(data)};
 for(const col of data.columns){{
   const x=await mermaid.render("m"+col.id,col.src);
   d.insertAdjacentHTML("beforeend",'<div id="col-'+col.id+'" style="background:#f7f7f7;border:1px solid #bbb;padding:14px">'+x.svg+'</div>');
 }}
 // Loose nodes go in a row under the columns, each centered under its own column; nodes sharing a column are stacked.
 if(data.below.length){{
   const columnsBox=d.getBoundingClientRect(), gap=50, stackGap=16, stacks={{}};
   for(const node of data.below){{
     const x=await mermaid.render("m"+node.id,node.src);
     const holder=document.createElement("div"); holder.style.cssText="position:absolute"; holder.innerHTML=x.svg; d.appendChild(holder);
     const size=holder.getBoundingClientRect(), under=findBox(node.under).getBoundingClientRect();
     holder.style.left=(under.left+under.width/2-columnsBox.left-size.width/2)+"px";
     (stacks[node.under]??=[]).push([holder,size.height]);
   }}
   const stackHeight=(stack)=>stack.reduce((sum,[,height])=>sum+height,stackGap*(stack.length-1));
   const rowHeight=Math.max(...Object.values(stacks).map(stackHeight));
   for(const stack of Object.values(stacks)){{
     let top=columnsBox.height+gap+(rowHeight-stackHeight(stack))/2;
     for(const [holder,height] of stack){{ holder.style.top=top+"px"; top+=height+stackGap; }}
   }}
   d.style.paddingBottom=(gap+rowHeight+4)+"px";
 }}
 const base=d.getBoundingClientRect();
 const ns="http://www.w3.org/2000/svg";
 const svg=document.createElementNS(ns,"svg");
 svg.setAttribute("width",base.width);svg.setAttribute("height",base.height);
 svg.style.cssText="position:absolute;left:0;top:0;overflow:visible;pointer-events:none";
 d.appendChild(svg);
 svg.innerHTML='<defs><marker id=ah viewBox="0 0 10 10" refX=9 refY=5 markerWidth=8 markerHeight=8 orient=auto-start-reverse><path d="M0,0L10,5L0,10z" fill="#333"/></marker><marker id=ahn viewBox="0 0 10 10" refX=9 refY=5 markerWidth=5 markerHeight=5 orient=auto-start-reverse><path d="M0,0L10,5L0,10z" fill="#e17000"/></marker></defs>';
 const drawLabel=(label,x,y)=>{{
   const t=document.createElementNS(ns,"text");
   t.setAttribute("x",x);t.setAttribute("y",y);t.setAttribute("text-anchor","middle");t.setAttribute("dominant-baseline","middle");
   t.setAttribute("font-family","Arial, Helvetica, sans-serif");t.setAttribute("font-size","22");t.setAttribute("fill","#333");t.textContent=label;
   svg.appendChild(t);
   const bb=t.getBBox();
   const r=document.createElementNS(ns,"rect");
   r.setAttribute("x",bb.x-6);r.setAttribute("y",bb.y-3);r.setAttribute("width",bb.width+12);r.setAttribute("height",bb.height+6);r.setAttribute("fill","#e8e8e8");
   svg.insertBefore(r,t);
 }};
 for(const [from,to,label,isNew] of data.cross){{
   const a=findBox(from).getBoundingClientRect(), b=findBox(to).getBoundingClientRect();
   const x1=a.right-base.left, y1=a.top+a.height/2-base.top, x2=b.left-base.left-1, y2=b.top+b.height/2-base.top;
   const mid=(x1+x2)/2;
   const p=document.createElementNS(ns,"path");
   p.setAttribute("d",`M${{x1}},${{y1}} C${{mid}},${{y1}} ${{mid}},${{y2}} ${{x2}},${{y2}}`);
   const color=isNew?"#e17000":"#333";
   p.setAttribute("fill","none");p.setAttribute("stroke",color);p.setAttribute("stroke-width",isNew?"3":"1.5");p.setAttribute("marker-end",isNew?"url(#ahn)":"url(#ah)");
   svg.appendChild(p);
   if(label){{
     const colA=findBox(from).closest('[id^="col-"]').getBoundingClientRect(), colB=findBox(to).closest('[id^="col-"]').getBoundingClientRect();
     const gapX=(colA.right+colB.left)/2-base.left;
     drawLabel(label,gapX,y2-26);
   }}
 }}
 for(const [from,to,direction,label,isNew] of data.belowEdges){{
   const a=findBox(from).getBoundingClientRect(), b=findBox(to).getBoundingClientRect();
   const middleX=(r)=>r.left+r.width/2-base.left, middleY=(r)=>r.top+r.height/2-base.top;
   const points=direction==="down"?[middleX(a),a.bottom-base.top,middleX(a),b.top-base.top-1]
     :[a.left-base.left,middleY(a),b.right-base.left+1,middleY(b)];
   const [x1,y1,x2,y2]=points, mid=(x1+x2)/2;
   const p=document.createElementNS(ns,"path");
   p.setAttribute("d",direction==="down"?`M${{x1}},${{y1}} L${{x2}},${{y2}}`:`M${{x1}},${{y1}} C${{mid}},${{y1}} ${{mid}},${{y2}} ${{x2}},${{y2}}`);
   p.setAttribute("fill","none");p.setAttribute("stroke",isNew?"#e17000":"#333");p.setAttribute("stroke-width",isNew?"3":"1.5");p.setAttribute("marker-end",isNew?"url(#ahn)":"url(#ah)");
   svg.appendChild(p);
   if(label) drawLabel(label,mid,(y1+y2)/2);
 }}
 const b=d.getBoundingClientRect();document.title=Math.ceil(b.width)+"x"+Math.ceil(b.height)
}}catch(e){{document.title="ERR "+e.message}}}})()</script>'''
open(f'/tmp/chain-{s}.html','w').write(html)
dom=subprocess.run([C,'--headless','--no-sandbox','--window-size=4000,3000','--virtual-time-budget=15000','--dump-dom',f'file:///tmp/chain-{s}.html'],capture_output=True,text=True).stdout
t=re.search(r'<title>([^<]*)',dom).group(1); print(s,t)
w,h=map(int,t.split('x'))
if out:
  subprocess.run([C,'--headless','--no-sandbox','--hide-scrollbars','--force-device-scale-factor=2',f'--window-size={w},{h}','--virtual-time-budget=15000',f'--screenshot={out}',f'file:///tmp/chain-{s}.html'],capture_output=True)
