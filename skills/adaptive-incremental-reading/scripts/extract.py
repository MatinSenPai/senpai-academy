"""Extract study material with stable source locations. No network or document scripts."""
import argparse, json, re, subprocess, zipfile, posixpath
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
from html.parser import HTMLParser

class Chapter(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.images, self.skip = [], [], 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('script','style','head'): self.skip += 1
        if self.skip: return
        if tag in ('p','div','br','tr','li','pre','h1','h2','h3','h4','blockquote'): self.out.append('\n')
        if tag in ('td','th'): self.out.append('\t')
        if tag in ('svg','img','image'):
            self.images.append(a.get('src') or a.get('href') or a.get('xlink:href') or 'inline')
            self.out.append('\n[figure %d %s]\n' % (len(self.images),a.get('alt','')))
    def handle_endtag(self, tag):
        if tag in ('script','style','head'): self.skip = max(0,self.skip-1)
    def handle_data(self, data):
        if not self.skip: self.out.append(data)

def epub(path):
    with zipfile.ZipFile(path) as z:
        def read(key):
            if z.getinfo(key).file_size > 32*1024*1024: raise ValueError('Oversized EPUB entry '+key)
            return z.read(key)
        root = ET.fromstring(read('META-INF/container.xml')).find('.//{*}rootfile').get('full-path')
        pkg = ET.fromstring(read(root))
        items = {x.get('id'):x.get('href') for x in pkg.findall('.//{*}manifest/{*}item')}
        for ref in pkg.findall('.//{*}spine/{*}itemref'):
            href = items[ref.get('idref')]
            key = posixpath.normpath(posixpath.join(posixpath.dirname(root),unquote(urlsplit(href).path)))
            h = Chapter()
            h.feed(read(key).decode('utf-8-sig',errors='replace'))
            h.close()
            yield key, ''.join(h.out), h.images

def parts(path):
    typ = path.suffix.lower()
    if typ == '.epub': yield from epub(path)
    elif typ == '.pdf':
        raw = subprocess.check_output(['pdftotext','-layout','-enc','UTF-8',str(path),'-']).decode('utf8')
        pages = raw.split('\f')
        if not pages[-1].strip(): pages.pop()
        for n, page in enumerate(pages,1): yield 'PDF '+str(n), page, []
    elif typ in ('.txt','.md'):
        lines = path.read_text(encoding='utf-8-sig').splitlines()
        for i in range(0,len(lines),160):
            yield f'lines {i+1}–{min(len(lines),i+160)}','\n'.join(lines[i:i+160]),[]
    else: raise ValueError('Use a PDF, EPUB, UTF-8 TXT or Markdown file')

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('folder',type=Path)
    a=p.parse_args()
    a.folder.mkdir(parents=True,exist_ok=False)
    records=[]
    for i,(loc,content,imgs) in enumerate(parts(a.source.resolve()),1):
        dest = a.folder/f'{i:05}.txt'
        dest.write_text(content,encoding='utf8')
        flags=[]
        if len(content.strip())<80 or '\ufffd' in content: flags.append('inspect extraction')
        if imgs or re.search(r'\b(fig(?:ure)?\.?|table)\s*\d|شکل|جدول',content,re.I): flags.append('inspect visuals')
        records.append(dict(file=dest.name,locator=loc,characters=len(content.strip()),images=imgs,flags=flags))
    if not records: raise ValueError('Empty extraction')
    (a.folder/'manifest.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
    print(len(records),'source units;',sum(bool(x['flags']) for x in records),'flagged. Inspect originals for unmarked figures too.')
if __name__=='__main__': main()
