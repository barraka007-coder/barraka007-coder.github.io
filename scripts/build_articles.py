"""Build static bilingual article pages from the editorial Markdown files.

Run from any directory: python scripts/build_articles.py
The intentionally small Markdown subset supports paragraphs and ## headings.
The article index is content/articles/index.json; generated pages are committed.
"""
from pathlib import Path
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://barraka007-coder.github.io/'
articles = json.loads((ROOT / 'content/articles/index.json').read_text(encoding='utf-8'))

def url(lang, slug=None):
    return BASE + ('clanky/' if lang == 'cs' else 'en/articles/') + (slug + '.html' if slug else '')

def article_content(text):
    blocks = re.split(r'\n\s*\n', text.strip())
    output = []
    thinking = False
    for block in blocks:
        value = ' '.join(line.strip() for line in block.splitlines())
        if value.startswith('## '):
            if thinking:
                output.append('</section>')
            thinking = value[3:].startswith('Thinking Aloud')
            if thinking:
                output.append('<section class="thinking-aloud">')
            output.append('<h2>' + escape(value[3:]) + '</h2>')
        else:
            if value.startswith('#'):
                raise ValueError('Only ## headings are supported')
            output.append('<p>' + escape(value) + '</p>')
    if thinking:
        output.append('</section>')
    return ''.join(output)

