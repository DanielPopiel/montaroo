"""Nowa wersja strony PL i EN (PL zatwierdzona 28.11.2026, EN to samo po angielsku): hak-pytanie w kadrze zamiast bramki na cały ekran, film v2,
sekcje „Kto za tym stoi”, „Czym różni się Montaroo od…” i FAQ.
Używa: build_historia.py (strona na żywo, podglad=False) i build_pl_nowa_podglad.py (podglad=True)."""
import re


def ulepsz(s, lang='pl', pre='../', v2='1', podglad=False):
    T = TXT[lang]
    def rep(a, b, n=1):
        nonlocal s
        assert a in s, 'pl_nowa: brak fragmentu ' + a[:80]
        s = s.replace(a, b) if n == 0 else s.replace(a, b, n)

    P = pre
    rep('<video id="vid" muted', f'<video id="vid" poster="{P}assets/video/film-20s-16x9-v2.jpg" muted')
    s = re.sub(r'historia(\.pl)?\.js\?v=[0-9a-f]+', lambda m: f'historia{m.group(1) or ""}.v2.js?v=' + v2, s)
    s = re.sub(r'<link[^>]*haczyk\.css[^>]*>', '', s)
    s = re.sub(r'<script[^>]*haczyk\.js[^>]*></script>\n?', '', s)
    for x, y in T['zam']: rep(x, y)
    s = re.sub(r'(<h1 id="h1">.*?</h1>)', lambda m: m.group(1) + '\n  <p class="lm">' + T['lm'] + '</p>', s, count=1, flags=re.S)
    rep('</div>\n  <p class="cap">', f'</div>\n  <button type="button" class="pf" id="pf">{T["pf"]}</button>\n  <p class="cap">')

    pass
    zn = lambda c: ('<span class="cmk">✓</span> ' + c[1:]) if c[:1] == '+' else ('<span class="cmn">–</span> ' + c[1:]) if c[:1] == '-' else c
    wiersze = [(w[0],) + tuple(zn(c) for c in w[1:]) for w in T['wiersze']]
    marki = ('Montaroo', 'PowerDirector · Auto Edit', 'Clipchamp · auto compose')
    gl = '<div class="cr gl"><span></span>' + ''.join(f'<span>{m}</span>' for m in marki) + '</div>'
    rows = ''.join('<div class="cr"><span class="cl">' + w[0] + '</span>' +
                   ''.join(f'<span data-m="{m}">{c}</span>' for m, c in zip(marki, w[1:])) + '</div>' for w in wiersze)
    POR = f'''
<section class="nx por">
 <p class="k">{T['por_k']}</p>
 <h2>{T['por_h']}</h2>
 <div class="ct" role="table" aria-label="{T['por_l']}">{gl}{rows}</div>
 <p class="pz">{T['pz']}</p>
 <p class="pzm">{T['pzm']}</p>
</section>'''

    import build_blog as bb   # poradniki z bloga: linki ze strony głównej pomagają Google znaleźć każdy wpis
    linki = ''.join(f'<li><a href="{bb.T[lang]["base"]}{w["slug"]}/">{w["title"]}</a></li>' for w in bb.czytaj_wpisy(lang))
    JAK = f'''
<section class="nx jak">
 {T['jak']}
</section>'''
    PORADY = f'''
<section class="nx porady">
 <p class="k">{T['por2_k']}</p>
 <h2>{T['por2_h']}</h2>
 <ul>{linki}</ul>
</section>'''

    EXTRA = f'''{JAK}
<section class="nx kto">
 <img src="{P}assets/mail/m3-list.jpg" alt="{T['kto_alt']}" loading="lazy">
 <div>{T['kto']}</div>
</section>{POR}
<section class="nx faq">
 {T['faq']}
</section>{PORADY}
<dialog id="fd"><button type="button" id="fdx" aria-label="{T['zamknij']}">×</button><video controls playsinline preload="none" poster="{P}assets/video/film-20s-16x9-v2.jpg" src="{P}assets/video/film-20s-16x9-v2.mp4"></video></dialog>
<style>
.kh{{position:absolute;inset:0;z-index:8;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:24px;background:radial-gradient(110% 120% at 50% 40%,#14302aee 0%,#0d1a16f2 60%,#070c0af7 100%);color:#F4E9D6;border-radius:inherit;transition:opacity .45s}}
.kh.out{{opacity:0;pointer-events:none}}
.kh .k1{{font:600 13px Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8FC3AE;margin:0 0 10px}}
.kh .k2{{font:800 clamp(28px,4.4vw,46px)/1.05 Gabarito,sans-serif;margin:0 0 22px;max-width:14ch}}
.kh .k2 em{{font-style:normal;color:#F2B544}}
.kh button{{font:700 16px Inter,sans-serif;border:0;border-radius:999px;padding:13px 24px;cursor:pointer;background:#E2642A;color:#10251F;box-shadow:0 0 0 4px #E2642A40}}
.kh .k3{{margin-top:12px;font:400 12px Inter,sans-serif;color:#F4E9D6aa;background:none;border:0;box-shadow:none;padding:4px;text-decoration:underline}}
.kh .kp{{position:absolute;left:24px;right:24px;bottom:18px;height:3px;background:#ffffff1f;border-radius:3px;overflow:hidden}}.kh .kp i{{display:block;height:100%;width:0;background:#F2B544;transition:width 5s linear}}
.player{{background:#10251F url({P}assets/video/film-20s-16x9-v2.jpg) center/cover}}
.pf{{display:block;margin:12px auto 0;background:none;border:0;color:var(--akcent);font:600 15px Inter,sans-serif;text-decoration:underline;cursor:pointer}}
.nx{{max-width:980px;margin:0 auto;padding:44px clamp(18px,4.5vw,56px)}}
.nx h2{{font-family:Gabarito,sans-serif;font-weight:800;font-size:clamp(26px,4vw,38px);line-height:1.08;color:var(--noc);margin:.2em 0 .5em}}
.nx p{{color:var(--cichy);font:16px/1.6 Inter,sans-serif;margin:0 0 .8em}}
.nx .k{{font:600 12px Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#3E7C68;margin:0}}
.kto{{display:grid;grid-template-columns:1fr 1.1fr;gap:36px;align-items:center;border-top:1px solid #10251F14}}
.kto img{{width:100%;border-radius:16px;display:block}}
.ct{{border-radius:16px;overflow:hidden;background:var(--karta);box-shadow:0 1px 0 #10251F10;margin:6px 0 18px}}
.cr{{display:grid;grid-template-columns:1.05fr 1.15fr 1fr 1fr;border-top:1px solid #10251F12}}
.cr>span{{padding:13px 16px;font:15px/1.45 Inter,sans-serif;color:var(--cichy)}}
.cr>span:nth-child(2){{background:#10251F;color:#F4E9D6;font-weight:600}}
.cr .cl{{font-weight:700;color:var(--noc)}}
.cr.gl{{border-top:0}}.cr.gl>span{{font:700 13px Inter,sans-serif;letter-spacing:.04em;color:var(--noc)}}.cr.gl>span:nth-child(2){{color:#F2B544;font-size:15px}}
.ct .cmk{{color:#3E7C68;font-weight:800}}.cr>span:nth-child(2) .cmk{{color:#F2B544}}.ct .cmn{{color:#10251F55;font-weight:800}}
.pz{{font-size:17px!important}}.pz b{{color:var(--noc)}}.pzm{{font-size:12px!important;opacity:.75}}
.faq details{{background:var(--karta);border-radius:14px;padding:16px 20px;margin:0 0 10px;box-shadow:0 1px 0 #10251F10}}
.faq summary{{font:700 17px Inter,sans-serif;color:var(--noc);cursor:pointer}}
.faq details p{{margin:10px 0 0}}
.cta2{{display:block;text-align:center;margin-top:22px;background:var(--ochra);color:#FFFBF4;font:700 17px Inter,sans-serif;padding:16px;border-radius:14px;text-decoration:none}}
#fd{{border:0;padding:0;background:#000;border-radius:14px;max-width:min(92vw,1000px)}}#fd::backdrop{{background:#000c}}#fd video{{display:block;width:100%;max-height:85vh}}
#fdx{{position:absolute;right:8px;top:6px;z-index:2;background:#000a;color:#fff;border:0;font-size:26px;width:40px;height:40px;border-radius:50%}}
.jak{{border-top:1px solid #10251F14}}.jak ol{{margin:18px 0 0;padding:0;list-style:none;counter-reset:k;display:grid;grid-template-columns:repeat(2,1fr);gap:18px 36px}}
.jak li{{counter-increment:k;position:relative;padding-left:44px;color:var(--cichy);font:16px/1.6 Inter,sans-serif}}
.jak li::before{{content:counter(k);position:absolute;left:0;top:0;font:800 26px/1.1 Gabarito,sans-serif;color:var(--akcent)}}.jak li b{{display:block;color:var(--noc)}}
.jak .krot{{max-width:68ch;font-size:17px}}
.porady ul{{margin:0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(2,1fr);gap:0 36px}}
.porady li{{border-top:1px solid #10251F14}}.porady a{{display:block;padding:14px 0;color:var(--noc);font:600 16px/1.4 Inter,sans-serif;text-decoration:none}}.porady a:hover{{color:var(--akcent);text-decoration:underline;text-underline-offset:3px}}
@media(max-width:700px){{.jak ol,.porady ul{{grid-template-columns:1fr}}}}
.lm{{display:none}}@media(max-width:900px){{.lm{{display:block;order:3;margin:-6px 0 14px;font:400 17px/1.45 Inter,sans-serif;color:var(--cichy)}}.lm b{{color:var(--noc)}}.wl{{order:4;margin-bottom:20px}}.scena{{order:5}}.lead{{order:6}}.chips{{order:7}}}}
@media(max-width:600px){{body:has(.cb.on){{padding-top:84px}}}}
@media(max-width:900px){{.kto{{grid-template-columns:1fr;gap:20px}}.nx{{padding-top:30px;padding-bottom:30px}}}}
@media(max-width:700px){{.cr.gl{{display:none}}.cr{{grid-template-columns:1fr;padding:12px 0 6px}}.cr>span{{padding:3px 16px;font-size:14px}}
 .cr .cl{{font-size:15px;padding-bottom:6px}}.cr>span[data-m]::before{{content:attr(data-m);display:block;font:700 11px Inter,sans-serif;letter-spacing:.06em;text-transform:uppercase;opacity:.65;margin-bottom:1px}}
 .cr>span:nth-child(2){{margin:0 10px 6px;border-radius:10px;padding:8px 12px}}.cr>span:nth-child(n+3){{padding-bottom:6px}}}}
</style>
<script>
(()=>{{const st=document.getElementById('stage');if(!st)return;document.body.setAttribute('data-hak','');
const k=document.createElement('div');k.className='kh';
k.innerHTML='{T['kh']}<div class="kp"><i></i></div>';
const go=(d,a)=>{{if(k.dataset.x)return;k.dataset.x=1;k.classList.add('out');setTimeout(()=>k.remove(),500);const H=window.HIST;if(H){{H.skocz(0);H.dzwiek(!!d)}}
 try{{if(window.fbq)fbq('trackCustom','HaczykStart',{{wariant:'pytanie',dzwiek:d?1:0,auto:a?1:0}})}}catch(_){{}}}};
k.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>go(b.dataset.d==='1'));
const w=setInterval(()=>{{if(window.GOTOWE&&window.HIST){{clearInterval(w);window.HIST.zamroz(0.2);st.appendChild(k);
 const io=new IntersectionObserver(e=>{{if(e[0].isIntersecting){{io.disconnect();requestAnimationFrame(()=>k.querySelector('.kp i').style.width='100%');setTimeout(()=>go(false,1),5000)}}}},{{threshold:.5}});io.observe(st);}}}},60);}})();
(()=>{{const v=new URLSearchParams(location.search).get('v');const h=document.getElementById('h1');
if(v==='lot')h.innerHTML='{T['lot']}';
const d=document.getElementById('fd');document.getElementById('pf').onclick=()=>{{d.showModal();d.querySelector('video').play()}};
document.getElementById('fdx').onclick=()=>{{d.querySelector('video').pause();d.close()}};}})();
</script>
'''
    if podglad:
        EXTRA += '''<div class="pod" style="position:fixed;right:8px;bottom:8px;opacity:.85;z-index:60;background:#E2642A;color:#10251F;font:700 11px Inter,sans-serif;letter-spacing:.08em;padding:6px 10px;border-radius:8px">PODGLĄD · nie wysyła zapisów</div>
<script>(()=>{const f=document.getElementById('wl');f.addEventListener('submit',e=>{e.preventDefault();e.stopImmediatePropagation();document.getElementById('wl-m').textContent='To podgląd – zapis nie został wysłany.'},true);})();</script>
'''
        rep('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">')
        rep('window.mpx=()=>{', 'window.mpx=()=>{return;')
    rep('</main>', '</main>' + EXTRA)
    return s


