"""Checklista „jak filmować wyjazd” (lead magnet do maila powitalnego). PDF A4 EN i PL → assets/checklista/.
Uruchom: python _zrodlo/checklista/build_checklista.py  (wymaga playwright + Chrome)"""
import os, asyncio
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = os.path.join(ROOT, 'assets', 'checklista'); os.makedirs(OUT, exist_ok=True)
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
F = 'file://' + ROOT + '/assets/fonts/'
T = {
 'en': dict(file='montaroo-trip-filming-checklist.pdf', k='Free checklist · montaroo.com', h='Film your trip so it edits itself',
  lead='A one-page checklist from an airline pilot who came home from a 10-day road trip with 1,434 clips. Print it, or keep it on your phone.',
  cols=[('Before you go', ['Clear the cards and phone storage. Pack a second card.', 'Set the date and time on every camera and drone. Your film is sorted by them.', 'Turn on location on your phone camera. It puts place names and the route map in your film.', 'Agree who films what: one person on the drone, everyone else on phones.', 'Shoot 4K at 30 fps unless you plan slow motion. Keep it the same on all cameras.']),
        ('While you’re there', ['Every new place: one wide shot first (5–10 s, still). That’s your chapter opener.', 'Hold each shot 5 seconds. Count it in your head. Very short clips are hard to use.', 'Film people, not only views. Faces are what you’ll rewatch in 5 years.', 'Move with a purpose: a slow walk forward, a pan, a reveal. No zig-zags.', 'Drone: one high, slow, wide flight per spot. It opens the day in the film.', 'Grab 10 s of ambient sound: waves, street, rain.', 'Film the in-between: the car, the trail, the food, the tired evening.']),
        ('After you get home', ['Within a week: copy everything into one folder. Ask everyone for their phone clips now.', 'Back the folder up on a second drive.', 'Don’t rename files. Dates and GPS do the sorting.', 'Pick the length first: a 60 s highlight or an 8–12 min film.', 'Let Montaroo do the rest: it watches every clip, keeps the days in order and cuts to the music. Offline, on your Windows PC.'])],
  foot='Hop from footage to film. · montaroo.com'),
 'pl': dict(file='montaroo-checklista-filmowania-wyjazdu.pdf', k='Darmowa checklista · montaroo.com', h='Filmuj wyjazd tak, żeby sam się zmontował',
  lead='Jedna strona od pilota liniowego, który z 10-dniowego road tripu wrócił z 1 434 nagraniami. Wydrukuj albo trzymaj w telefonie.',
  cols=[('Przed wyjazdem', ['Wyczyść karty i pamięć telefonu. Spakuj drugą kartę.', 'Ustaw datę i godzinę w każdej kamerze i dronie. Po nich układa się film.', 'Włącz lokalizację w aparacie telefonu. Dzięki niej w filmie będą nazwy miejsc i mapa trasy.', 'Ustalcie, kto co nagrywa: jedna osoba dron, reszta telefony.', 'Nagrywaj 4K w 30 kl./s, chyba że planujesz zwolnienia. Ustaw to samo na wszystkich kamerach.']),
        ('Na miejscu', ['Każde nowe miejsce: najpierw jedno szerokie ujęcie (5–10 s, bez ruchu). To otwarcie rozdziału.', 'Trzymaj każde ujęcie 5 sekund. Licz w głowie. Bardzo krótkie klipy trudno wykorzystać.', 'Nagrywaj ludzi, nie tylko widoki. Za 5 lat będziesz oglądać twarze.', 'Ruch z sensem: powolny krok do przodu, panorama, odsłonięcie widoku. Bez zygzaków.', 'Dron: jeden wysoki, powolny, szeroki przelot w każdym miejscu. Otworzy dzień w filmie.', 'Nagraj 10 s samego dźwięku: fale, ulica, deszcz.', 'Nagrywaj to, co pomiędzy: auto, szlak, jedzenie, zmęczony wieczór.']),
        ('Po powrocie', ['W ciągu tygodnia: zgraj wszystko do jednego folderu. Poproś wszystkich o nagrania z telefonów od razu.', 'Zrób kopię folderu na drugim dysku.', 'Nie zmieniaj nazw plików. Daty i GPS zrobią porządek.', 'Najpierw wybierz długość: skrót 60 s albo film 8–12 min.', 'Resztę zrobi Montaroo: obejrzy każde nagranie, ułoży dni po kolei i potnie do muzyki. Offline, na komputerze z Windows.'])],
  foot='Od nagrań do filmu jednym skokiem. · montaroo.com'),
}
CSS = f'''@font-face{{font-family:G;font-weight:800;src:url({F}gabarito-latin-800-normal.woff2)}}@font-face{{font-family:G;font-weight:800;src:url({F}gabarito-latin-ext-800-normal.woff2);unicode-range:U+0100-024F}}
@font-face{{font-family:I;font-weight:400;src:url({F}inter-latin-400-normal.woff2)}}@font-face{{font-family:I;font-weight:400;src:url({F}inter-latin-ext-400-normal.woff2);unicode-range:U+0100-024F}}
@font-face{{font-family:I;font-weight:600;src:url({F}inter-latin-600-normal.woff2)}}@font-face{{font-family:I;font-weight:600;src:url({F}inter-latin-ext-600-normal.woff2);unicode-range:U+0100-024F}}
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;width:210mm;height:297mm;background:#F4E9D6;color:#10251F;font:400 10.6pt/1.42 I,sans-serif;position:relative}}
.top{{background:#10251F;color:#F4E9D6;padding:14mm 14mm 10mm;position:relative}}.top .lg{{height:9mm;display:block;margin-bottom:8mm}}
.k{{font:600 8pt I;letter-spacing:.14em;text-transform:uppercase;color:#E2642A;margin:0 0 3mm}}
h1{{font:800 27pt/1.03 G,sans-serif;margin:0 0 4mm;max-width:150mm}}.lead{{margin:0;color:#F4E9D6cc;max-width:150mm}}
.z{{position:absolute;right:14mm;top:12mm;width:22mm}}
.cols{{padding:9mm 14mm 0;display:grid;grid-template-columns:1fr 1fr 1fr;gap:7mm}}
h2{{font:800 14pt G,sans-serif;margin:0 0 3mm;padding-bottom:2mm;border-bottom:2px solid #E2642A}}
ul{{list-style:none;margin:0;padding:0}}li{{position:relative;padding-left:7mm;margin:0 0 3.2mm}}
li:before{{content:"";position:absolute;left:0;top:.6mm;width:3.8mm;height:3.8mm;border:1.6px solid #10251F;border-radius:1mm;background:#FFFBF4}}
.foot{{position:absolute;left:14mm;right:14mm;bottom:10mm;display:flex;justify-content:space-between;font:600 8.5pt I;color:#2E6150;border-top:1px solid #10251F22;padding-top:3mm}}'''


