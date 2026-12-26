"""Zgłasza strony z sitemap.xml do wyszukiwarek z IndexNow (Bing, Yandex, Seznam…; Google tego nie używa).
Uruchom PO wypchnięciu na stronę:  python _zrodlo/indexnow.py            (wszystkie adresy)
                                   python _zrodlo/indexnow.py 2026-12-26 (tylko zmienione od tego dnia)
Klucz leży w pliku <klucz>.txt w katalogu głównym – jest publiczny z założenia, nie usuwać."""
import json, os, re, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KLUCZ = '64f5a3d016ed4292c25b8522242bd7a0'
od = sys.argv[1] if len(sys.argv) > 1 else ''
s = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
adresy = [u for u, d in re.findall(r'<loc>(.*?)</loc><lastmod>(.*?)</lastmod>', s) if d >= od]
dane = json.dumps({'host': 'montaroo.com', 'key': KLUCZ, 'keyLocation': f'https://montaroo.com/{KLUCZ}.txt', 'urlList': adresy}).encode()
r = urllib.request.urlopen(urllib.request.Request('https://api.indexnow.org/indexnow', dane, {'Content-Type': 'application/json; charset=utf-8'}), timeout=30)
print(r.status, len(adresy), 'adresów')
