#!/usr/bin/env python3
"""hasanaci.com blog derleyici.

Depo kök klasöründe çalıştırın:  python3 _arac/blog.py
- _yazilar/*.md  (yalnızca Hasan Acı'nın ONAYLADIĞI yazılar buraya konur)
- üretir: blog/index.html, blog/<adres>/index.html, sitemap.xml
- günceller: index.html (menüde Blog + "Blogdan" bölümü), llms.txt (Blog bölümü)
Ayrıntılar: _arac/OKUBENI.md
"""
import glob, html, json, os, re, datetime
import markdown

SITE = 'https://hasanaci.com'
MENU = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'menu.html'), encoding='utf-8').read()
OLCUM_BAS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'olcum_head.html'), encoding='utf-8').read()
OLCUM_SON = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'olcum_body.html'), encoding='utf-8').read().replace('href="#kvkk"', 'href="/#kvkk"')
WA = 'https://wa.me/905327043796?text='
AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos',
         'Eylül', 'Ekim', 'Kasım', 'Aralık']


def tr_tarih(d):
    y, m, g = map(int, d.split('-'))
    return f'{g} {AYLAR[m-1]} {y}'


def oku(p):
    s = open(p, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n(.*)', s, re.S)
    meta, kaynaklar = {}, []
    for l in m.group(1).splitlines():
        if ':' not in l:
            continue
        k, v = l.split(':', 1)
        if k.strip() == 'kaynak':
            ad, _, url = v.strip().rpartition(' | ')
            assert url.startswith('http'), f'{p}: kaynak satırı "Başlık | URL" olmalı'
            kaynaklar.append((ad.strip(), url.strip()))
        else:
            meta[k.strip()] = v.strip()
    meta['kaynaklar'] = kaynaklar
    meta['govde'] = m.group(2).strip()
    for k in ('baslik', 'adres', 'aciklama', 'tarih'):
        assert meta.get(k), f'{p}: "{k}" eksik'
    yasak = re.search(r'fizik tedavi (uzman|klini)', s, re.I)
    assert not yasak, f'{p}: yasak ifade: {yasak.group(0)}'
    return meta


yazilar = sorted((oku(p) for p in glob.glob('_yazilar/*.md')),
                 key=lambda y: (y['tarih'], y['baslik']), reverse=True)
ana = open('index.html', encoding='utf-8').read()
temel_css = re.search(r'<style>(.*?)</style>', ana, re.S).group(1)

BLOG_CSS = '''
.post{max-width:760px;margin:0 auto}
.crumb{font-size:14px;color:var(--soft)}.crumb a{color:var(--soft)}
.post h1{font-size:clamp(30px,4.2vw,44px);margin-top:14px}
.meta{font-size:14.5px;color:var(--soft);margin-top:12px}
.post .gov{margin-top:26px;font-size:17px;line-height:1.7}
.post .gov h2{font-size:clamp(22px,2.6vw,28px);margin:34px 0 10px}
.post .gov p{margin:12px 0}
.post .gov ul{padding-left:22px;margin:12px 0}.post .gov li{margin:6px 0}
.post .gov p:first-child{font-size:18.5px}
.not{margin-top:26px;border-left:3px solid var(--amber);padding:4px 0 4px 16px;color:var(--soft);font-size:15.5px}
.kay{margin-top:30px;font-size:15px}.kay h2{font-size:20px}.kay ol{padding-left:22px;margin-top:8px}.kay li{margin:6px 0;color:var(--soft)}.kay a{color:var(--soft)}
.cta2{margin-top:30px;border-radius:18px;background:var(--deep);color:var(--cream);padding:24px}
.cta2 p{color:#cfd6d2;margin:8px 0 16px}
.cta2 .row{display:flex;flex-wrap:wrap;gap:10px}
.liste{display:grid;gap:14px;max-width:860px;margin-top:24px}
.kart{display:block;text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px 22px}
.kart:hover{border-color:var(--amber)}
.kart h3{font-size:19px}.kart p{color:var(--soft);font-size:15px;margin-top:8px}
.kart .t{font-size:13.5px;color:var(--soft);margin-top:10px}
.ilgili{max-width:760px;margin:44px auto 0}.ilgili h2{font-size:22px}
footer.band{font-size:14px}
footer p+p{margin-top:6px}
.fab{position:fixed;z-index:20;bottom:calc(20px + env(safe-area-inset-bottom,0px));display:flex;align-items:center;gap:9px;height:56px;padding:0 22px 0 18px;border-radius:999px;font:700 16px Inter,system-ui,sans-serif;text-decoration:none;box-shadow:0 8px 24px #0007}
.fab svg{width:24px;height:24px;flex:none}.fab.wa{right:20px;background:#25D366;color:#05301a}.fab.yol{left:20px;background:var(--amber);color:#1b1408}
@media(max-width:600px){.fab{width:58px;height:58px;padding:0;justify-content:center;bottom:calc(16px + env(safe-area-inset-bottom,0px))}.fab span{display:none}.fab svg{width:27px;height:27px}.fab.wa{right:16px}.fab.yol{left:16px}footer.band{padding-bottom:calc(100px + env(safe-area-inset-bottom,0px))}
nav .wrap{padding:10px 16px 4px;gap:4px}nav .btn{min-height:38px!important;padding:6px 12px!important;font-size:14px!important}nav .links{order:2;display:flex;flex-wrap:nowrap;overflow-x:auto;width:100%;gap:20px;scrollbar-width:none}
nav .links::-webkit-scrollbar{display:none}nav .links a{flex:none;white-space:nowrap}.post .gov{font-size:16.5px}}
'''


def sayfa(baslik, aciklama, yol, govde, ld, tur='article'):
    url = SITE + yol
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
{OLCUM_BAS}<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(baslik)}</title>
<meta name="description" content="{html.escape(aciklama)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{tur}">
<meta property="og:title" content="{html.escape(baslik)}">
<meta property="og:description" content="{html.escape(aciklama)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="tr_TR">
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0C1716">
<meta name="author" content="Hasan Acı, Fizyoterapist">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<style>{temel_css}{BLOG_CSS}</style>
</head>
<body>
<nav aria-label="Ana menü"><div class="wrap">
<button type="button" class="menu-ac" aria-expanded="false" aria-label="Menüyü aç"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
<a class="brand" href="/">Fizyoterapist <span>Hasan Acı</span></a>
<div class="links"><a href="/#hizmetler">Hizmetler</a><a href="/#sikayetler">Şikâyetler</a><a href="/blog/">Blog</a><a href="/#iletisim">Saatler ve ulaşım</a></div>
<a class="btn b-amber" href="tel:+905327043796" style="min-height:40px;padding:8px 16px;font-size:15px">0532 704 37 96</a>
</div></nav>
<main class="band">{govde}</main>
<footer class="band dark"><div class="wrap"><div>
<p><b>Fizyoterapist Hasan Acı</b> · Çamlık Mah. Efes Sk. No: 33-35 K:1 D:2, Çekmeköy / İstanbul · 0532 704 37 96</p>
<p class="soft">Bu sitedeki bilgiler genel bilgilendirme amaçlıdır; tanı ve tedavi yerine geçmez. Şikâyetiniz varsa bir sağlık profesyoneline danışın. <a href="/#kvkk">KVKK aydınlatma metni</a></p>
<p class="soft"><a href="https://www.instagram.com/fzt.hasanaci/">Instagram</a> · <a href="https://www.youtube.com/@fzt.hasanaci">YouTube</a></p>
</div></div></footer>
<a class="fab yol" href="https://www.google.com/maps/dir/?api=1&amp;destination=Fizyoterapist+Hasan+ACI+%C3%87ekmek%C3%B6y&amp;destination_place_id=ChIJTSI-hIXPyhQRbES9Jlyb5sg" aria-label="Yol tarifi al"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11 21 3l-8 18-2-8-8-2z"/></svg><span>Yol tarifi</span></a><a class="fab wa" href="{WA}{html.escape('Merhaba, randevu almak istiyorum.')}" aria-label="WhatsApp'tan randevu"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-12.4 7.4L3 21l2.1-5.4A8.4 8.4 0 1 1 21 11.5z"/></svg><span>WhatsApp</span></a>
{MENU}{OLCUM_SON}</body>
</html>
'''


yazar = {'@id': SITE + '/#hasan-aci'}
isletme = {'@id': SITE + '/#isletme'}
os.makedirs('blog', exist_ok=True)

for y in yazilar:
    yol = f"/blog/{y['adres']}/"
    konu = y['baslik'].split(' nedir')[0].split(',')[0]
    wa = WA + html.escape(f"Merhaba, {konu.lower()} ile ilgili hekimimin planıyla fizyoterapi randevusu almak istiyorum.")
    kaynak_html = ('<section class="kay"><h2>Kaynaklar</h2><ol>' + ''.join(
        f'<li><a href="{html.escape(u)}" rel="noopener" target="_blank">{html.escape(a)}</a></li>' for a, u in y['kaynaklar'])
        + '</ol></section>') if y['kaynaklar'] else ''
    ilgili = [z for z in yazilar if z is not y][:3]
    kartlar = ''.join(f'<a class="kart" href="/blog/{z["adres"]}/"><h3>{html.escape(z["baslik"])}</h3></a>' for z in ilgili)
    govde = f'''<article class="post">