async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        pg = await b.new_page()
        for lang, t in T.items():
            cols = ''.join(f'<section><h2>{h}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></section>' for h, items in t['cols'])
            html = f'''<!doctype html><html lang="{lang}"><meta charset="utf-8"><style>{CSS}</style><body>
<div class="top"><img class="lg" src="file://{ROOT}/brand/logo/png/montaroo-poziome-kolor-ciemne.png" alt="montaroo"><img class="z" src="file://{ROOT}/brand/logo/png/montaroo-znak-kolor-ciemne-512.png" alt="">
<p class="k">{t['k']}</p><h1>{t['h']}</h1><p class="lead">{t['lead']}</p></div>
<div class="cols">{cols}</div><div class="foot"><span>{t['foot']}</span><span>Daniel Popiel · Montaroo</span></div></body></html>'''
            hp = os.path.join(OUT, f'_{lang}.html'); open(hp, 'w', encoding='utf-8').write(html)
            await pg.goto('file://' + hp); await pg.wait_for_timeout(600)
            await pg.pdf(path=os.path.join(OUT, t['file']), format='A4', print_background=True)
            await pg.set_viewport_size({'width': 794, 'height': 1123})
            await pg.screenshot(path=os.path.join(OUT, f'podglad-{lang}.png'))
            os.remove(hp)
        await b.close()

asyncio.run(main())
