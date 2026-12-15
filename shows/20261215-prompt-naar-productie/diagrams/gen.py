import sys,re,json
stage=int(sys.argv[1])
G=[
 ('D','1 · Design',1,[
   (2,'P(["#quot;Bouw een API#quot;"]) --> A[AI-agent]'),
   (2,'SR[(Skills-register)] -->|API-skill| A'),
   (2,'ADR[/API Design Rules/] -->|geladen door de skill| A'),
   (3,'U["fa:fa-user Mens"] <-->|Feedback| A'),
   (3,'A <-->|Zoeken| SCR[(Schema-register)]'),
   (3,'A --> IN[/input.yaml/]'),
 ]),
 ('B','2 · Contract',4,[
   (4,'G[[OAS Generator]] --> O[/openapi.json/]'),
   (5,'O --> C[[DON Checker<br/>API Design Rules]]'),
   (5,'C -->|Ongeldig: agent herstelt| O'),
 ]),
 ('K','3 · Code',6,[
   (6,'T[/Codegen-templates/] --> OG[[OpenAPI Generator]]'),
   (6,'OG --> SC[/Servercode/] --> M([Mock API])'),
 ]),
 ('S','4 · Open source',7,[
   (7,'RD[[Repo Docs Generator]] --> RM[/README, LICENSE, .../]'),
   (7,'RD --> PC[/publiccode.yml/] --> C2[[DON Checker<br/>publiccode]]'),
   (7,'C2 -->|Ongeldig: agent herstelt| PC'),
 ]),
]
# Edges between columns: (stage, from node, to node). Drawn as overlay by render.py,
# because mermaid ignores a subgraph's direction as soon as a node links outside it.
CROSS=[(4,'IN','G',''),(6,'O','OG',''),(7,'K','S','')]
# Loose nodes under the columns: (stage, node id, node source, column to center under).
# Nodes under the same column are stacked.
BELOW=[
 (8,'FJ','FJ[(code.overheid.nl)]','S'),
 (8,'AR','AR[(API-register)]','K'),
 (8,'OR','OR[(OSS-register)]','K'),
]
# Edges to and between those nodes: (stage, from, to, direction, label).
BELOW_EDGES=[(8,'S','FJ','down',''),(8,'FJ','AR','left','openapi.json'),(8,'FJ','OR','left','publiccode.yml')]
CLASS_NEW='  classDef new fill:#fde3c3,stroke:#e17000,stroke-width:3px,color:#000'
CLASS_OLD='  classDef old fill:#e6f0f8,stroke:#017bc6,color:#000'
def build():
  columns=[]; shown=set()
  for sid,title,st,lines in G:
    if st>stage: continue
    shown.add(sid)
    out=['flowchart TB']; new=set(); old=set()
    for s,l in lines:
      if s>stage: continue
      out.append('  '+l)
      for i in re.findall(r'\b([A-Z][A-Z0-9]*)(?=[\[\(])', l):
        (new if s==stage and stage<9 else old).add(i)
    old-=new
    out+=[CLASS_NEW,CLASS_OLD]
    if old: out.append('  class '+','.join(sorted(old))+' old')
    if new: out.append('  class '+','.join(sorted(new))+' new')
    columns.append({'id':sid,'src':'\n'.join(out)})
  cross=[[a,b,label,st==stage and stage<9] for st,a,b,label in CROSS if st<=stage]
  below=[{'id':node,'under':column,'src':'\n'.join(['flowchart TB','  '+source,CLASS_NEW,CLASS_OLD,f"  class {node} {'new' if st==stage else 'old'}"])}
    for st,node,source,column in BELOW if st<=stage]
  below_edges=[[a,b,direction,label,st==stage] for st,a,b,direction,label in BELOW_EDGES if st<=stage]
  return {'columns':columns,'cross':cross,'below':below,'belowEdges':below_edges}
print(json.dumps(build()))
