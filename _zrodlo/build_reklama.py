# -*- coding: utf-8 -*-
"""3 warianty strony montaroo.com pod ruch z reklam Meta (EN) -> warianty/reklama-a|b|c + warianty/reklama/ (porównanie).
Uruchom: python _zrodlo/build_reklama.py   (zmień teksty niżej, nic nie edytuj w HTML)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_soon as bs
ROOT = bs.ROOT
PRE = '../../'
CSS = '''
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:16px 0 0;padding:0}
.chips li{font:600 13px/1 Inter,sans-serif;background:var(--karta);box-shadow:inset 0 0 0 1px #10251f24;border-radius:999px;padding:9px 13px}
.chips li::before{content:"✓";color:var(--euk);margin-right:7px}
.lead+.chips{margin-bottom:26px}
.proof{position:relative;border-radius:18px;overflow:hidden;box-shadow:0 18px 40px -22px #10251fcc,0 0 0 1px #10251f1f;background:var(--noc);aspect-ratio:16/9;width:100%}
.proof video{width:100%;height:100%;object-fit:cover;display:block}
.proof b{position:absolute;left:12px;bottom:12px;background:var(--noc);color:var(--piasek);font:600 13px/1 Inter,sans-serif;padding:9px 12px;border-radius:12px 12px 12px 4px}
@media (max-width:860px){.chips{justify-content:center}}
'''
def chips(*a): return '</p><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in a) + '</ul><p hidden>'
V = {
 'a': dict(k='Free beta · Windows', h='Turn your trip clips into a film. Automatically.',
   p='Drop in the folder of GoPro, DJI and phone clips. Montaroo cuts them to the music into a film with chapters and a story. Offline, on your Windows PC.' + chips('No account', 'Runs offline', 'Free version'),
   f_btn='Get early access', f_note='A welcome email now, then one when the Windows beta opens. No spam, unsubscribe any time. <a href="/privacy/">Privacy</a>'),
 'b': dict(k='Real result · our USA road trip', h='1,434 clips in. One film out.',
   p='This film was cut automatically from 10 days of road-trip footage: chapters, cuts on the beat, a route map. Montaroo does it offline, on your Windows PC.',
   f_btn='Join the beta list'),
 'c': dict(k='Early access', h='Be first to turn your trips into films.',
   p='Join the list and get the Windows beta before everyone else.' + chips('Early beta access', 'Founders’ discount for the first 500 *', 'No account, no cloud'),
   f_btn='Save my spot', f_note='* offer to be confirmed. A welcome email now, then one when the beta opens. No spam, unsubscribe any time. <a href="/privacy/">Privacy</a>'),
}
VIDEO = (f'<div class="proof"><video autoplay muted loop playsinline preload="metadata" poster="{PRE}assets/video/probka-poster.jpg">'
         f'<source src="{PRE}assets/video/probka-usa.mp4" type="video/mp4"></video><b>Made automatically by Montaroo</b></div>')
for key, over in V.items():
    L = {**bs.T['en'], **over, 'pre': PRE, 'other': PRE + 'pl/'}
    html = bs.page(L, {'css': CSS + ('.sizer{display:none}' if key == 'b' else '')})
    html = html.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<meta name="robots" content="noindex">', 1)
    if key == 'b':
        html = html.replace('<div class="sizer"></div>', VIDEO, 1).replace('<div class="stage">', '<div class="stage" hidden>', 1) \
                   .replace('<div class="timeline">', '<div class="timeline" hidden>', 1)
    out = os.path.join(ROOT, 'warianty', f'reklama-{key}', 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html); print('ok', out)

OPIS = {
 'a': ('A · Korzyść wprost', 'Zmienia tylko tekst: nagłówek mówi, co dostajesz, trzy plakietki zdejmują obiekcje (konto, internet, cena). Animacja kangurka zostaje. Najbezpieczniejsza, najszybsza do wdrożenia.'),
 'b': ('B · Dowód: prawdziwy film', 'Animację zastępuje film z programu (Twój wyjazd do USA, 1 434 nagrania → film). Najmocniej pokazuje produkt. Najcięższa (4 MB wideo), ale dobrze współgra z reklamą wideo.'),
 'c': ('C · Powód do zapisu', 'Obiecuje coś za zapis: dostęp przed innymi i rabat dla pierwszych 500 osób. Zwykle daje najwięcej zapisów, ale rabat to decyzja biznesowa — do potwierdzenia przez Ciebie.'),
}
cards = ''.join(f'''<section><h2>{t}</h2><p>{d}</p><div class="fr"><iframe src="../reklama-{k}/index.html" title="{t}" loading="lazy"></iframe></div><a href="../reklama-{k}/index.html">Otwórz pełny ekran ↗</a></section>''' for k, (t, d) in OPIS.items())
page = f'''<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Montaroo · warianty strony pod reklamę</title>
<style>body{{margin:0;background:#F4E9D6;color:#10251F;font:400 16px/1.55 Inter,system-ui,sans-serif}}header{{padding:28px clamp(16px,4vw,48px) 8px}}h1{{font:800 clamp(26px,4vw,38px)/1.1 system-ui;margin:0 0 6px}}header p{{margin:0;color:#3E5A50}}
main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px;padding:16px clamp(16px,4vw,48px) 48px}}section{{background:#FBF6EC;border-radius:18px;padding:18px;box-shadow:0 0 0 1px #10251f1f}}h2{{margin:0 0 6px;font-size:20px}}section p{{margin:0 0 12px;color:#3E5A50;font-size:15px}}
.fr{{height:640px;border-radius:12px;overflow:hidden;box-shadow:0 0 0 1px #10251f24;background:#F4E9D6}}iframe{{width:200%;height:200%;border:0;transform:scale(.5);transform-origin:0 0}}section a{{display:inline-block;margin-top:10px;font-weight:600}}</style></head>
<body><header><h1>Warianty strony pod reklamę Meta</h1><p>Trzy propozycje górnej części montaroo.com. Wybierz jedną (albo „A z elementem z B”) — resztę dopracuję procentami.</p></header><main>{cards}</main></body></html>'''
out = os.path.join(ROOT, 'warianty', 'reklama', 'index.html'); os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(page); print('ok', out)
