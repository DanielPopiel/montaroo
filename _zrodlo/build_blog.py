"""Blog montaroo.com (EN /blog/, PL /pl/blog/).

Wpisy: _zrodlo/blog/<lang>/<slug>.md  (nagłówek --- klucz: wartość --- , potem Markdown).
  Klucze: title (H1), seo_title (<title>, opcjonalnie), desc (meta description, ~150 znaków), date, updated,
  pair (slug wersji w drugim języku, opcjonalnie), kicker (mały napis nad tytułem), draft: true (pomija wpis).
  W treści: [[cta]] = ramka z zapisem na betę w tym miejscu; sekcja „## FAQ” z pytaniami „### …” daje dane FAQPage.
Uruchom:  python _zrodlo/build_blog.py   (piksel Meta: MONTAROO_PIXEL, domyślnie ten sam co na stronie głównej)
Generuje: blog/..., pl/blog/..., assets/blog/og-*.jpg, blog/feed.xml, pl/blog/feed.xml, wpisy w sitemap.xml.
"""
import os, re, sys, json, html, math, datetime
os.environ.setdefault('MONTAROO_PIXEL', '1156790010180683')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import markdown
import build_soon as bs
import build_historia as bh

ROOT = bs.ROOT
SRC = os.path.join(ROOT, '_zrodlo', 'blog')
SITE = 'https://montaroo.com'
FORM_ID = bh.FORM_ID

T = {
 'en': dict(base='/blog/', home='/', blog='Blog', blog_t='The Montaroo blog', join='Download free',
   idx_title='Montaroo blog · Editing travel videos without the timeline',
   idx_desc='Practical guides for turning GoPro, DJI drone and phone footage into a travel film you will actually watch. Written by the airline pilot who built Montaroo.',
   idx_h='Turn the footage you already have into films you’ll actually watch.',
   idx_lead='Guides on editing trip videos, the tools that do it for you and the ones that quit. Written by Daniel, an airline pilot who got tired of hard drives full of unedited trips and built Montaroo.',
   read='min read', upd='Updated', toc='In this article', by='Daniel Popiel',
   by_role='Airline pilot, maker of Montaroo',
   bio='I fly a Boeing 737 for a living and came back from every trip with hundreds of clips and no film. Montaroo is the app I built to fix that: it edits a whole trip on your Windows PC, offline. I test everything I write about on my own footage.',
   cta_k='Free beta · Windows', cta_h='Hundreds of clips and still no film?',
   cta_p='Montaroo watches every clip, picks the best moments and cuts them to the music, with chapters by day and a route map. Offline, on your PC. Enter your email and the download starts right away – the welcome email brings our one-page trip filming checklist (PDF).',
   f_label='Your email', f_btn='Download free', f_note='Beta for Windows 10/11 (zip, 670 MB). The checklist comes in the welcome email. No spam, unsubscribe any time. <a href="/privacy/">Privacy</a>',
   ok='Check your inbox – we’ve sent you a welcome email 🦘', err='Something went wrong. Please try again in a moment.', bad='That email doesn’t look right.',
   more='More from the blog', all='All articles', crumbs='Breadcrumb', other='PL', other_l='Polski', lang_name='en_US',
   fmt=lambda d: f"{d.day} {d.strftime('%B %Y')}"),
 'pl': dict(base='/pl/blog/', home='/pl/', blog='Blog', blog_t='Blog Montaroo', join='Pobierz za darmo',
   idx_title='Blog Montaroo · Montaż filmów z podróży bez siedzenia nad osią czasu',
   idx_desc='Praktyczne poradniki: jak zmontować film z wakacji z nagrań GoPro, drona DJI i telefonu. Pisze pilot linii lotniczych, który zbudował Montaroo.',
   idx_h='Zrób film z nagrań, które już masz. Taki, który obejrzysz.',
   idx_lead='Poradniki o montażu filmów z wyjazdów, o programach, które robią to za ciebie, i o tych, które właśnie znikają. Pisze Daniel, pilot linii lotniczych, który miał dość dysków pełnych niezmontowanych podróży i zbudował Montaroo.',
   read='min czytania', upd='Aktualizacja', toc='W tym artykule', by='Daniel Popiel',
   by_role='Pilot liniowy, twórca Montaroo',
   bio='Zawodowo latam Boeingiem 737 i z każdego wyjazdu wracałem z setkami nagrań, a bez filmu. Montaroo to program, który napisałem, żeby to zmienić: montuje cały wyjazd na komputerze z Windows, offline. Wszystko, o czym piszę, sprawdzam na własnych nagraniach.',
   cta_k='Darmowa beta · Windows', cta_h='Setki nagrań, a filmu dalej nie ma?',
   cta_p='Montaroo ogląda każde nagranie, wybiera najlepsze momenty i tnie je do muzyki, z rozdziałami na dni i mapą trasy. Offline, na twoim komputerze. Podaj e-mail – pobieranie ruszy od razu, a w mailu powitalnym dostaniesz jednostronicową checklistę filmowania wyjazdu (PDF).',
   f_label='Twój e-mail', f_btn='Pobierz za darmo', f_note='Beta na Windows 10/11 (zip, 670 MB). Checklista przyjdzie w mailu powitalnym. Bez spamu, wypiszesz się w każdej chwili. <a href="/pl/prywatnosc/">Prywatność</a>',
   ok='Sprawdź skrzynkę – wysłaliśmy maila powitalnego 🦘', err='Coś poszło nie tak. Spróbuj za chwilę.', bad='Ten adres e-mail wygląda na niepoprawny.',
   more='Więcej na blogu', all='Wszystkie wpisy', crumbs='Ścieżka', other='EN', other_l='English', lang_name='pl_PL',
   fmt=lambda d: f"{d.day} {['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca','sierpnia','września','października','listopada','grudnia'][d.month-1]} {d.year}"),
}


