# Render: python3 diagrams/repositories.py $PWD/repositories.png  (vanuit shows/20261215-prompt-naar-productie)
# High-level architecture of the repositories behind the chain. An arrow A -> B means "A supplies B", so B depends on A.
# Every edge was checked against the code of the repositories on 2026-12-15; the comment says where.
import sys,glob,os,subprocess,tempfile
WIDTH,HEIGHT=1160,480
NODE_HEIGHT,ROW_STEP,TOP=62,96,24
COLUMNS={1:(2,200),2:(252,200),3:(502,170),4:(734,204),5:(986,172)} # x, width
# id: (column, row, role; a newline splits it over two lines)
NODES={
 'OpenLint':(1,2,'linter'),
 'Logius':(1,3,'ADR-standaard'),
 'don-site':(1,4,'Docusaurus kennisbank'),
 'OpenAPI Generator':(1,5,'codegenerator'),
 'repo-docs-generator':(2,4,'React-app en CLI'),
 'oas-generator':(2,1,'React-app en CLI'),
 'don-checker':(2,2,'React-app en CLI'),
 'adr-rulesets':(2,3,'TypeScript package'),
 'codegen-templates':(2,5,'Mustache-templates'),
 'don-static':(3,1,'JSON Schemas,\nOpenAPI components'),
 'don-tools':(3,3,'TypeScript package'),
 'don-tools-api':(3,4,'NestJS API'),
 'don-schema-register':(4,1,'Go API'),
 'don-oss-register':(4,2,'Go API'),
 'don-skills-register':(4,3,'Go API'),
 'don-api-register':(4,4,'Go API'),
 'don-register-site':(5,2.5,'Astro frontend'),
}
# External sources are grey.
EXTERNAL={'OpenLint','Logius','OpenAPI Generator'}
# References by URL ($ref) instead of a code dependency: drawn dashed.
DASHED_SOURCES={'don-static'}
# (from, side, to, side)
EDGES=[
 ('OpenLint','right','don-checker','left'),
 ('Logius','right','adr-rulesets','left'),                    # scripts/generate-rulesets.mjs
 ('don-static','left','oas-generator','right'),               # src/populateOas.ts
 ('adr-rulesets','top','don-checker','bottom'),               # package.json
 ('don-checker','right','don-tools','left'),                  # package.json
 ('adr-rulesets','right','don-tools','left'),                 # package.json
 ('don-tools','bottom','don-tools-api','top'),                # package.json
 ('codegen-templates','left','OpenAPI Generator','right'),     # README.md
 ('codegen-templates','right','don-tools-api','left'),        # scripts/generate-api.mjs
 ('don-static','right','don-schema-register','left'),         # services/schema_service.go
 ('don-checker','right','don-oss-register','left'),           # Dockerfile, util/convert.go
 ('don-tools-api','right','don-api-register','left'),         # helpers/tools/lint_client.go
 ('don-schema-register','right','don-register-site','left'),  # apps/schema-register/.env
 ('don-oss-register','right','don-register-site','left'),     # apps/oss-register/.env
 ('don-skills-register','right','don-register-site','left'),  # apps/skills-register/.env (PR 440)
 ('don-api-register','right','don-register-site','left'),     # apps/api-register/.env
]
FONT='Arial, Helvetica, sans-serif'
def box(name):
  column,row,_=NODES[name]; x,width=COLUMNS[column]
  return x,TOP+(row-1)*ROW_STEP,width,NODE_HEIGHT
def anchor(name,side):
  x,y,width,height=box(name)
  return {'left':(x,y+height/2),'right':(x+width,y+height/2),'top':(x+width/2,y),'bottom':(x+width/2,y+height)}[side]
def node_svg(name):
  x,y,width,height=box(name); role_lines=NODES[name][2].split('\n')
  name_y,role_y=(28,49) if len(role_lines)==1 else (21,38)
  fill,stroke=('#eee','#777') if name in EXTERNAL else ('#e6f0f8','#017bc6')
  return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'
    f'<text class="fit" data-width="{width-8}" x="{x+width/2}" y="{y+name_y}" font-size="16" font-weight="bold">{name}</text>'
    +''.join(f'<text class="fit" data-width="{width-8}" x="{x+width/2}" y="{y+role_y+index*16}" font-size="13" fill="#333">{line}</text>' for index,line in enumerate(role_lines)))
def edge_svg(source,source_side,target,target_side):
  (x1,y1),(x2,y2)=anchor(source,source_side),anchor(target,target_side)
  is_vertical=source_side in ('top','bottom'); middle=(x1+x2)/2
  curve=f'L{x2},{y2}' if is_vertical else f'C{middle},{y1} {middle},{y2} {x2},{y2}'
  dash=' stroke-dasharray="6 4"' if source in DASHED_SOURCES else ''
  return f'<path d="M{x1},{y1} {curve}" fill="none" stroke="#333" stroke-width="1.4" marker-end="url(#arrow)"{dash}/>'
group_x,group_y=COLUMNS[4][0]-12,TOP-12
group=(f'<rect x="{group_x}" y="{group_y}" width="{COLUMNS[4][1]+24}" height="{3*ROW_STEP+NODE_HEIGHT+48}" fill="#f7f7f7" stroke="#bbb"/>'
  f'<text x="{group_x+(COLUMNS[4][1]+24)/2}" y="{TOP+3*ROW_STEP+NODE_HEIGHT+23}" font-size="13" fill="#333">op don-register-common</text>')
marker='<marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" orient="auto"><path d="M0,0L10,5L0,10z" fill="#333"/></marker>'
svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" font-family="{FONT}" text-anchor="middle">'
  f'<defs>{marker}</defs>{group}'
  +''.join(edge_svg(*edge) for edge in EDGES)+''.join(map(node_svg,NODES))
  +'</svg>')
check='''<script>document.title=JSON.stringify([...document.querySelectorAll(".fit")].filter(t=>t.getBBox().width>+t.dataset.width).map(t=>t.textContent+" "+Math.round(t.getBBox().width)+">"+t.dataset.width))</script>'''
chrome=sorted(glob.glob(os.path.expanduser('~/.cache/puppeteer/chrome/*/*/chrome')))[-1]
with tempfile.NamedTemporaryFile('w',suffix='.html',delete=False) as page:
  page.write(f'<!doctype html><meta charset="utf-8"><body style="margin:0;background:#fff">{svg}{check}')
common=[chrome,'--headless','--no-sandbox','--hide-scrollbars',f'--window-size={WIDTH},{HEIGHT}']
dom=subprocess.run(common+['--dump-dom','file://'+page.name],capture_output=True,text=True).stdout
print('te breed:',dom.split('<title>')[1].split('</title>')[0])
subprocess.run(common+['--force-device-scale-factor=2',f'--screenshot={sys.argv[1]}','file://'+page.name],capture_output=True)
os.unlink(page.name)
