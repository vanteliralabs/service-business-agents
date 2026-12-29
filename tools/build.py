"""Build the public downloads from the editable kit using only Python's standard library."""
from pathlib import Path
from release import KITS, assets, catalog, download_root
import csv, io, re, zipfile, sys
from editions import edition, picker_html
ROOT=Path(__file__).resolve().parents[1]
BASE='https://github.com/vanteliralabs/service-business-agents'
RAW=BASE+'/raw/refs/heads/main/downloads/by-role/'
LINKS=download_root(RAW)
DEST=ROOT/'downloads'
KITS.mkdir(parents=True,exist_ok=True)
names=catalog()
packs=names['packs']
CHECK='--check' in sys.argv
def read(name):return (ROOT/name).read_text(encoding='utf-8-sig')
def emit(name,contents):
    if isinstance(contents,str): contents=contents.encode('utf-8')
    path=ROOT/name
    if CHECK:
        if not path.is_file() or path.read_bytes()!=contents:raise SystemExit('Rebuild '+str(path.relative_to(ROOT)))
    else: path.write_bytes(contents)
ids=[f'{i:02d}' for i in range(1,13)]
rows=list(csv.reader(io.StringIO(read('templates/Functions.csv'))))
assert [r[0] for r in rows[1:]]==ids
assert all(len(r)==len(rows[0]) for r in rows)
def parse(name):
    data=read('practice/'+name+'.md')
    pieces=re.split(r'(?m)(?=^## )',data)
    assert len(pieces)==14
    assert [x[3:5] for x in pieces[1:-1]]==ids
    return pieces[0],dict(zip(ids,pieces[1:-1])),pieces[-1]
# Only these reviewed files from the standalone FDO Academy kit belong in public downloads.
oscar_files=['oscar-bookkeeper/'+name for name in [
    'START-HERE.md','Oscar.md','My-setup.md','practice/Friday.md',
    'practice/Answer-key.md','practice/transactions.csv','practice/documents.csv']]
with zipfile.ZipFile(DEST/'oscar-bookkeeper.zip') as src:
    assert sorted(src.namelist())==sorted(oscar_files) and src.testzip() is None
    for path in oscar_files:
        (ROOT/path).parent.mkdir(exist_ok=True,parents=True)
        emit(path,src.read(path))
oscar={f:read(f) for f in oscar_files}
emit('roles/09-receipt-review.md',oscar['oscar-bookkeeper/Oscar.md'])
for sheet,source in [('Cases','Friday'),('Answer-key','Answer-key')]:
    target='practice/'+sheet+'.md'
    content=read(target)
    nested=re.sub(r'^## ', '### ',oscar['oscar-bookkeeper/practice/'+source+'.md'].strip(),flags=re.M)
    section='## 09 · Oscar · Bookkeeping\n\n'+nested+'\n\n'
    emit(target,content[:content.index('## 09 ·')]+section+content[content.index('## 10 ·'):])
cases=parse('Cases')
keys=parse('Answer-key')
roles={}
for row in rows[1:]:
    n,label,reviewer,trigger,source,output,human,*_=row
    path,=(ROOT/'roles').glob(n+'-*.md')
    prompt=read(path)
    assert all(label in item for item in [prompt,cases[1][n],keys[1][n]])
    if n=='09':
        assert 'Never post' in prompt and 'could not check' in prompt
        assert 'No records changed. Nothing sent.' in prompt
    else:
        assert 'Never send' in prompt and 'COULD NOT CHECK' in prompt
    assert 'Practice only.' in cases[1][n] and 'Practice only.' not in prompt
    roles[n]=dict(id=n,name=label,trigger=trigger,task=output,human=human,slug=path.stem,role=prompt,
        case=cases[1][n].strip()+'\n',key=keys[1][n].strip()+'\n')
