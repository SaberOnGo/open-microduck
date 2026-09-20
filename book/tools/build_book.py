"""Build the reader manuscript into an EPUB 3 and a standalone HTML preview.

Requires Python-Markdown. Does not fetch resources or execute manuscript code.
The ordered manuscript list in edition.json is the publication boundary.
"""
from pathlib import Path
from html import escape
import base64
import hashlib
import json
import mimetypes
import re
import zipfile
import xml.etree.ElementTree as ET
import markdown

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / 'dist'
CSS = '''
html { color: #243330; background: #fffdf8; }
body { font-family: "Noto Serif CJK SC", "Source Han Serif SC", "Microsoft YaHei", serif;
       line-height: 1.95; margin: 5%; overflow-wrap: anywhere; }
main, section.chapter, nav, .front, .rights { max-width: 39em; margin: 0 auto; }
h1, h2, h3 { line-height: 1.45; color: #173b35; font-family: sans-serif; }
h1 { font-size: 1.8em; margin: 1.6em 0 1.1em; }
h2 { font-size: 1.3em; margin-top: 2em; }
p { margin: 1em 0; text-align: justify; }
a { color: #97502b; text-decoration: underline; }
img { display: block; max-width: 100%; height: auto; margin: 1.4em auto; }
.cover { width: 100%; max-width: 28em; margin: 1em auto 3em; }
em { font-style: normal; color: #53625a; font-size: 0.92em; }
pre { white-space: pre-wrap; overflow-wrap: anywhere; background: #edf0e8;
      padding: 1em; border-left: 0.2em solid #a65331; font-size: 0.83em; }
code { overflow-wrap: anywhere; }
li { margin-bottom: 0.5em; }
.chapter { padding-top: 1em; margin-bottom: 5em; break-before: page; }
.book-nav { border-top: 1px solid #bdc5b7; padding: 1em 0; font-size: 0.85em; }
.kicker { color: #97502b; letter-spacing: 0.12em; }
.rights { break-before: page; }
@media (max-width: 500px) { body { margin: 6%; font-size: 17px; }
  h1 { font-size: 1.55em; } h2 { font-size: 1.2em; } }
@media print { html { background: white; color: black; }
  body { font-size: 11pt; margin: 0; } .book-nav { display: none; }
  img, pre { break-inside: avoid; } h1,h2,h3 { break-after: avoid; } }
'''


def xhtml(title, body):
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" '
            'xmlns:epub="http://www.idpf.org/2007/ops" lang="zh-CN" xml:lang="zh-CN">'
            f'<head><title>{escape(title)}</title><link rel="stylesheet" '
            f'type="text/css" href="style.css" /></head><body>{body}</body></html>')


