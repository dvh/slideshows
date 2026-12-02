# Render: for s in 2 3 4 5 6 7 8 9; do python3 diagrams/render.py $s $PWD/chain-$s.png; done  (vanuit shows/20261203-fost)
# Each column is its own mermaid diagram (so its top-to-bottom direction holds);
# edges between columns are drawn afterwards as an SVG overlay.
import sys,json,subprocess,glob,re,os
C=sorted(glob.glob('/home/dimitri/.cache/puppeteer/chrome/*/*/chrome'))[-1]
s=sys.argv[1]; out=sys.argv[2] if len(sys.argv)>2 else None
data=json.loads(subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'gen.py'),s],capture_output=True,text=True).stdout)
cfg='{startOnLoad:false,themeVariables:{fontSize:"22px",fontFamily:"Arial, Helvetica, sans-serif"},flowchart:{useMaxWidth:false,rankSpacing:34,nodeSpacing:30,padding:10}}'
html=f'''<!doctype html><body style="margin:0;background:#fff;display:inline-block">
<div id=d style="position:relative;display:flex;align-items:center;gap:70px;padding:4px"></div>
<script src="https://cdn.jsdelivr.net/npm/mermaid@11.4.0/dist/mermaid.min.js"></script><script>
mermaid.initialize({cfg});
const findBox=(id)=>document.getElementById("col-"+id)||document.querySelector('g.node[id*="flowchart-'+id+'-"]');
(async()=>{{try{{
 const data={json.dumps(data)};
 for(const col of data.columns){{
   const x=await mermaid.render("m"+col.id,col.src);
   d.insertAdjacentHTML("beforeend",'<div id="col-'+col.id+'" style="background:#f7f7f7;border:1px solid #bbb;padding:14px">'+x.svg+'</div>');
 }}
 const base=d.getBoundingClientRect();
 const ns="http://www.w3.org/2000/svg";
 const svg=document.createElementNS(ns,"svg");
 svg.setAttribute("width",base.width);svg.setAttribute("height",base.height);
 svg.style.cssText="position:absolute;left:0;top:0;overflow:visible;pointer-events:none";
 svg.innerHTML='<defs><marker id=ah viewBox="0 0 10 10" refX=9 refY=5 markerWidth=8 markerHeight=8 orient=auto-start-reverse><path d="M0,0L10,5L0,10z" fill="#333"/></marker></defs>';
 for(const [from,to] of data.cross){{
   const a=findBox(from).getBoundingClientRect(), b=findBox(to).getBoundingClientRect();
   const x1=a.right-base.left, y1=a.top+a.height/2-base.top, x2=b.left-base.left-1, y2=b.top+b.height/2-base.top;
   const mid=(x1+x2)/2;
   const p=document.createElementNS(ns,"path");
   p.setAttribute("d",`M${{x1}},${{y1}} C${{mid}},${{y1}} ${{mid}},${{y2}} ${{x2}},${{y2}}`);
   p.setAttribute("fill","none");p.setAttribute("stroke","#333");p.setAttribute("stroke-width","1.5");p.setAttribute("marker-end","url(#ah)");
   svg.appendChild(p);
 }}
 d.appendChild(svg);
 const b=d.getBoundingClientRect();document.title=Math.ceil(b.width)+"x"+Math.ceil(b.height)
}}catch(e){{document.title="ERR "+e.message}}}})()</script>'''
open(f'/tmp/chain-{s}.html','w').write(html)
dom=subprocess.run([C,'--headless','--no-sandbox','--window-size=4000,3000','--virtual-time-budget=15000','--dump-dom',f'file:///tmp/chain-{s}.html'],capture_output=True,text=True).stdout
t=re.search(r'<title>([^<]*)',dom).group(1); print(s,t)
w,h=map(int,t.split('x'))
if out:
  subprocess.run([C,'--headless','--no-sandbox','--hide-scrollbars','--force-device-scale-factor=2',f'--window-size={w},{h}','--virtual-time-budget=15000',f'--screenshot={out}',f'file:///tmp/chain-{s}.html'],capture_output=True)