def esc(s): return html.escape(s, quote=True)


def czytaj_wpisy(lang):
    out = []
    d = os.path.join(SRC, lang)
    for fn in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not fn.endswith('.md'): continue
        raw = open(os.path.join(d, fn), encoding='utf-8').read()
        m = re.match(r'---\n(.*?)\n---\n(.*)$', raw, re.S)
        assert m, 'brak nagłówka: ' + fn
        meta = {}
        for line in m.group(1).splitlines():
            if ':' in line:
                k, v = line.split(':', 1); meta[k.strip()] = v.strip()
        if meta.get('draft') == 'true': continue
        meta['slug'] = fn[:-3]; meta['body'] = m.group(2); meta['lang'] = lang
        meta['date_d'] = datetime.date.fromisoformat(meta['date'])
        meta['upd_d'] = datetime.date.fromisoformat(meta.get('updated', meta['date']))
        out.append(meta)
    return sorted(out, key=lambda w: w['date_d'], reverse=True)


def slugify(s):
    s = re.sub(r'<[^>]+>', '', s).lower()
    tr = str.maketrans('ąćęłńóśźż', 'acelnoszz')
    return re.sub(r'[^a-z0-9]+', '-', s.translate(tr)).strip('-')[:60]


def form_html(L, lang, fid):
    return f'''<form class="wl" id="{fid}" action="https://assets.mailerlite.com/jsonp/2795574/forms/{FORM_ID[lang]}/subscribe" method="post" novalidate>
   <div class="wl-row"><label class="hp" for="{fid}-e">{L['f_label']}</label><input id="{fid}-e" type="email" name="fields[email]" placeholder="{L['f_label']}" autocomplete="email" required><button type="submit">{L['f_btn']}</button></div>
   <div class="hp" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div>
   <input type="hidden" name="ml-submit" value="1"><input type="hidden" name="anticsrf" value="true">
   <p class="wl-note">{L['f_note']}</p>
   <p class="wl-msg" role="status" aria-live="polite"></p>
  </form>'''


def cta_box(L, lang, fid, tag='aside'):
    return f'''<{tag} class="cta" aria-label="{esc(L['cta_k'])}">
  <img class="cta-z" src="/brand/logo/png/montaroo-znak-kolor-ciemne-512.png" alt="" width="64" height="64" loading="lazy">
  <p class="k">{L['cta_k']}</p>
  <h2 class="cta-h">{L['cta_h']}</h2>
  <p>{L['cta_p']}</p>
  {form_html(L, lang, fid)}
 </{tag}>'''


def form_js(L):
    return '''const MSG=%s,DL=%s;
function pobierz(){const a=document.createElement('a');a.href=DL;a.download='';document.body.appendChild(a);a.click();a.remove()}
document.querySelectorAll('form.wl').forEach(f=>{
 const m=f.querySelector('.wl-msg'),e=f.querySelector('input[type=email]'),b=f.querySelector('button');
 f.addEventListener('submit',async ev=>{ev.preventDefault();m.className='wl-msg';m.textContent='';
  if(f.website.value)return;
  if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(e.value.trim())){m.className='wl-msg err';m.textContent=MSG.bad;e.focus();return}
  b.disabled=true;
  try{const r=await fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}});const j=await r.json().catch(()=>({}));
   if(r.ok&&j.success!==false){const tel=/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent)||(navigator.userAgentData||{}).mobile;
    f.classList.add('done');m.innerHTML=tel?MSG.tel:MSG.dl;if(!tel)pobierz();if(window.cel)cel('zapis');if(window.mlead)mlead()}else throw 0}
  catch(_){m.className='wl-msg err';m.textContent=MSG.err;b.disabled=false}
 });
});''' % (json.dumps({'ok': L['ok'], 'err': L['err'], 'bad': L['bad'], 'dl': bh.DL_MSG['en' if L['base'] == '/blog/' else 'pl']['ok'].format(u=bh.DL_URL),
                         'tel': bh.DL_MSG['en' if L['base'] == '/blog/' else 'pl']['tel'].format(u=bh.DL_URL)}, ensure_ascii=False), json.dumps(bh.DL_URL))