TXT = {
 'pl': dict(
  zam=[('<p class="k">Darmowa beta · Windows</p>', '<p class="k">Darmowa beta · Windows 10/11</p>'),
       ('<h1>Zamień nagrania z podróży w film. <em>Automatycznie.</em></h1>', '<h1 id="h1">Setki nagrań z wyjazdu. <em>Ani jednego filmu?</em></h1>'),
       ('<p class="lead">Wrzuć folder', '<p class="lead"><b>Montaroo zmontuje go za ciebie.</b> Wrzuć folder'),
       ('<li>Wersja darmowa</li>', '<li>Beta za darmo</li>'),
       ('<button type="submit">Chcę wcześniejszy dostęp</button>', '<button type="submit">Pobierz za darmo</button>'),
       ('<p class="wl-note">Mail powitalny teraz, potem jeden, gdy ruszy beta na Windows. Bez spamu, wypisujesz się jednym kliknięciem.',
        '<p class="wl-note"><b>Beta na Windows 10/11 (plik zip, 670 MB).</b> Podaj e-mail – pobieranie ruszy od razu, a mail powitalny przyjdzie z poradami. Bez spamu, wypisujesz się jednym kliknięciem.')],
  pf='▶ Zobacz cały film z USA (20 s)',
  lm='<b>Montaroo zmontuje go za ciebie.</b> Wrzucasz folder z nagraniami, dostajesz gotowy film.',
  wiersze=[('Co dostajesz', 'Pełny film z całego wyjazdu', 'Skrót 15 s, 90 s albo dłuższy film', 'Film z wybranych ujęć'),
           ('Rozdziały po dniach i mapa trasy', '+Tak', '-Nie', '-Nie'),
           ('Kolejność wyjazdu', '+Zawsze chronologicznie', 'Program wybiera ujęcia', 'Może zmienić kolejność klipów'),
           ('Gdzie działa', 'Na twoim komputerze, bez internetu', 'Program na komputer', 'Aplikacja, wymaga konta Microsoft'),
           ('Cena', 'Jednorazowo, bez abonamentu (beta za darmo)', 'Za darmo ze znakiem wodnym, pełna wersja w abonamencie', 'Za darmo, eksport do 1080p')],
  por_k='Znasz inne programy?', por_h='Czym różni się Montaroo od PowerDirectora i Clipchampa',
  por_l='Porównanie Montaroo z PowerDirector Auto Edit i Clipchamp auto compose',
  pz='<b>Potrzebujesz 15-sekundowego klipu na Instagram?</b> Clipchamp wystarczy. <b>Chcesz film z całego wyjazdu, który obejrzysz za kilka lat?</b> Do tego jest Montaroo.',
  pzm='Według informacji producentów, stan na listopad 2026.',
  kto_alt='Kadry z filmu z road tripu po USA, zmontowanego w Montaroo',
  kto="""<p class="k">Kto za tym stoi</p>
 <h2>Cześć, tu Daniel. Jestem pilotem.</h2>
 <p>Z każdego wyjazdu wracałem z setkami nagrań i żadnym filmem – bo kto ma wieczór na oś czasu? Więc napisałem program, który robi to za mnie. Film z naszego road tripu po USA złożył Montaroo z 1&nbsp;434 nagrań.</p>
 <p>Teraz szukam pierwszych osób, które sprawdzą go na swoich nagraniach. Każde zgłoszenie czytam sam.</p>""",
  faq="""<p class="k">Zanim się zapiszesz</p>
 <h2>Krótko o tym, co ważne</h2>
 <details open><summary>Ile to kosztuje?</summary><p>Beta jest darmowa. Po premierze Montaroo będzie płatne <b>jednorazowo, bez abonamentu</b>. Osoby z listy dostaną cenę na start, a testerzy, którzy wypełnią krótką ankietę, <b>50% zniżki</b> na pełną wersję.</p></details>
 <details><summary>Jak zainstalować?</summary><p>Rozpakuj pobrany zip (prawy przycisk → „Wyodrębnij wszystkie”) i kliknij dwa razy <b>Montaroo</b>. Nic nie trzeba instalować. Program nie ma jeszcze podpisu cyfrowego, więc Windows może pokazać „System Windows ochronił ten komputer” – kliknij <b>Więcej informacji → Uruchom mimo to</b>.</p></details>
 <details><summary>Jaki komputer jest potrzebny?</summary><p>Windows 10 lub 11 (64-bit), przeglądarka Chrome albo Edge i kilka GB wolnego miejsca na projekty. Karta graficzna przyspiesza zapis filmu, ale nie jest wymagana. W becie do 31.01.2027 wszystko jest odblokowane, także 4K.</p></details>
 <details><summary>Czy moje nagrania gdzieś wysyłacie?</summary><p>Nie. Montaroo działa offline – nagrania nie opuszczają twojego komputera.</p></details>
 <a class="cta2" href="#wl-e">Pobierz za darmo</a>""",
  jak="""<p class="k">Jak to działa</p>
 <h2>Program do automatycznego montażu filmów z podróży</h2>
 <p class="krot">Montaroo to program na Windows 10 i 11, który sam montuje film z całego wyjazdu. Zamiast układać klipy na osi czasu, wskazujesz folder z nagraniami i zdjęciami, a dostajesz gotowy film, w którym wszystko możesz jeszcze zmienić.</p>
 <ol><li><b>Wskazujesz folder</b>GoPro, dron DJI, telefony całej rodziny i zdjęcia – wszystko razem, nawet ponad tysiąc plików.</li>
 <li><b>Montaroo ogląda każde nagranie</b>Ocenia ostrość, światło, ruch i twarze i wybiera sekundy, które warto pokazać.</li>
 <li><b>Tnie do muzyki</b>Dobiera utwory i układa cięcia w ich rytm, dzień po dniu, w kolejności wyjazdu.</li>
 <li><b>Poprawiasz i zapisujesz</b>Rozdziały, nazwy miejsc i mapa trasy są już gotowe. Zmieniasz, co chcesz, i zapisujesz film do 4K albo pionowy na Reels.</li></ol>""",
  por2_k='Poradniki', por2_h='Jak zrobić dobry film z wyjazdu',
  zamknij='Zamknij',
  kh='<p class="k1">10 dni w USA · 1&nbsp;434 nagrania</p><p class="k2">Co z tego zrobi <em>Montaroo?</em></p><button type="button" data-d="1">▶ Pokaż z dźwiękiem</button><button type="button" class="k3" data-d="0">bez dźwięku</button>',
  lot='Ten rok: setki nagrań. <em>Żadnego filmu.</em>'),
 'en': dict(
  zam=[('<p class="k">Free beta · Windows</p>', '<p class="k">Free beta · Windows 10/11</p>'),
       ('<h1>Turn your trip clips into a film. <em>Automatically.</em></h1>', '<h1 id="h1">Hundreds of trip clips. <em>Not a single film?</em></h1>'),
       ('<p class="lead">Drop in the folder', '<p class="lead"><b>Montaroo edits it for you.</b> Drop in the folder'),
       ('<li>Free version</li>', '<li>Free beta</li>'),
       ('<button type="submit">Get early access</button>', '<button type="submit">Download free</button>'),
       ('<p class="wl-note">A welcome email now, then one when the Windows beta opens. No spam, unsubscribe any time.',
        '<p class="wl-note"><b>Beta for Windows 10/11 (zip file, 670 MB).</b> Enter your email and the download starts right away, with a welcome email of tips. No spam, unsubscribe any time.')],
  pf='▶ Watch the full USA film (20 s)',
  lm='<b>Montaroo edits it for you.</b> Drop in a folder of clips, get a finished film.',
  wiersze=[('What you get', 'A full film of the whole trip', 'A 15 s or 90 s highlight, or a longer cut', 'A video from selected shots'),
           ('Chapters by day and a route map', '+Yes', '-No', '-No'),
           ('Order of the trip', '+Always chronological', 'The app picks the shots', 'May change the clip order'),
           ('Where it runs', 'On your PC, no internet needed', 'Desktop app', 'App, Microsoft account required'),
           ('Price', 'One-time, no subscription (free beta)', 'Free with a watermark, full version by subscription', 'Free, export up to 1080p')],
  por_k='Know other tools?', por_h='How Montaroo differs from PowerDirector and Clipchamp',
  por_l='Comparison of Montaroo, PowerDirector Auto Edit and Clipchamp auto compose',
  pz='<b>Need a 15-second clip for Instagram?</b> Clipchamp will do. <b>Want a film of the whole trip you’ll still watch years from now?</b> That’s what Montaroo is for.',
  pzm='Based on information from the makers, as of November 2026.',
  kto_alt='Frames from a USA road trip film edited by Montaroo',
  kto="""<p class="k">Who is behind it</p>
 <h2>Hi, I’m Daniel. I’m an airline pilot.</h2>
 <p>I came back from every trip with hundreds of clips and no film, because who has an evening for a timeline? So I wrote an app that does it for me. Montaroo put together our USA road trip film from 1,434 clips.</p>
 <p>Now I’m looking for the first people to try it on their own footage. I read every sign-up myself.</p>""",
  faq="""<p class="k">Before you sign up</p>
 <h2>The short version</h2>
 <details open><summary>How much does it cost?</summary><p>The beta is free. After launch Montaroo will be a <b>one-time purchase, no subscription</b>. People on the list get a launch price, and testers who fill in a short survey get <b>50% off</b> the full version.</p></details>
 <details><summary>How do I install it?</summary><p>Unzip the download (right-click → “Extract All”) and double-click <b>Montaroo</b>. Nothing to install. The app isn’t digitally signed yet, so Windows may show “Windows protected your PC” – click <b>More info → Run anyway</b>.</p></details>
 <details><summary>What computer do I need?</summary><p>Windows 10 or 11 (64-bit), Chrome or Edge, and a few GB of free space for projects. A graphics card speeds up saving the film but isn’t required. In the beta everything is unlocked until 31 Jan 2027, 4K included.</p></details>
 <details><summary>Do you upload my clips anywhere?</summary><p>No. Montaroo works offline, your clips never leave your computer.</p></details>
 <a class="cta2" href="#wl-e">Download free</a>""",
  jak="""<p class="k">How it works</p>
 <h2>An automatic video editor for whole trips</h2>
 <p class="krot">Montaroo is a Windows 10 and 11 app that edits a film of your whole trip by itself. Instead of arranging clips on a timeline, you point it at a folder of videos and photos and get a finished film, with everything still open to change.</p>
 <ol><li><b>Point it at a folder</b>GoPro, DJI drone, everyone’s phones and photos, all together. A thousand files is fine.</li>
 <li><b>Montaroo watches every clip</b>It checks sharpness, light, movement and faces, and picks the seconds worth showing.</li>
 <li><b>It cuts to the music</b>It chooses the tracks and places the cuts on the beat, day by day, in the order of the trip.</li>
 <li><b>Adjust and save</b>Chapters, place titles and the route map are already in. Change what you like, then save in up to 4K or vertical for Reels.</li></ol>""",
  por2_k='Guides', por2_h='How to make a trip film worth watching',
  zamknij='Close',
  kh='<p class="k1">10 days in the USA · 1,434 clips</p><p class="k2">What will <em>Montaroo</em> make of it?</p><button type="button" data-d="1">▶ Play with sound</button><button type="button" class="k3" data-d="0">without sound</button>',
  lot='This year: hundreds of clips. <em>No film.</em>'),
}