<p class="crumb"><a href="/">Ana sayfa</a> › <a href="/blog/">Blog</a></p>
<h1>{html.escape(y['baslik'])}</h1>
<p class="meta">Fizyoterapist Hasan Acı · {tr_tarih(y['tarih'])}</p>
<div class="gov">{markdown.markdown(y['govde'])}</div>
<p class="not">Bu yazı genel bilgilendirme amaçlıdır; tanı ve tedavi yerine geçmez.</p>
{kaynak_html}
</article>
{f'<section class="ilgili"><h2>Diğer yazılar</h2><div class="liste">{kartlar}</div></section>' if kartlar else ''}'''
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Article', 'headline': y['baslik'], 'description': y['aciklama'],
         'datePublished': y['tarih'], 'dateModified': y.get('guncelleme', y['tarih']),
         'inLanguage': 'tr-TR', 'mainEntityOfPage': SITE + yol, 'image': SITE + '/og.png',
         'citation': [u for _, u in y['kaynaklar']],
         'author': {'@type': 'Person', 'name': 'Hasan Acı', 'jobTitle': 'Fizyoterapist', 'url': SITE + '/', **yazar},
         'publisher': {'@type': 'Physiotherapy', 'name': 'Fizyoterapist Hasan Acı', 'url': SITE + '/', **isletme}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Ana sayfa', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': SITE + '/blog/'},
            {'@type': 'ListItem', 'position': 3, 'name': y['baslik'], 'item': SITE + yol}]}]}
    os.makedirs('blog/' + y['adres'], exist_ok=True)
    open(f"blog/{y['adres']}/index.html", 'w', encoding='utf-8').write(
        sayfa(y['baslik'] + ' | Fizyoterapist Hasan Acı', y['aciklama'], yol, govde, ld))

# blog ana sayfası
liste = ''.join(f'<a class="kart" href="/blog/{y["adres"]}/"><h3>{html.escape(y["baslik"])}</h3>'
                f'<p>{html.escape(y["aciklama"])}</p><p class="t">{tr_tarih(y["tarih"])}</p></a>' for y in yazilar)
govde = f'''<div class="post" style="max-width:860px">
<p class="crumb"><a href="/">Ana sayfa</a> › Blog</p>
<h1>Blog</h1>
<p class="meta" style="font-size:17px">Sık duyulan şikâyetler ve fizyoterapi hakkında genel bilgiler. Tanıyı hekiminiz koyar; fizyoterapi onun planına göre yapılır.</p>
<div class="liste">{liste}</div></div>'''
ld = {'@context': 'https://schema.org', '@type': 'Blog', 'name': 'Fizyoterapist Hasan Acı Blog', 'url': SITE + '/blog/',
      'inLanguage': 'tr-TR', 'author': yazar, 'publisher': isletme,
      'blogPost': [{'@type': 'BlogPosting', 'headline': y['baslik'], 'url': f"{SITE}/blog/{y['adres']}/",
                    'datePublished': y['tarih']} for y in yazilar]}
open('blog/index.html', 'w', encoding='utf-8').write(
    sayfa('Blog | Fizyoterapist Hasan Acı, Çekmeköy', 'Boyun, bel, omuz, diz ve diğer şikâyetler hakkında Fizyoterapist Hasan Acı\'dan genel bilgiler.',
          '/blog/', govde, ld, tur='website'))

# site haritası
bugun = datetime.date.today().isoformat()
urls = [(SITE + '/', bugun), (SITE + '/blog/', yazilar[0]['tarih'] if yazilar else bugun)]
urls += [(f"{SITE}/blog/{y['adres']}/", y.get('guncelleme', y['tarih'])) for y in yazilar]
open('sitemap.xml', 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + '</urlset>\n')

# llms.txt: Blog bölümü
L = open('llms.txt', encoding='utf-8').read()
L = re.sub(r'\n## Blog\n.*?(?=\n## |\Z)', '', L, flags=re.S)
blk = '\n## Blog\n\n' + ''.join(f"- [{y['baslik']}]({SITE}/blog/{y['adres']}/): {y['aciklama']}\n" for y in yazilar)
L = L.replace('\n## Bağlantılar', blk + '\n## Bağlantılar') if '\n## Bağlantılar' in L else L + blk
open('llms.txt', 'w', encoding='utf-8').write(L)

# ana sayfa: menüde Blog bağlantısı + "Blogdan" bölümü
if '<a href="/blog/">Blog</a>' not in ana:
    ana = ana.replace('<a href="#sikayetler">Şikâyetler</a>', '<a href="#sikayetler">Şikâyetler</a><a href="/blog/">Blog</a>', 1)
son = ''.join(f'<a class="kart" href="/blog/{y["adres"]}/"><h3>{html.escape(y["baslik"])}</h3><p>{html.escape(y["aciklama"])}</p></a>' for y in yazilar[:3])
bolum = ('<!--blog-bas--><style>.bl .liste{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));margin-top:24px}'
         '.bl .kart{display:block;text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}'
         '.bl .kart:hover{border-color:var(--amber)}.bl .kart h3{font-size:18px}.bl .kart p{color:var(--soft);font-size:14.5px;margin-top:8px}</style>'
         f'<section class="band bl" id="blog"><div class="wrap"><h2>Blogdan</h2><div class="liste">{son}</div>'
         '<p style="margin-top:18px"><a class="btn b-line" style="color:var(--ink)" href="/blog/">Tüm yazılar</a></p></div></section><!--blog-son-->\n')
if '<!--blog-bas-->' in ana:
    ana = re.sub(r'<!--blog-bas-->.*?<!--blog-son-->\n?', bolum, ana, flags=re.S)
else:
    m = re.search(r'<section[^>]*id="iletisim"', ana)
    assert m, 'iletişim bölümü bulunamadı'
    ana = ana[:m.start()] + bolum + ana[m.start():]
open('index.html', 'w', encoding='utf-8').write(ana)
print(f'{len(yazilar)} yazı derlendi:', ', '.join(y['adres'] for y in yazilar))