CSS = '''
:root{--noc:#10251F;--ochra:#E2642A;--zloto:#F2B544;--euk:#2E6150;--piasek:#F4E9D6;--karta:#FBF6EC;--cichy:#3E5A50;--akcent:#B4471A;color-scheme:light}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--piasek);color:var(--noc);font:400 18px/1.7 Inter,system-ui,sans-serif}
a{color:var(--akcent);text-underline-offset:3px}
.top{display:flex;align-items:center;gap:18px;max-width:1120px;margin:0 auto;padding:18px clamp(18px,4vw,40px)}
.top .logo{height:30px;width:auto;display:block}.top nav{margin-left:auto;display:flex;gap:18px;align-items:center;font:600 15px Inter,sans-serif}
.top nav a{color:var(--noc);text-decoration:none}.top nav a:hover{text-decoration:underline}
.top .btn{background:var(--noc);color:var(--piasek)!important;padding:10px 16px;border-radius:999px}
.top .btn:hover{text-decoration:none!important;background:#1c3a31}
.wrap{max-width:1120px;margin:0 auto;padding:0 clamp(18px,4vw,40px)}
.crumbs{font:500 14px Inter,sans-serif;color:var(--cichy);margin:18px 0 0}.crumbs a{color:var(--cichy)}
.k{font:600 12px/1.3 Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--euk);margin:0 0 10px}
h1,h2,h3{font-family:Gabarito,Inter,sans-serif;font-weight:800;line-height:1.08;letter-spacing:-.01em;color:var(--noc)}
.hero{max-width:820px;padding:34px 0 10px}
.hero h1{font-size:clamp(34px,5.6vw,60px);margin:0 0 18px;text-wrap:balance}
.hero .lead{font-size:clamp(19px,2.2vw,22px);line-height:1.55;color:var(--cichy);margin:0 0 18px;max-width:62ch}
.meta{display:flex;flex-wrap:wrap;gap:6px 16px;font:500 14px Inter,sans-serif;color:var(--cichy);align-items:center}
.meta img{width:36px;height:36px;border-radius:50%;background:var(--noc)}
.lay{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:56px;align-items:start;padding:26px 0 40px}
.prose{max-width:700px}
.prose h2{font-size:clamp(26px,3.2vw,34px);margin:1.9em 0 .55em;scroll-margin-top:20px}
.prose h3{font-size:22px;margin:1.6em 0 .4em}
.prose p,.prose li{color:#21362f}.prose li{margin:.25em 0}.prose ul,.prose ol{padding-left:1.3em}
.prose strong{color:var(--noc)}
.prose blockquote{margin:1.4em 0;padding:16px 20px;background:var(--karta);border-left:4px solid var(--zloto);border-radius:0 14px 14px 0}
.prose blockquote p{margin:0}
.prose table{width:100%;border-collapse:collapse;font-size:16px;line-height:1.5;margin:1.4em 0;background:var(--karta);border-radius:14px;overflow:hidden;display:block;overflow-x:auto}
.prose th,.prose td{text-align:left;padding:11px 14px;border-top:1px solid #10251F14;vertical-align:top}
.prose th{background:var(--noc);color:var(--piasek);font-weight:600;border:0}
.prose code{background:#10251F0f;padding:.1em .35em;border-radius:6px;font-size:.9em}
.prose hr{border:0;border-top:1px solid #10251F1f;margin:2.4em 0}
.side{position:sticky;top:20px;font:15px/1.5 Inter,sans-serif}
.side p.k{margin-bottom:8px}.side ol{list-style:none;margin:0 0 22px;padding:0;border-left:2px solid #10251F1a}
.side li a{display:block;padding:6px 0 6px 14px;color:var(--cichy);text-decoration:none;margin-left:-2px;border-left:2px solid transparent}
.side li a:hover{color:var(--noc);border-left-color:var(--ochra)}
.mini{background:var(--noc);color:var(--piasek);border-radius:18px;padding:20px}
.mini b{font:800 20px/1.15 Gabarito,sans-serif;display:block;margin-bottom:8px}.mini p{margin:0 0 14px;color:#F4E9D6cc}
.mini a{display:block;text-align:center;background:var(--ochra);color:#10251F;font-weight:700;text-decoration:none;padding:12px;border-radius:12px}
.cta{position:relative;background:var(--noc);color:var(--piasek);border-radius:22px;padding:28px clamp(20px,4vw,34px);margin:2.2em 0;overflow:hidden}
.cta .k{color:#8FC3AE}.cta-h{color:var(--piasek)!important;font-size:clamp(24px,3vw,30px)!important;margin:0 0 10px!important;max-width:16ch}
.cta p{color:#F4E9D6d9!important;font-size:17px;max-width:52ch}
.cta-z{position:absolute;right:20px;top:20px;width:64px;height:64px;opacity:.95}
.wl{margin-top:16px}.wl-row{display:flex;gap:8px;flex-wrap:wrap}
.wl input[type=email]{flex:1 1 220px;min-width:0;font:400 17px Inter,sans-serif;padding:14px 16px;border-radius:12px;border:0;background:#FFFBF4;color:var(--noc)}
.wl button{flex:0 0 auto;font:700 17px Inter,sans-serif;padding:14px 20px;border-radius:12px;border:0;background:var(--ochra);color:#10251F;cursor:pointer}
.wl button:hover{background:#ee7440}.wl button[disabled]{opacity:.6;cursor:wait}
.wl-note{font-size:13px!important;line-height:1.45;color:#F4E9D6a6!important;margin:10px 0 0!important}.wl-note a{color:inherit}
.wl-msg{margin:10px 0 0;font-weight:600}.wl-msg:empty{display:none}.wl-msg.err{color:#FFB48C}
.wl.done .wl-row,.wl.done .wl-note{display:none}.wl.done .wl-msg,.cta .wl.done .wl-msg{background:var(--zloto);color:var(--noc)!important;padding:14px 16px;border-radius:14px 14px 14px 4px}
.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.autor{display:grid;grid-template-columns:72px 1fr;gap:18px;align-items:start;border-top:1px solid #10251F1f;padding-top:26px;margin-top:40px}
.autor img{width:72px;height:72px;border-radius:50%;object-fit:cover;background:var(--noc)}
.autor b{font:800 20px Gabarito,sans-serif}.autor small{display:block;color:var(--euk);font:600 13px Inter,sans-serif;margin:2px 0 8px}.autor p{margin:0;font-size:16px;color:var(--cichy)}
.lista{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;padding:10px 0 50px}
.karta{display:flex;flex-direction:column;background:var(--karta);border-radius:20px;overflow:hidden;text-decoration:none;color:var(--noc);box-shadow:0 1px 0 #10251F12;transition:transform .2s}
.foto{margin:6px 0 34px;max-width:1100px}.foto img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:22px;display:block}.foto figcaption{font:500 14px Inter,sans-serif;color:var(--cichy);margin-top:10px}
.prose .foto{margin:30px 0}.foto.ekran img{aspect-ratio:auto;object-fit:contain;border-radius:14px;box-shadow:0 12px 40px #10251F40}.graf{margin:30px 0}.graf svg{width:100%;height:auto;display:block}
.karta:hover{transform:translateY(-3px)}.karta img{width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover;display:block}
.karta div{padding:18px 20px 22px}.karta h2,.karta h3{font-size:23px;margin:0 0 8px}.karta p{margin:0;color:var(--cichy);font-size:16px;line-height:1.55}
.karta .k{margin-bottom:8px}
.wiecej{border-top:1px solid #10251F1f;padding-top:30px}.wiecej h2{font-size:28px;margin:0 0 6px}
footer{max-width:1120px;margin:0 auto;padding:30px clamp(18px,4vw,40px) 40px;display:flex;flex-wrap:wrap;gap:8px 20px;justify-content:space-between;font:14px Inter,sans-serif;color:var(--cichy);border-top:1px solid #10251F14}
footer b{font-family:Gabarito,sans-serif;color:var(--noc);font-size:16px}footer a{color:var(--cichy)}
@media(max-width:600px){body:has(.cb.on){padding-top:84px}}
@media(max-width:960px){.lay{grid-template-columns:minmax(0,1fr);gap:0}.side{display:none}}
@media(max-width:560px){body{font-size:17px}.top{gap:10px}.top nav{gap:12px;font-size:14px}.top nav .bl{display:none}.top .btn{padding:9px 13px}
 .cta-z{display:none}.wl button{width:100%}.autor{grid-template-columns:56px 1fr}.autor img{width:56px;height:56px}}
'''