def shell(lang, title, description, canonical, alternate, body, ld, active='articles'):
    en = lang == 'en'
    navigation = [('Cover' if en else 'Titulní strana', '/en/' if en else '/'),
                  ('Interview' if en else 'Rozhovor', '/en/rozhovor-001.html' if en else '/rozhovor-001.html'),
                  ('Articles' if en else 'Články', '/en/articles/' if en else '/clanky/'),
                  ('Humour' if en else 'Humorná příloha', '/en/priloha.html' if en else '/priloha.html'),
                  ('Professional profile' if en else 'Profesní profil', '/en/profil.html' if en else '/profil.html')]
    nav = ''.join('<a href="'+escape(link, quote=True)+'"'+(' aria-current="page"' if (label == ('Articles' if en else 'Články') and active == 'articles') else '')+'>'+escape(label)+'</a>' for label,link in navigation)
    alts = {lang:canonical, ('cs' if en else 'en'):alternate}
    language = ''.join('<a href="/'+escape(alts[l][len(BASE):],quote=True)+'" lang="'+l+'" hreflang="'+l+'"'+(' aria-current="page"' if l==lang else '')+'>'+('Čeština' if l=='cs' else 'English')+'</a>' for l in ('cs','en'))
    data=json.dumps({'@context':'https://schema.org','@graph':ld},ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    esc=lambda s:escape(s,quote=True)
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(description)}"><link rel="stylesheet" href="/assets/css/magazine.css"><link rel="canonical" href="{canonical}"><link rel="alternate" hreflang="cs" href="{alts['cs']}"><link rel="alternate" hreflang="en" href="{alts['en']}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(description)}"><meta property="og:url" content="{canonical}"><meta property="og:type" content="{'article' if active == 'article' else 'website'}"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(description)}"><script type="application/ld+json">{data}</script></head><body><nav class="site-nav" aria-label="{'Main navigation' if en else 'Hlavní navigace'}"><a class="site-brand" href="{'/en/' if en else '/'}">JIŘÍ PILAŘ · {'PERSONAL JOURNAL' if en else 'OSOBNÍ MAGAZÍN'}</a><div class="site-links">{nav}</div><div class="language" role="group" aria-label="Language / Jazyk">{language}</div></nav><main>{body}</main><footer class="site-footer"><p>JIŘÍ PILAŘ · {'PERSONAL JOURNAL' if en else 'OSOBNÍ MAGAZÍN'}</p><p><a href="https://github.com/barraka007-coder">GitHub ↗</a> · <a href="https://cz.linkedin.com/in/jiri-pilar-306033436">LinkedIn ↗</a></p></footer></body></html>'''

website={'@type':'WebSite','@id':BASE+'#website','url':BASE,'name':'Jiří Pilař — osobní magazín','inLanguage':['cs','en']}
for lang in ('cs','en'):
    en=lang=='en'
    listing=[]
    for article in articles:
        a=article[lang];slug=article['slug'];title=a['title'];subtitle=a['subtitle'];canonical=url(lang,slug)
        output=ROOT/('en/articles' if en else 'clanky')/(slug+'.html');output.parent.mkdir(parents=True,exist_ok=True)
        date=article.get('datePublished')
        byline=escape(article['author']) + ((' · <time datetime="'+escape(date,quote=True)+'">'+escape(date)+'</time>') if date else '')
        sources = a.get('sources', [])
        if sources:
            source_html = '<p class="source-note">'+('These discussions contain individual experiences, not representative statistics.' if en else 'Diskuse zachycují zkušenosti jednotlivců, nikoli reprezentativní statistiku.')+'</p>'
            group = None
            for source in sources:
                next_group = source.get('group', '')
                if next_group != group:
                    if group is not None:
                        source_html += '</ul>'
                    group = next_group
                    source_html += ('<h3>'+escape(group)+'</h3>' if group else '')+'<ul>'
                source_html += '<li><a href="'+escape(source['url'],quote=True)+'">'+escape(source['title'])+'</a>'
                if source.get('description'):
                    source_html += ' — '+escape(source['description'])
                source_html += '</li>'
            source_html += '</ul>'
        else:
            source_html = '<p>'+('No specific source links have been provided.' if en else 'Konkrétní odkazy na zdroje zatím nebyly uvedeny.')+'</p>'
        main='<article class="magazine-article"><header class="page-heading article-heading"><small>'+('Article' if en else 'Článek')+'</small><h1>'+escape(title)+'</h1><p class="article-subtitle">'+escape(subtitle)+'</p><div class="byline">'+byline+'</div></header><div class="article-body">'+article_content((ROOT/a['file']).read_text(encoding='utf-8'))+'</div><section class="article-sources"><h2>'+('Sources' if en else 'Zdroje')+'</h2>'+source_html+'</section></article><a class="back-link" href="'+('/en/articles/' if en else '/clanky/')+'">'+('← All articles' if en else '← Všechny články')+'</a>'
        schema={'@type':'Article','@id':canonical+'#article','mainEntityOfPage':canonical,'headline':title,'description':a['description'],'author':{'@type':'Person','@id':BASE+'#person','name':article['author']},'inLanguage':lang,'isPartOf':{'@id':BASE+'#website'}}
        if date:schema['datePublished']=date
        if article.get('dateModified'):schema['dateModified']=article['dateModified']
        output.write_text(shell(lang,title+' | Jiří Pilař',a['description'],canonical,url('cs' if en else 'en',slug),main,[website,schema],'article'),encoding='utf-8')
        listing.append('<a class="article-list-item" href="/'+escape(canonical[len(BASE):],quote=True)+'"><span class="tag">'+('Article' if en else 'Článek')+'</span><h2>'+escape(title)+'</h2><p class="article-list-subtitle">'+escape(subtitle)+'</p><p>'+escape(a['description'])+'</p><span class="read-more">'+('Read article ↗' if en else 'Číst článek ↗')+'</span></a>')
    title='Articles' if en else 'Články';desc='Articles about technology, AI and independent work.' if en else 'Články o technologiích, umělé inteligenci a nezávislé tvorbě.'
    output=ROOT/('en/articles' if en else 'clanky')/'index.html'
    body='<header class="page-heading"><small>JIŘÍ PILAŘ / '+escape(title.upper())+'</small><h1>'+escape(title)+'</h1><p>'+escape(desc)+'</p></header><div class="article-list">'+''.join(listing)+'</div><a class="back-link" href="'+('/en/' if en else '/')+'">'+('← Back to the cover' if en else '← Zpět na titulní stranu')+'</a>'
    output.write_text(shell(lang,title+' | Jiří Pilař',desc,url(lang),url('cs' if en else 'en'),body,[website]),encoding='utf-8')

# Keep the existing public pages and derive article URLs from the manifest.
urls=[BASE,BASE+'en/',BASE+'rozhovor-001.html',BASE+'en/rozhovor-001.html',BASE+'priloha.html',BASE+'en/priloha.html',BASE+'profil.html',BASE+'en/profil.html']
urls += [url(lang) for lang in ('cs','en')]
urls += [url(lang,a['slug']) for a in articles for lang in ('cs','en')]
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+escape(u)+'</loc></url>\n' for u in urls)+'</urlset>\n',encoding='utf-8')
