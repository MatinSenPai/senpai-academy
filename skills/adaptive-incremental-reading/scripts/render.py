"""Build an offline AIR reading edition from UTF-8 JSON. Uses Python 3.9+."""
from pathlib import Path
from html import escape
import json, re, base64, argparse, hashlib

def check(ok,msg):
    if not ok: raise ValueError(msg)

def string(s):
    check(isinstance(s,str) and s.strip(),'Missing text')
    return s.strip()

def fmt(s):
    s=string(s)
    check('↗' not in s and not re.search(r'https?://|\[[^\]]+\]\(',s),'Move source links out of prose')
    # A backtick pair isolates the entire phrase including punctuation.
    bits=s.split('`')
    check(len(bits)%2,'Unpaired backtick: '+s[:60])
    return ''.join('<bdi dir="ltr">'+escape(t)+'</bdi>' if i%2 else escape(t) for i,t in enumerate(bits))

def details(label,body,kind=''):
    return f'<details class="{kind}"><summary>{label}</summary>{body}</details>'

def concept_map(spec, first):
    """Link every first-level topic exactly once in the opening diagram."""
    root=string(spec['root'])
    insight=string(spec['insight'])
    groups=spec['groups']
    check(isinstance(groups,list) and groups,'Missing map groups')
    check(isinstance(first,list) and first,'Empty level')
    nodes={string(u['id']):u for u in first}
    covered=set()
    branches=[]
    for group in groups:
        label=string(group['title'])
        members=group['units']
        check(isinstance(members,list) and members,'Empty map branch')
        links=[]
        for uid in members:
            uid=string(uid)
            check(re.fullmatch('[a-z][a-z0-9-]*',uid) and uid in nodes and uid not in covered,
                  'Unknown or repeated map unit '+uid)
            covered.add(uid)
            unit=nodes[uid]
            links.append(f'<li><a href="#unit-{uid}">{fmt(unit["title"])}</a>'
                         f'<small>{fmt(unit["delta"])}</small></li>')
        branches.append('<li><strong dir="auto">'+escape(label)+'</strong><ul>'+''.join(links)+'</ul></li>')
    check(covered==nodes.keys(),'Map must cover each first-level unit once')
    return (f'<section class="map" aria-label="نقشهٔ مفهومی"><h2 id="level-1" dir="auto">{escape(root)}</h2>'
            f'<p>{fmt(insight)}</p><ul class="tree">'+''.join(branches)+'</ul></section>')

def block(b,root):
    if isinstance(b,str): return '<p>'+fmt(b)+'</p>'
    check(isinstance(b,dict) and len(b)==1,'Expected one block key')
    k,v=next(iter(b.items()))
    if k=='code':
        string(v)
        return '<pre dir="ltr"><code>'+escape(v)+'</code></pre>'
    if k in ('ul','ol'):
        check(isinstance(v,list) and v,'Empty list')
        return f'<{k}>'+''.join('<li>'+fmt(x)+'</li>' for x in v)+f'</{k}>'
    if k=='table':
        check(isinstance(v,list) and len(v)>1 and all(isinstance(row,list) and len(row)==len(v[0])>0 for row in v),'Uneven table')
        def row(values,tag): return '<tr>'+''.join(f'<{tag}>'+fmt(x)+f'</{tag}>' for x in values)+'</tr>'
        return '<div class="table"><table><thead>'+row(v[0],'th')+'</thead><tbody>'+''.join(row(x,'td') for x in v[1:])+'</tbody></table></div>'
    if k=='image':
        path=(root/string(v['file'])).resolve()
        check(path.is_relative_to(root),'Image must be inside the input directory')
        mime={'.png':'png','.jpg':'jpeg','.jpeg':'jpeg','.webp':'webp','.svg':'svg+xml'}.get(path.suffix.lower())
        check(mime,'Use a local PNG, JPG, WebP or static SVG')
        data=path.read_bytes()
        if mime=='svg+xml':
            check(not re.search(rb'<script|<!ENTITY|<foreignObject|@import|(?:href|src)\s*=\s*["\'](?!#)|url\(\s*[^#]|\son\w+\s*=',data,re.I),'Use a standalone static diagram')
        label={'source':'تصویر کتاب','redrawn':'بازطراحی از کتاب','ai':'تصویر تکمیلی هوش مصنوعی'}[v['origin']]
        src=base64.b64encode(data).decode()
        alt=escape(string(v['alt']))
        return f'<figure><img loading="lazy" src="data:image/{mime};base64,{src}" alt="{alt}"><figcaption>'+fmt(v['caption'])+' · '+label+'</figcaption></figure>'
    raise ValueError('Unknown block '+k)

