"""Independent structural/content checks; not a substitute for EPUBCheck or reader QA."""
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit, unquote
import hashlib
import json
import posixpath
import re
import xml.etree.ElementTree as ET
import zipfile

ROOT=Path(__file__).resolve().parents[1]
NS={'opf':'http://www.idpf.org/2007/opf','x':'http://www.w3.org/1999/xhtml'}


def main():
    cfg=json.loads((ROOT/'edition.json').read_text(encoding='utf-8'))
    expected=set(cfg['chapters'])
    assert expected=={p.name for p in (ROOT/'manuscript').glob('*.md')}, 'Unpublished or missing manuscript'
    assert len(expected)==len(cfg['chapters']), 'Duplicate chapter'
    for name in cfg['chapters']:
        text=(ROOT/'manuscript'/name).read_text(encoding='utf-8')
        assert not re.search(r'https?://|www\.',text,re.I), f'Reader URL: {name}'
        assert len(re.findall(r'^# ',text,re.M))==1, f'Chapter title: {name}'
    appendix=(ROOT/'manuscript/appendix-c-reading-and-experiments.md').read_text(encoding='utf-8')
    example=(ROOT/'examples/intent_lab.py').read_text(encoding='utf-8')
    assert f'```python\n{example}```' in appendix, 'Embedded example differs from executable source'
    with zipfile.ZipFile(ROOT/'dist/microduck-first-steps-v0.1.1.epub') as z:
        infos=z.infolist()
        assert infos[0].filename=='mimetype' and infos[0].compress_type==zipfile.ZIP_STORED
        assert z.read('mimetype')==b'application/epub+zip'
        names=set(z.namelist())
        assert len(names)==len(z.namelist()), 'Duplicate ZIP member'
        assert not any('..' in PurePosixPath(n).parts or n.startswith('/') for n in names)
        opf=ET.fromstring(z.read('OEBPS/package.opf'))
        manifest={i.attrib['id']:i.attrib for i in opf.findall('opf:manifest/opf:item',NS)}
        assert all('OEBPS/'+i['href'] in names for i in manifest.values())
        spine=[i.attrib['idref'] for i in opf.findall('opf:spine/opf:itemref',NS)]
        assert all(i in manifest for i in spine)
        actual=[manifest[i]['href'] for i in spine if i.startswith('c') and i!='cover']
        assert actual==[Path(n).stem+'.xhtml' for n in cfg['chapters']], 'Spine order mismatch'
        xmls={n:ET.fromstring(z.read(n)) for n in names if n.endswith(('.xhtml','.xml','.opf','.ncx'))}
        anchors={n:{e.attrib['id'] for e in root.iter() if 'id' in e.attrib} for n,root in xmls.items()}
        for name,root in xmls.items():
            for element in root.iter():
                if element.tag.endswith('img'):
                    assert element.attrib.get('alt'), f'Missing image alt: {name}'
                for key in ('href','src'):
                    target=element.attrib.get(key)
                    if not target:
                        continue
                    url=urlsplit(target)
                    if url.scheme:
                        assert name=='OEBPS/rights.xhtml', f'Remote reference outside notices: {name}'
                        continue
                    dest=posixpath.normpath(posixpath.join(posixpath.dirname(name),unquote(url.path))) if url.path else name
                    assert dest in names, f'Broken reference: {name} -> {dest}'
                    if url.fragment:
                        assert unquote(url.fragment) in anchors.get(dest,set()), 'Broken anchor'
        nav=xmls['OEBPS/nav.xhtml']
        assert [a.attrib['href'] for a in nav.findall('.//x:a',NS)]==['cover.xhtml']+actual+['rights.xhtml']
        rights=xmls['OEBPS/rights.xhtml']
        notices=[p.text for p in rights.findall('.//x:pre',NS)]
        assert notices==[(ROOT/'assets/community/fanhao375'/p).read_text(encoding='utf-8') for p in ['LICENSE','NOTICE.md']], 'Notice altered'
        for asset in [n for n in names if n.startswith('OEBPS/assets/')]:
            assert z.read(asset)==(ROOT/asset.removeprefix('OEBPS/')).read_bytes(), 'Image differs from source'
        for name in cfg['chapters']:
            source=(ROOT/'manuscript'/name).read_text(encoding='utf-8')
            rendered=''.join(xmls['OEBPS/'+Path(name).stem+'.xhtml'].itertext())
            # Every narrative paragraph must survive conversion; image alt is an attribute.
            for paragraph in re.split(r'\n\s*\n',source):
                if paragraph.startswith(('![','```')):
                    continue
                text=re.sub(r'(?m)^#{1,6} ','',paragraph).replace('**','').replace('*','').replace('`','')
                text=re.sub(r'(?m)^\d+\. ','',text)
                assert re.sub(r'\s+','',text) in re.sub(r'\s+','',rendered), f'Content omitted: {name}: {text[:30]}'
    html=(ROOT/'dist/microduck-first-steps-v0.1.1.html').read_text(encoding='utf-8')
    ids=re.findall(r'\bid="([^"]+)"',html)
    assert len(ids)==len(set(ids)), 'Duplicate HTML anchor'
    assert all(a in ids for a in re.findall(r'href="#([^"]+)"',html))
    assert not re.search(r'<script|(?:src|href)="https?://',html.split('<section id="rights">')[0]), 'Remote runtime resource'
    report=json.loads((ROOT/'dist/build-report.json').read_text(encoding='utf-8'))
    for name,info in report['outputs'].items():
        assert hashlib.sha256((ROOT/'dist'/name).read_bytes()).hexdigest()==info['sha256']
    print('PASS: ordered full manuscript, no reader URLs, ZIP/XML, manifest/spine/nav, resources, paragraphs, notices, HTML anchors, output hashes')
    print('Scope: structural/content validation only; not EPUBCheck, hardware, or e-reader device certification.')


if __name__=='__main__':
    main()