def main():
    cfg = json.loads((ROOT/'edition.json').read_text(encoding='utf-8'))
    DIST.mkdir(exist_ok=True)
    chapters = []
    assets = {'assets/original/cover.png': (ROOT/'assets/original/cover.png').read_bytes()}
    for index, name in enumerate(cfg['chapters']):
        path = ROOT/'manuscript'/name
        source = path.read_text(encoding='utf-8')
        if re.search(r'https?://|www\.', source, re.I):
            raise ValueError(f'URL in reader manuscript: {name}')
        title = source.splitlines()[0].removeprefix('# ')
        body = markdown.markdown(source, extensions=['fenced_code', 'tables'], output_format='xhtml')

        def image_rewrite(match):
            local = (path.parent/match[1]).resolve()
            if not local.is_relative_to(ROOT/'assets'):
                raise ValueError(f'Image outside book assets: {local}')
            relative = local.relative_to(ROOT).as_posix()
            assets[relative] = local.read_bytes()
            return f'src="{relative}"'

        body = re.sub(r'src="([^"]+)"', image_rewrite, body)
        # Internal links are deliberately chapter-level in the first edition.
        body = re.sub(r'href="([^"#]+)\.md"', r'href="\1.xhtml"', body)
        chapters.append((f'c{index:02d}', Path(name).stem+'.xhtml', title, body))

    cover = ('<section class="front"><p class="kicker">OPENMICRODUCK / READING EDITION</p>'
             f'<h1>{escape(cfg["title"])}</h1><p>{escape(cfg["subtitle"])}</p>'
             '<img class="cover" src="assets/original/cover.png" '
             'alt="文字封面：让小鸭子迈出第一步，全章试读初稿 v0.1.1" />'
             f'<p>{escape(cfg["edition"])}</p><p>独立、非官方作品。'
             '本版不是整机复现已经通过的操作手册；证据边界见附录 F。</p></section>')
    rights = ('<section class="rights"><h1>图片与素材声明</h1>'
              '<p>图 2-2 和图 4-2 来自 fanhao375/microduck-replica 项目，'
              '固定提交 912a685684d9765c54c8296d203caa6de546a0a7。'
              '原图未修改，沿用 CC BY-NC-SA 4.0；图题含署名和使用边界。'
              '本版用于非商业研究，尚未取得额外商业出版授权。</p>'
              '<p>来源与许可地址仅保留在本声明，不属于采购清单。'
              '原创文字和概念图尚未另行选择再利用许可。</p>'
              '<p>图 2-2 原路径：assembly-drawings/06_爆炸图_四分之三.png；'
              '图 4-2 原路径：build-log/photos/2026-09-13-飞特版装机-正面.jpg。</p>'
              '<p>固定来源：<a href="https://github.com/fanhao375/microduck-replica/tree/'
              '912a685684d9765c54c8296d203caa6de546a0a7">microduck-replica 图片来源版本</a>。</p>')
    for name in ['LICENSE', 'NOTICE.md']:
        value = (ROOT/'assets/community/fanhao375'/name).read_text(encoding='utf-8')
        rights += f'<h2>来源项目原始 {escape(name)}</h2><pre>{escape(value)}</pre>'
    rights += '</section>'
    nav_entries = [('cover.xhtml', '书名页')]+[(c[1], c[2]) for c in chapters]+[('rights.xhtml', '图片与素材声明')]
    toc = '<nav epub:type="toc" id="toc"><h1>目录</h1><ol>'
    toc += ''.join(f'<li><a href="{href}">{escape(title)}</a></li>' for href,title in nav_entries)
    toc += '</ol></nav>'
    files = {'OEBPS/style.css': CSS.encode(), 'OEBPS/cover.xhtml': xhtml(cfg['title'], cover).encode(),
             'OEBPS/nav.xhtml': xhtml('目录', toc).encode(),
             'OEBPS/rights.xhtml': xhtml('图片与素材声明', rights).encode()}
    manifest = [('style', 'style.css', 'text/css', ''),
                ('cover', 'cover.xhtml', 'application/xhtml+xml', ''),
                ('nav', 'nav.xhtml', 'application/xhtml+xml', 'nav'),
                ('rights', 'rights.xhtml', 'application/xhtml+xml', '')]
    spine = ['cover', 'nav']
    for i,(ident, filename, title, body) in enumerate(chapters):
        next_href = chapters[i+1][1] if i+1<len(chapters) else 'rights.xhtml'
        footer = ('<p class="book-nav"><a href="nav.xhtml">返回目录</a> · '
                  f'<a href="{next_href}">继续阅读</a> · '
                  '<a href="references.xhtml">参考资料</a></p>')
        files['OEBPS/'+filename] = xhtml(title, '<section class="chapter">'+body+footer+'</section>').encode()
        manifest.append((ident, filename, 'application/xhtml+xml', ''))
        spine.append(ident)
    spine.append('rights')
    for index,(path, data) in enumerate(sorted(assets.items())):
        files['OEBPS/'+path] = data
        media = mimetypes.guess_type(path)[0]
        manifest.append((f'image{index}', path, media,
                         'cover-image' if path.endswith('/cover.png') else ''))
    # EPUB 2-style NCX is included for older reading systems in addition to EPUB 3 nav.
    ncx = ('<?xml version="1.0" encoding="utf-8"?>'
           '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
           f'<head><meta name="dtb:uid" content="{cfg["identifier"]}" /></head>'
           f'<docTitle><text>{escape(cfg["title"])}</text></docTitle><navMap>')
    for i,(href,title) in enumerate(nav_entries,1):
        ncx += (f'<navPoint id="n{i}" playOrder="{i}"><navLabel><text>{escape(title)}'
                f'</text></navLabel><content src="{href}" /></navPoint>')
    files['OEBPS/toc.ncx'] = (ncx+'</navMap></ncx>').encode()
    manifest.append(('ncx', 'toc.ncx', 'application/x-dtbncx+xml', ''))
    opf = ('<?xml version="1.0" encoding="utf-8"?>'
           '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="book-id">'
           '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
           f'<dc:identifier id="book-id">{cfg["identifier"]}</dc:identifier>'
           f'<dc:title>{escape(cfg["title"])}</dc:title><dc:language>zh-CN</dc:language>'
           f'<dc:creator>{escape(cfg["creator"])}</dc:creator>'
           f'<dc:description>{escape(cfg["edition"])}</dc:description>'
           '<dc:rights>Community images: CC BY-NC-SA 4.0. Original text: no reuse license selected.</dc:rights>'
           f'<meta property="dcterms:modified">{cfg["modified"]}</meta></metadata><manifest>')
    for ident,href,media,props in manifest:
        prop = f' properties="{props}"' if props else ''
        opf += f'<item id="{ident}" href="{href}" media-type="{media}"{prop} />'
    opf += '</manifest><spine toc="ncx">'+''.join(f'<itemref idref="{i}" />' for i in spine)+'</spine></package>'
    files['OEBPS/package.opf'] = opf.encode()
    files['META-INF/container.xml'] = (b'<?xml version="1.0" encoding="utf-8"?>'
        b'<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0">'
        b'<rootfiles><rootfile full-path="OEBPS/package.opf" '
        b'media-type="application/oebps-package+xml" /></rootfiles></container>')
    for name, data in files.items():
        if name.endswith(('.xml', '.xhtml', '.opf', '.ncx')):
            ET.fromstring(data)
    epub_path = DIST/'microduck-first-steps-v0.1.1.epub'
    with zipfile.ZipFile(epub_path,'w') as archive:
        for name,data in [('mimetype',b'application/epub+zip')]+sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=(2026,9,20,0,0,0))
            info.compress_type = zipfile.ZIP_STORED if name=='mimetype' else zipfile.ZIP_DEFLATED
            archive.writestr(info,data)

    # One HTML file, all images inline, no JavaScript or remote fonts/resources.
    def inline_images(body):
        def replace(match):
            path=match[1]
            mime=mimetypes.guess_type(path)[0]
            return f'src="data:{mime};base64,{base64.b64encode(assets[path]).decode()}"'
        return re.sub(r'src="(assets/[^"]+)"',replace,body)

    html_toc = toc.replace(' epub:type="toc"', '')
    for href,_ in nav_entries:
        html_toc=html_toc.replace(f'href="{href}"',f'href="#{Path(href).stem}"')
    html_sections = '<section id="cover">'+inline_images(cover)+'</section>'+html_toc
    for _,filename,_,body in chapters:
        html_sections += (f'<section class="chapter" id="{Path(filename).stem}">'+inline_images(body)+
                          '<p class="book-nav"><a href="#toc">返回目录</a></p></section>')
    html_sections += '<section id="rights">'+rights+'</section>'
    html = ('<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8" />'
            '<meta name="viewport" content="width=device-width, initial-scale=1" />'
            f'<title>{escape(cfg["title"])} · {escape(cfg["edition"])}</title>'
            f'<style>{CSS}</style></head><body><main>{html_sections}</main></body></html>')
    html_path=DIST/'microduck-first-steps-v0.1.1.html'
    html_path.write_text(html,encoding='utf-8',newline='\n')
    report={'edition':cfg['edition'],'manuscript_documents':len(chapters),
            'images_including_cover':len(assets),
            'chinese_characters':sum(len(re.findall(r'[\u4e00-\u9fff]',(ROOT/'manuscript'/n).read_text(encoding='utf-8'))) for n in cfg['chapters']),
            'outputs':{p.name:{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in [epub_path,html_path]}}
    (DIST/'build-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