def render(d,root):
    levels=d['levels']
    check(isinstance(levels,list) and levels,'Missing levels')
    title=fmt(d['title'])
    overview=concept_map(d['map'],levels[0]['units']) if 'map' in d else ''
    nav,sections,refs,seen,known,units=[],[],[],set(),set(),{}
    for i,level in enumerate(levels,1):
        name=fmt(level['title'])
        check(isinstance(level['units'],list) and level['units'],'Empty level')
        nav.append(f'<a href="#level-{i}">{name}</a>')
        topics=set()
        mapped=bool(overview) and i==1
        section='<section class="examples">' if mapped else f'<section><h2 id="level-{i}">{name}</h2>'
        for u in level['units']:
            uid=string(u['id'])
            check(re.fullmatch('[a-z][a-z0-9-]*',uid) and uid not in units,'Invalid/repeated unit '+uid)
            topic=string(u['topic'])
            check(topic not in topics,'Repeated topic in level '+str(i)+': '+topic)
            topics.add(topic)
            h=fmt(u['title'])
            intro=fmt(u['delta'])
            check(intro not in seen and ' '.join(u['delta'].lower().split()) not in known,'Repeated contribution '+uid)
            known.add(' '.join(u['delta'].lower().split()))
            seen.add(intro)
            check(isinstance(u['source'],list) and u['source'],'Missing source for '+uid)
            refs.append('<li><strong>'+h+'</strong> — '+'، '.join(escape(string(x)) for x in u['source'])+'</li>')
            check(isinstance(u['blocks'],list) and u['blocks'],'Missing body '+uid)
            section+=f'<article id="unit-{uid}" data-topic="{escape(topic)}">'
            section+=f'<details><summary>{h}</summary>' if mapped else f'<h3>{h}</h3>'
            deps=[]
            for prev in u.get('requires',[]):
                check(prev in units,'Missing or forward prerequisite '+prev)
                deps.append(f'<a href="#unit-{prev}">'+units[prev]+'</a>')
            if deps or u.get('recap'):
                section+=details('یادآوری کوتاه',('<p>'+fmt(u['recap'])+'</p>' if u.get('recap') else '')+' · '.join(deps))
            section+='<p class="lead">'+intro+'</p>'
            for b in u['blocks']:
                if isinstance(b,str):
                    key=' '.join(b.lower().split())
                    check(key not in known,'Repeated paragraph '+uid)
                    known.add(key)
                section+=block(b,root)
            if u.get('extra'):
                section+=details('توضیح تکمیلی هوش مصنوعی',''.join(block(b,root) for b in u['extra']),'extra')
            section+='<footer hidden><button data-mark="read">خواندم</button><button data-mark="known">از قبل می‌دانستم</button><button data-mark="review">مرور بعدی</button></footer>'
            section+=('</details>' if mapped else '')+'</article>'
            units[uid]=h
        sections.append(section+'</section>')
    if overview:
        sections[0]=details('مثال‌های کوتاه',sections[0],'first-level')
    end=''
    for x in d.get('companion',[]):
        end+=details(fmt(x['title']),''.join(block(b,root) for b in x['blocks']))
    end+=details('منابع و محدودهٔ مطالعه','<ol>'+''.join(refs)+'</ol>','sources')
    key=hashlib.sha256((d['title']+'|'+d['scope']+'|'+','.join(units)).encode()).hexdigest()[:24]
    values=dict(TITLE=title,PLAIN=escape(d['title'].replace('`','')),KEY=key,SCOPE=fmt(d['scope']),NAV=''.join(nav),MAP=overview,BODY=''.join(sections)+end)
    template=(Path(__file__).resolve().parents[1]/'assets'/'reader.html').read_text(encoding='utf8')
    return re.sub(r'@@([A-Z]+)@@',lambda m:values[m[1]],template)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('output',type=Path)
    args=p.parse_args()
    check(args.output.suffix.lower()=='.html' and args.output.resolve()!=args.input.resolve(),'Choose a separate .html output')
    result=render(json.loads(args.input.read_text(encoding='utf8')),args.input.resolve().parent)
    args.output.write_text(result,encoding='utf8')
    print('Rendered',result.count('<article '),'units')
