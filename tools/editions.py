"""Build the French and Spanish starter kits and render the shared offline picker."""
import csv
import io
import json
import re
from html import escape
from release import ROOT, catalog


def picker_html(template, lang, full, data):
    labels = json.loads((ROOT/'locales'/lang/'picker.json').read_text(encoding='utf-8'))
    labels.update(lang=lang, full=full, team=data.get('prefix','ai-team'),
                  suffix='' if lang=='en' else '-'+lang)
    # Substitute UI text before inserting the JSON. Only reviewed, plain text labels
    # appear in the JS string literals. No evaluation of catalog content.
    for key,value in labels.items():
        assert not any(char in value for char in ("'", '"', '<', '>', '\\', '\n'))
        template = template.replace('%%'+key.upper()+'%%',escape(value))
    assert re.findall('%%[A-Z]+%%',template)==['%%DATA%%']
    encoded=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    return template.replace('%%DATA%%',encoded)


def edition(lang, raw, template, oscar_files, package):
    root=ROOT/'locales'/lang
    def read(name):
        return (root/name).read_text(encoding='utf-8-sig')
    rows=json.loads(read('catalog.json'))['roles']
    text=json.loads(read('content.json'))
    names=catalog(lang)
    packs=names['packs']
    full_url=raw+packs['all']
    oscar={f:read(f) for f in oscar_files}
    friday=oscar['oscar-bookkeeper/practice/Friday.md']
    for item in ['transactions','documents']:
        assert oscar['oscar-bookkeeper/practice/'+item+'.csv'].strip() in friday
    guide=read('guide.md').replace('{full}',full_url)
    note='\n'+text['guideNote']+'\n'
    common={'templates/My-setup.md':text['setup']+'\n',
            'templates/Procedure-and-tests.md':text['procedure']+'\n'}
    extra={}
    for key,header in text['columns'].items():
        path='templates/'+key+'.csv'
        assert len(header.split(','))==len((ROOT/path).read_text(encoding='utf-8-sig').splitlines()[0].split(','))
        stream=io.StringIO()
        out=csv.writer(stream)
        out.writerow(header.split(','))
        if key=='Functions':
            for r in rows:
                out.writerow([r[k] for k in ('id','name','reviewer','trigger','input','task','human','handoff','measure')]
                             +['','','','Manual' if lang=='es' else 'Manuel'])
        target=extra if key in ('Functions','Jobs','Work-and-billing') else common
        target[path]='\ufeff'+stream.getvalue()
    roles=[]
    for row in rows:
        n=row['id']
        r={k:row[k] for k in ('id','name','trigger','task','human')}
        r['slug']=row['file'][:-4]
        if n=='09':
            r['role']=oscar['oscar-bookkeeper/Oscar.md']
            r['extras']=oscar
            case=friday.replace('## ','### ',1)
            key=oscar['oscar-bookkeeper/practice/Answer-key.md'].replace('## ','### ',1)
        else:
            r['role']=read('role.md').format(**row,task_lower=r['task'][0].lower()+r['task'][1:])
            case='\x60\x60\x60text\n'+text['exercise']+'\n'+row['case']+'\n\x60\x60\x60'
            key=row['key']
        for k,content in [('case',case),('key',key)]:
            r[k]='## '+n+' · '+r['name']+'\n\n'+content.strip()+'\n'
        roles.append(r)

    def files(picked):
        selection='\n'.join('- '+r['id']+' · '+r['name']+' — '+r['task'] for r in picked)
        result=common.copy()
        result['START-HERE.md']=guide.replace('{items}',selection)
        for role in picked:
            result['roles/'+role['slug']+'.md']=role['role']
            if role['id']=='09':
                result.update(oscar)
                result['START-HERE.md']+=note
        ch,ct,kh,kt=text['practice']
        result['practice/Cases.md']=ch+'\n'.join(r['case'] for r in picked)+'\n'+ct
        result['practice/Answer-key.md']=kh+'\n'.join(r['key'] for r in picked)+'\n'+kt
        return result

    for r in roles:
        package(r['slug'],files([r]),r['slug']+'.zip',alias=False)
    standalone={name.removeprefix('oscar-bookkeeper/'):content for name,content in oscar.items()}
    package('oscar-'+lang,standalone,packs['oscar'],alias=False)
    complete=files(roles) | extra
    for name in ['SETUP.md','Workspace.md','Business-setup.md']:
        complete[name]=read(name)
    complete['START-HERE.md']+='\n[Configuración](SETUP.md) · [Cuaderno](Service-Business-Workbook.pdf)\n' if lang=='es' else '\n[Configuration](SETUP.md) · [Cahier](Service-Business-Workbook.pdf)\n'
    complete['practice/One-job.md']=read('One-job.md')
    complete['Set-Me-Up.txt']=read('Set-Me-Up.txt').replace('{roles}', '\n'.join(r['id']+' · '+r['name'] for r in roles))
    pdf='Service-Business-Workbook.pdf'
    complete[pdf]=(root/pdf).read_bytes()
    package('all-'+lang,complete,packs['all'],alias=False)
    data=dict(lang=lang, prefix=text['name'],downloads=names,roles=roles,common=common,guide=guide,
              oscarNote=note,practice=text['practice'])
    html=picker_html(template,lang,full_url,data)
    package('picker',{'Choose-agents.html':html},packs['picker'],alias=False)
    return roles,names