def szkielet(L, lang, *, title, desc, canon, alt_pairs, og_img, ld, body, otype='website'):
    logo = open(os.path.join(ROOT, 'brand', 'logo', 'svg', 'montaroo-poziome-kolor.svg'), encoding='utf-8').read()
    logo = re.sub(r'<title>.*?</title>', '', logo).replace('<svg ', '<svg class="logo" role="img" aria-label="montaroo" ', 1)
    px_css, cb_html, px_js = bs.pixel_parts(bs.T[lang])
    alts = ''.join(f'<link rel="alternate" hreflang="{h}" href="{u}">' for h, u in alt_pairs)
    if len(alt_pairs) > 1: alts += f'<link rel="alternate" hreflang="x-default" href="{dict(alt_pairs)["en"]}">'
    other_url = dict(alt_pairs).get('pl' if lang == 'en' else 'en', SITE + T['pl' if lang == 'en' else 'en']['base'])
    legal = bs.T[lang].get('legal', '')
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<link rel="alternate" type="application/rss+xml" title="{esc(L['blog_t'])}" href="{SITE}{L['base']}feed.xml">
<meta property="og:type" content="{otype}"><meta property="og:site_name" content="Montaroo"><meta property="og:locale" content="{L['lang_name']}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F4E9D6">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/gabarito-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{bh.fonty('/')}{CSS}{px_css}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header class="top"><a href="{L['home']}" aria-label="montaroo">{logo}</a>
 <nav><a class="bl" href="{L['base']}">{L['blog']}</a><a href="{other_url}" hreflang="{'pl' if lang == 'en' else 'en'}" lang="{'pl' if lang == 'en' else 'en'}" title="{L['other_l']}">{L['other']}</a><a class="btn" href="#beta">{L['join']}</a></nav>
