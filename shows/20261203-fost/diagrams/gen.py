import sys,re,json
stage=int(sys.argv[1])
G=[
 ('D','1 · Design',1,[
   (2,'P(["#quot;Build an API#quot;"]) --> A[AI agent]'),
   (2,'SR[(Skills Register)] -->|API skill| A'),
   (2,'ADR[/API Design Rules/] -->|loaded by the skill| A'),
   (3,'U["fa:fa-user Human"] <-->|Feedback| A'),
   (3,'A <-->|Search| SCR[(Schema Register)]'),
   (3,'A --> IN[/input.yaml/]'),
 ]),
 ('B','2 · Contract',4,[
   (4,'G[[OAS Generator]] --> O[/openapi.json/]'),
   (5,'O --> C[[DON Checker<br/>API Design Rules]]'),
   (5,'C -->|Invalid: agent fixes| O'),
   (8,'C -->|Valid| AR[(API Register)]'),
 ]),
 ('K','3 · Code',6,[
   (6,'T[/Codegen templates/] --> OG[[OpenAPI Generator]]'),
   (6,'OG --> SC[/Server code/] --> M([Mock API])'),
 ]),
 ('S','4 · Open source',7,[
   (7,'RD[[Repo Docs Generator]] --> RM[/README, LICENSE, .../]'),
   (7,'RD --> PC[/publiccode.yml/] --> C2[[DON Checker<br/>publiccode]]'),
   (7,'C2 -->|Invalid: agent fixes| PC'),
   (8,'C2 -->|Valid| OR[(OSS Register)]'),
 ]),
]
# Edges between columns: (stage, from node, to node). Drawn as overlay by render.py,
# because mermaid ignores a subgraph's direction as soon as a node links outside it.
CROSS=[(4,'IN','G',''),(6,'O','OG',''),(7,'K','S','')]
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
    out.append('  classDef new fill:#fde3c3,stroke:#e17000,stroke-width:3px,color:#000')
    out.append('  classDef old fill:#e6f0f8,stroke:#017bc6,color:#000')
    if old: out.append('  class '+','.join(sorted(old))+' old')
    if new: out.append('  class '+','.join(sorted(new))+' new')
    columns.append({'id':sid,'src':'\n'.join(out)})
  cross=[[a,b,label,st==stage and stage<9] for st,a,b,label in CROSS if st<=stage]
  return {'columns':columns,'cross':cross}
print(json.dumps(build()))