main_files=['START-HERE.md','SETUP.md','Workspace.md','Business-setup.md','Service-Business-Workbook.pdf','Set-Me-Up.txt','practice/One-job.md','practice/Cases.md','practice/Answer-key.md']
common=['templates/'+i for i in ['Agent-register.csv','My-setup.md','Open-items.csv','Procedure-and-tests.md','Run-log.csv','Decision-log.csv']]
full=main_files+oscar_files+common+['templates/'+i for i in ['Functions.csv','Jobs.csv','Work-and-billing.csv']]+['roles/'+r['slug']+'.md' for r in roles.values()]
assert all((ROOT/p).is_file() for p in full)
one_guide="""# Your selected service business agents

Start with one job. Open Markdown files in a text editor. These files are instructions for an AI assistant and templates for a person to use privately.

## Your selection

{items}

## Set up one role

1. Open the matching file in the roles folder. Copy its contents into a fresh approved chat with tools and connections off. Each role works independently.
2. Paste only that role’s fictional practice block from practice/Cases.md into the next message. Keep the answer key out of the chat.
3. Check the result against practice/Answer-key.md yourself. Repeat with a missing source, a duplicate and a conflicting approval. Fix any errors before using the role.
4. Start a fresh private chat with the same instructions and say “Set me up one question at a time.” Save the approved settings in your private copy of templates/My-setup.md.
5. Fill in the procedure, name the reviewer, and note the version in the agent register. A person decides what to do, records the result, and passes the evidence to the next person. If a role is missing, keep that step manual.
6. Try one approved, sanitized example. Compare the outcome with the manual check. Log the time and unresolved IDs. Repeat these steps separately for each selected role.

Leave connections off. Keep client data and filled templates private. The files do not create background tasks, send messages, book work, approve anything or move money.

[Browse the full kit]("""+BASE+""") · [Get the complete setup]("""+RAW+packs['all']+""")
"""
oscar_note="""
## Oscar · Role 09

Open [Oscar’s setup guide](oscar-bookkeeper/START-HERE.md) for the full bookkeeping kit, including a private settings card and two practice CSVs. Use the pasted Friday case or the CSVs once. The matching role file contains the same instructions.
"""
def package(stem,files,archive_name,alias=True):
    # Keep old raw URLs as aliases. Publish only the named copies in releases.
    folder=archive_name[:-4] if stem not in ('picker','all-roles') else stem
    result=io.BytesIO()
    with zipfile.ZipFile(result,'w') as z:
        for filename,content in sorted(files.items()):
            entry=zipfile.ZipInfo('service-business-'+folder+'/'+filename,date_time=(2026,1,1,0,0,0))
            entry.compress_type=zipfile.ZIP_STORED
            entry.external_attr=0o100644<<16
            z.writestr(entry,content)
    with zipfile.ZipFile(result) as z:assert z.testzip() is None
    emit(KITS/archive_name,result.getvalue())
    if alias: emit(DEST/(stem+'.zip'),result.getvalue())
emit(KITS/packs['oscar'],(DEST/'oscar-bookkeeper.zip').read_bytes())
package('all-roles',{f:(ROOT/f).read_bytes() for f in full},packs['all'])
for n,r in roles.items():
    files={f:read(f) for f in common}
    if n=='09':
        files.update(oscar)
        r['extras']=oscar
    files['START-HERE.md']=one_guide.replace('{items}','- '+n+' · '+r['name']+' — '+r['task'])
    if n=='09': files['START-HERE.md']+=oscar_note
    files['roles/'+r['slug']+'.md']=r['role']
    files['practice/Cases.md']=cases[0]+r['case']+'\n'+cases[2]
    files['practice/Answer-key.md']=keys[0]+r['key']+'\n'+keys[2]
    package(r['slug'],files,names['roles'][n]['file'])
data={'downloads':names,'roles':list(roles.values()),'common':{f:read(f) for f in common},'guide':one_guide,'oscarNote':oscar_note,
      'practice':[cases[0],cases[2],keys[0],keys[2]]}
picker=picker_html(read('tools/picker.html'),'en',RAW+packs['all'],data)
package('picker',{'Choose-agents.html':picker},packs['picker'])
lines=['| Role | What it helps you do | Get this role |','|---|---|---|']
for n,r in roles.items():
    lines.append(f"| [{n} · {r['name']}](roles/{r['slug']}.md) | {r['task']} | [Download ZIP]({LINKS}{names['roles'][n]['file']}) |")
editions=[]
for lang,title,all_label,pick_label in [('es','Español','Equipo completo','Selector sin conexión'),('fr','Français','Trousse complète','Sélecteur hors ligne')]:
    translated,download=edition(lang,RAW,read('tools/picker.html'),oscar_files,package)
    shared=download['packs']
    intro=('Abra START-HERE.md para empezar. [Ver el equipo y las seis funciones previstas](https://vantelira.com/es/equipo-ia/#preview).' if lang=='es' else 'Ouvrez START-HERE.md pour commencer. [Voir l’équipe et les six rôles prévus](https://vantelira.com/fr/equipe-ia/#preview).')
    editions.extend(['## '+title,'',intro,'',f"[{all_label}]({LINKS}{shared['all']}) · [{pick_label}]({LINKS}{shared['picker']}) · [Oscar]({LINKS}{shared['oscar']})",''])
    for r in translated:
        editions.append(f"- [{r['id']} · {r['name']}]({LINKS}{r['slug']}.zip) — {r['task']}")
    editions.append('')
template=read('tools/README.template.md').replace('%%ROLES%%','\n'.join(lines)).replace('%%EDITIONS%%','\n'.join(editions))
for key,filename in packs.items():
    template=template.replace('%%'+key.upper()+'%%',LINKS+filename)
assert '%%' not in template
emit('README.md',template)
assert {p.name for p in KITS.iterdir()}==set(assets())
assert {p.name for p in DEST.glob('*.zip')}=={r['slug']+'.zip' for r in roles.values()}|{'all-roles.zip','picker.zip','oscar-bookkeeper.zip'}
for p in [ROOT/'README.md']+[ROOT/f for f in full if f.endswith('.md')]:
    for link in re.findall(r'\]\(([^)]+)\)',read(p)):
        if link.startswith((RAW,LINKS)):assert (KITS/link.split('/')[-1]).is_file()
        elif link.endswith('/') and not link.startswith('https:'):assert (p.parent/link).is_dir(),(p,link)
        elif not link.startswith(('https:', '#')):assert (p.parent/link).is_file(),(p,link)
print('Checked 45 ZIPs across English, French and Spanish, including all 12 roles per edition.')