</header>
{body}
<footer><b>{bs.T[lang]['tagline']}</b><span>© 2026 Montaroo · <a href="{L['home']}">montaroo.com</a> · <a href="{L['base']}">{L['blog']}</a> · {legal}{(' · <a href="#" id="cs">' + bs.T[lang]['c_set'] + '</a>') if cb_html else ''}</span></footer>{cb_html}
<script>{form_js(L)}
{px_js}</script>
{bs.licznik()}</body>
</html>
'''


def foto_tlo(foto, W, H, ciemne=0.78):
    from PIL import Image
    src = Image.open(os.path.join(ROOT, 'assets', 'blog', 'foto', foto + '.jpg')).convert('RGB')
    k = max(W / src.width, H / src.height); src = src.resize((round(src.width * k), round(src.height * k)), Image.LANCZOS)
    x, y = (src.width - W) // 2, (src.height - H) // 2; src = src.crop((x, y, x + W, y + H))
    maska = Image.linear_gradient('L').rotate(90).resize((W, H))  # ciemniej z lewej, pod tytułem
    ciemny = Image.new('RGB', (W, H), '#10251F')
    return Image.composite(ciemny, src, maska.point(lambda v: int(255 * (0.35 + ciemne * 0.55 * v / 255))))


def hero_img(foto, alt):
    """główne zdjęcie wpisu: lekki WebP w dwóch rozmiarach (telefon / komputer), JPG w zapasie"""
    from PIL import Image
    d = os.path.join(ROOT, 'assets', 'blog', 'foto'); src = Image.open(os.path.join(d, foto + '.jpg')).convert('RGB')
    zest = []
    for sz in (720, 1280):
        p = os.path.join(d, f'{foto}-{sz}.webp'); zest.append(f'/assets/blog/foto/{foto}-{sz}.webp {sz}w')
        if not os.path.exists(p): src.resize((sz, round(src.height * sz / src.width)), Image.LANCZOS).save(p, 'WEBP', quality=76, method=6)
    a = esc(alt)
    return (f'<figure class="foto"><picture><source type="image/webp" srcset="{", ".join(zest)}" sizes="(max-width:1120px) 92vw, 1040px">'
            f'<img src="/assets/blog/foto/{foto}.jpg" alt="{a}" width="1280" height="720" fetchpriority="high"></picture><figcaption>{a}</figcaption></figure>')


def karta_obraz(foto, kicker, out):
    from PIL import ImageDraw, ImageFont
    W, H = 800, 420
    im = foto_tlo(foto, W, H, 0.0); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(os.path.join(ROOT, 'kampania', 'zrodlo', 'inter600.ttf'), 20)
    im.save(out, 'JPEG', quality=84, optimize=True)


def og_obraz(tytul, kicker, out, foto=None):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = foto_tlo(foto, W, H) if foto else Image.new('RGB', (W, H), '#10251F'); d = ImageDraw.Draw(im)
    fz = os.path.join(ROOT, 'kampania', 'zrodlo')
    gab = lambda s: ImageFont.truetype(os.path.join(fz, 'gab800.ttf'), s)
    inter = ImageFont.truetype(os.path.join(fz, 'inter600.ttf'), 26)
    # ścieżka skoku (przerywana) w tle
    for i in range(26 if not foto else 0):
        x = 640 + i * 22; y = 520 - 160 * math.sin(i / 25 * math.pi)
        d.ellipse((x, y, x + 7, y + 7), fill='#F2B54455')
    znak = Image.open(os.path.join(ROOT, 'brand', 'logo', 'png', 'montaroo-znak-kolor-ciemne-512.png')).convert('RGBA').resize((120, 120))
    im.paste(znak, (W - 120 - 64, H - 120 - 56), znak)
    d.text((72, 70), kicker.upper(), font=inter, fill='#E2642A')
    size = 74
    while True:
        f = gab(size); lines = []; cur = ''
        for w in tytul.split():
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=f) > W - 144 - 40: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        if len(lines) * size * 1.08 < 380 or size < 44: break
        size -= 4
    y = 130
    for ln in lines:
        d.text((72, y), ln, font=f, fill='#F4E9D6'); y += int(size * 1.08)
    d.text((72, H - 92), 'montaroo.com', font=inter, fill='#8FC3AE')
    im.save(out, 'JPEG', quality=86, optimize=True)


GRAF = {
 'lejek': {
  'en': ('From 1,434 clips to a 12-minute film', [('1,434', 'clips from a drone and several phones'), ('≈ 8 h', 'of raw footage'), ('≈ 12 min', 'in the finished film')], '≈ 2.5% of what we filmed made it into the film'),
  'pl': ('Od 1 434 nagrań do 12-minutowego filmu', [('1 434', 'nagrania z drona i kilku telefonów'), ('ok. 8 h', 'surowego materiału'), ('ok. 12 min', 'w gotowym filmie')], 'Do filmu trafiło ok. 2,5% tego, co nagraliśmy')},
 'urzadzenia': {
  'en': ('Five devices, one timeline', ['Phone 1', 'Phone 2', 'Phone 3', 'Drone', 'Action cam'], 'One folder', 'Sorted by recording time', ['Day 1', 'Day 2', 'Day 3']),
  'pl': ('Pięć urządzeń, jedna oś czasu', ['Telefon 1', 'Telefon 2', 'Telefon 3', 'Dron', 'Kamerka'], 'Jeden folder', 'Ułożone według czasu nagrania', ['Dzień 1', 'Dzień 2', 'Dzień 3'])},
    'licencje': {
  'en': ('Free music for a travel video: how safe is it?', [('CC0 / public domain', 'no credit, no conditions'), ('Audio libraries in an app', 'safe inside that app or platform'), ('CC BY', 'free, but credit the artist'), ('CC BY-NC', 'not for monetised or business videos'), ('Your favourite hit', 'muted, blocked or claimed')]),
  'pl': ('Darmowa muzyka do filmu z wakacji: jak bezpieczna?', [('CC0 / domena publiczna', 'bez podpisu, bez warunków'), ('Biblioteka w aplikacji', 'bezpieczna w tej aplikacji lub serwisie'), ('CC BY', 'za darmo, ale podpisz autora'), ('CC BY-NC', 'nie do filmów zarabiających ani firmowych'), ('Twój ulubiony hit', 'wyciszenie, blokada albo roszczenie')])},
}
GRAF['dron']={
  'en': ('Drone colour profile: which one for which edit?', [('Normal', 'ready to use, best for quick and automatic edits'), ('HLG', 'more dynamic range, needs an HDR-aware editor'), ('D-Log M', 'flat and grey until you add a LUT'), ('Official DJI LUT', 'one click back to natural colour'), ('Your own grade', 'the most control, the most time')]),
  'pl': ('Profil koloru w dronie: który do jakiego montażu?', [('Normal', 'gotowy od razu, najlepszy do szybkiego i automatycznego montażu'), ('HLG', 'większa rozpiętość tonalna, wymaga programu z HDR'), ('D-Log M', 'płaski i szary, dopóki nie nałożysz LUT-a'), ('Oficjalny LUT DJI', 'jednym kliknięciem wraca naturalny kolor'), ('Własna korekcja', 'najwięcej kontroli i najwięcej czasu')])}
KOL = ['#E2642A', '#F2B544', '#8FC3AE', '#5B8DEF', '#C77DBA']


def grafika(nazwa, lang):
    g = GRAF[nazwa][lang]
    if nazwa == 'lejek':
        tyt, kroki, stopka = g; w = [360, 225, 12]; svg = ''
        for i, ((liczba, opis), sz) in enumerate(zip(kroki, w)):
            y = 78 + i * 96
            svg += f'<text x="40" y="{y+34}" font-size="36" font-weight="800" fill="{KOL[i]}">{esc(liczba)}</text>'
            svg += f'<text x="40" y="{y+64}" font-size="19" fill="#F4E9D6">{esc(opis)}</text>'
            svg += f'<rect x="390" y="{y+8}" width="{sz}" height="44" rx="10" fill="{KOL[i]}"/>'
        h = 78 + 3 * 96 + 36
        svg = f'<text x="40" y="44" font-size="24" font-weight="700" fill="#F4E9D6">{esc(tyt)}</text>' + svg + f'<text x="40" y="{h-24}" font-size="19" fill="#8FC3AE">{esc(stopka)}</text>'
    elif nazwa in ('licencje', 'dron'):
        tyt, rows = g; svg = f'<text x="40" y="44" font-size="22" font-weight="700" fill="#F4E9D6">{esc(tyt)}</text>'
        kol = ['#8FC3AE', '#5B8DEF', '#F2B544', '#E2642A', '#C77DBA']
        for i, (a, b) in enumerate(rows):
            y = 74 + i * 58
            svg += f'<rect x="40" y="{y}" width="14" height="44" rx="7" fill="{kol[i]}"/><text x="72" y="{y+20}" font-size="19" font-weight="800" fill="{kol[i]}">{esc(a)}</text><text x="72" y="{y+40}" font-size="16" fill="#F4E9D6">{esc(b)}</text>'
        h = 74 + 5 * 58 + 20
    else:
        tyt, urz, folder, podpis, dni = g; svg = f'<text x="40" y="44" font-size="22" font-weight="700" fill="#F4E9D6">{esc(tyt)}</text>'
        for i, n in enumerate(urz):
            y = 78 + i * 56
            svg += f'<rect x="40" y="{y}" width="150" height="42" rx="12" fill="{KOL[i]}"/><text x="115" y="{y+27}" text-anchor="middle" font-size="17" font-weight="700" fill="#10251F">{esc(n)}</text>'
            svg += f'<path d="M190 {y+21} C 250 {y+21}, 250 205, 300 205" stroke="{KOL[i]}" stroke-width="3" fill="none" opacity=".8"/>'
        svg += f'<rect x="300" y="170" width="150" height="70" rx="14" fill="#F4E9D6"/><text x="375" y="211" text-anchor="middle" font-size="18" font-weight="800" fill="#10251F">{esc(folder)}</text>'
        svg += '<path d="M450 205 H500" stroke="#F4E9D6" stroke-width="3" marker-end="url(#gr)"/>'
        import random; r = random.Random(7)
        for d_, dz in enumerate(dni):
            x = 520 + d_ * 80
            svg += f'<text x="{x}" y="120" font-size="15" fill="#8FC3AE">{esc(dz)}</text>'
            for k in range(4):
                svg += f'<rect x="{x}" y="{140 + k*34}" width="70" height="26" rx="6" fill="{KOL[r.randrange(5)]}"/>'
        svg += f'<text x="520" y="300" font-size="16" fill="#8FC3AE">{esc(podpis)}</text>'
        h = 370
    return (f'<figure class="graf"><svg viewBox="0 0 780 {h}" role="img" aria-label="{esc(g[0])}" font-family="Inter,sans-serif">'
            f'<defs><marker id="gr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#F4E9D6"/></marker></defs>'
            f'<rect width="780" height="{h}" rx="22" fill="#10251F"/>{svg}</svg></figure>')


def wstawki(src, lang):
    def fig(m):
        from PIL import Image
        f, alt = m.group(1), m.group(2); w, h = Image.open(os.path.join(ROOT, 'assets', 'blog', 'foto', f + '.jpg')).size
        kl = 'foto ekran' if f.startswith('app/') else 'foto'
        return f'<figure class="{kl}"><img src="/assets/blog/foto/{f}.jpg" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy"><figcaption>{esc(alt)}</figcaption></figure>'
    src = re.sub(r'^\[\[foto ([\w/-]+)\|(.+?)\]\]$', fig, src, flags=re.M)
    return re.sub(r'^\[\[grafika (\w+)\]\]$', lambda m: grafika(m.group(1), lang), src, flags=re.M)


def renderuj_md(src, L, lang, slug):
    md = markdown.Markdown(extensions=['tables', 'sane_lists', 'attr_list'])
    src = wstawki(src, lang)
    parts = src.split('[[cta]]')
    htmls = [md.reset().convert(p) for p in parts]
    out = ''
    for i, h in enumerate(htmls):
        out += h
        if i < len(htmls) - 1: out += cta_box(L, lang, f'wl{i}')
    toc = []
    def h2(m):
        inner = m.group(1); hid = slugify(inner)
        toc.append((hid, re.sub(r'<[^>]+>', '', inner)))
        return f'<h2 id="{hid}">{inner}</h2>'
    out = re.sub(r'<h2>(.*?)</h2>', h2, out)
    # linki zewnętrzne: nowa karta
    out = re.sub(r'<a href="(https?://(?!montaroo\.com)[^"]+)"', r'<a href="\1" rel="noopener" target="_blank"', out)
    faq = []
    m = re.search(r'<h2 id="[^"]*">(?:FAQ|Najczęstsze pytania|Pytania i odpowiedzi)</h2>(.*?)(?=<h2|<aside|$)', out, re.S)
    if m:
        for q, a in re.findall(r'<h3>(.*?)</h3>(.*?)(?=<h3>|$)', m.group(1), re.S):
            faq.append({'@type': 'Question', 'name': html.unescape(re.sub(r'<[^>]+>', '', q)),
                        'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', a))).strip()}})
    words = len(re.sub(r'<[^>]+>', ' ', out).split())
    return out, toc, faq, max(1, round(words / 220))


def url_wpisu(w): return f"{SITE}{T[w['lang']]['base']}{w['slug']}/"


def buduj():
    wszystkie = {l: czytaj_wpisy(l) for l in T}
    bys = {(w['lang'], w['slug']): w for l in T for w in wszystkie[l]}
    os.makedirs(os.path.join(ROOT, 'assets', 'blog'), exist_ok=True)
    sm = []
    for lang, L in T.items():
        wpisy = wszystkie[lang]
        base_dir = os.path.join(ROOT, L['base'].strip('/'))
        os.makedirs(base_dir, exist_ok=True)
        for w in wpisy:
            ogp = os.path.join(ROOT, 'assets', 'blog', f"og-{lang}-{w['slug']}.jpg")
            og_obraz(w['title'], w.get('kicker', L['blog_t']), ogp, w.get('foto'))
            if w.get('foto'):
                karta_obraz(w['foto'], w.get('kicker', L['blog_t']), os.path.join(ROOT, 'assets', 'blog', f"karta-{lang}-{w['slug']}.jpg"))
            w['og'] = f"{SITE}/assets/blog/og-{lang}-{w['slug']}.jpg"
        for w in wpisy:
            body, toc, faq, mins = renderuj_md(w['body'], L, lang, w['slug'])
            url = url_wpisu(w)
            ol = 'pl' if lang == 'en' else 'en'
            pair = bys.get((ol, w.get('pair', '')))
            alt = [(lang, url)] + ([(ol, url_wpisu(pair))] if pair else [])
            if pair: w['alt'] = alt
            ld = [{
                '@context': 'https://schema.org', '@type': 'BlogPosting', 'headline': w['title'], 'description': w['desc'],
                'image': w['og'], 'datePublished': w['date'], 'dateModified': w.get('updated', w['date']), 'inLanguage': lang,
                'mainEntityOfPage': url,
                'author': {'@type': 'Person', 'name': L['by'], 'jobTitle': L['by_role'], 'url': SITE + L['home']},
                'publisher': {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'Montaroo', 'url': SITE + '/', 'logo': {'@type': 'ImageObject', 'url': SITE + '/brand/logo/png/montaroo-znak-kolor-512.png'}},
            }, {
                '@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
                    {'@type': 'ListItem', 'position': 1, 'name': 'Montaroo', 'item': SITE + L['home']},
                    {'@type': 'ListItem', 'position': 2, 'name': L['blog'], 'item': SITE + L['base']},
                    {'@type': 'ListItem', 'position': 3, 'name': w['title'], 'item': url}]}]
            if faq: ld.append({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': faq})
            daty = f"<time datetime=\"{w['date']}\">{L['fmt'](w['date_d'])}</time>"
            if w['upd_d'] > w['date_d']: daty += f" · {L['upd']} <time datetime=\"{w['updated']}\">{L['fmt'](w['upd_d'])}</time>"
            i0 = wpisy.index(w); inne = [wpisy[(i0 + k) % len(wpisy)] for k in range(1, min(4, len(wpisy)))]   # po kole: każdy wpis dostaje tyle samo linków
            karty = ''.join(karta(x, L, 'h3') for x in inne)
            toc_html = ''.join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc if t not in ('FAQ', 'Najczęstsze pytania'))
            body_html = f'''<main class="wrap">
 <p class="crumbs"><a href="{L['home']}">Montaroo</a> / <a href="{L['base']}">{L['blog']}</a> / <span>{esc(w.get('kicker', L['blog_t']))}</span></p>
 <div class="hero">
  <h1>{w['title']}</h1>
  <p class="lead">{w['desc']}</p>
  <div class="meta"><img src="/brand/logo/png/montaroo-znak-kolor-ciemne-64.png" alt="" width="36" height="36"><span>{L['by']}</span><span>{daty}</span><span>{mins} {L['read']}</span></div>
 </div>
 {hero_img(w['foto'], w.get('foto_alt', '')) if w.get('foto') else ''}
 <div class="lay">
  <article class="prose">
{body}
   {cta_box(L, lang, 'beta', 'section').replace('<section class="cta"', '<section class="cta" id="beta"')}
   <div class="autor"><img src="/assets/mail/m3-list.jpg" alt="{L['by']}" loading="lazy" width="72" height="72"><div><b>{L['by']}</b><small>{L['by_role']}</small><p>{L['bio']}</p></div></div>
  </article>
  <aside class="side"><p class="k">{L['toc']}</p><ol>{toc_html}</ol>
   <div class="mini"><b>{L['cta_h']}</b><p>{L['cta_k']}</p><a href="#beta">{L['join']}</a></div></aside>
 </div>
 {f'<section class="wiecej"><h2>{L["more"]}</h2><div class="lista">{karty}</div></section>' if karty else ''}
</main>'''
            page = szkielet(L, lang, title=w.get('seo_title') or w['title'] + ' · Montaroo', desc=w['desc'], canon=url,
                            alt_pairs=alt if pair else [(lang, url)], og_img=w['og'], ld=ld, body=body_html, otype='article')
            d = os.path.join(base_dir, w['slug']); os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page)
            sm.append((url, w.get('updated', w['date']), alt if pair else None))
        # indeks
        karty = ''.join(karta(x, L, 'h2') for x in wpisy)
        idx_url = SITE + L['base']
        ld = {'@context': 'https://schema.org', '@type': 'Blog', 'name': L['blog_t'], 'url': idx_url, 'inLanguage': lang,
              'publisher': {'@type': 'Organization', 'name': 'Montaroo', 'url': SITE + '/'},
              'blogPost': [{'@type': 'BlogPosting', 'headline': x['title'], 'url': url_wpisu(x), 'datePublished': x['date']} for x in wpisy]}
        body_html = f'''<main class="wrap">
 <p class="crumbs"><a href="{L['home']}">Montaroo</a> / <span>{L['blog_t']}</span></p>
 <div class="hero"><h1>{L['idx_h']}</h1><p class="lead">{L['idx_lead']}</p></div>
 <div class="lista">{karty}</div>
 {cta_box(L, lang, 'beta', 'section').replace('<section class="cta"', '<section class="cta" id="beta"')}
</main>'''
        alt_idx = [('en', SITE + '/blog/'), ('pl', SITE + '/pl/blog/')]
        ogi = os.path.join(ROOT, 'assets', 'blog', f'og-{lang}-index.jpg'); og_obraz(L['idx_h'], L['blog_t'], ogi)
        page = szkielet(L, lang, title=L['idx_title'], desc=L['idx_desc'], canon=idx_url, alt_pairs=alt_idx,
                        og_img=f'{SITE}/assets/blog/og-{lang}-index.jpg', ld=ld, body=body_html)
        open(os.path.join(base_dir, 'index.html'), 'w', encoding='utf-8').write(page)
        sm.append((idx_url, max([x.get('updated', x['date']) for x in wpisy] or [datetime.date.today().isoformat()]), alt_idx))
        # RSS
        items = ''.join(f'''<item><title>{esc(x['title'])}</title><link>{url_wpisu(x)}</link><guid>{url_wpisu(x)}</guid><pubDate>{datetime.datetime.combine(x['date_d'], datetime.time(8)).strftime('%a, %d %b %Y %H:%M:%S +0000')}</pubDate><description>{esc(x['desc'])}</description></item>''' for x in wpisy)
        open(os.path.join(base_dir, 'feed.xml'), 'w', encoding='utf-8').write(
            f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{esc(L["blog_t"])}</title><link>{idx_url}</link><description>{esc(L["idx_desc"])}</description><language>{lang}</language>{items}</channel></rss>')
    # sitemap: usuń stare wpisy /blog/ i dopisz aktualne
    sp = os.path.join(ROOT, 'sitemap.xml'); s = open(sp, encoding='utf-8').read()
    s = re.sub(r'<url><loc>https://montaroo\.com/(?:pl/)?blog/.*?</url>\n?', '', s, flags=re.S)
    add = ''
    for u, lm, alt in sm:
        al = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{x}"/>' for h, x in (alt or []))
        add += f'<url><loc>{u}</loc><lastmod>{lm}</lastmod>' + (f'\n {al}' if al else '') + '</url>\n'
    s = s.replace('</urlset>', add + '</urlset>')
    open(sp, 'w', encoding='utf-8').write(s)
    print('wpisy:', {l: len(v) for l, v in wszystkie.items()})


def karta(w, L, h):
    return f'''<a class="karta" href="{L['base']}{w['slug']}/"><img src="/assets/blog/{'karta' if w.get('foto') else 'og'}-{w['lang']}-{w['slug']}.jpg" alt="" loading="lazy" width="{800 if w.get('foto') else 1200}" height="{420 if w.get('foto') else 630}"><div><p class="k">{esc(w.get('kicker', L['blog_t']))}</p><{h}>{w['title']}</{h}><p>{w['desc']}</p></div></a>'''


if __name__ == '__main__':
    buduj()
