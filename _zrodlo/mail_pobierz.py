"""Mail powitalny PL/EN od 12.12.2026: zapis na stronie = pobieranie bety, więc mail prowadzi do pobrania i pierwszego filmu
(zamiast „szukam testerów”). Wygląd jak wariant 11 + checklista. Wklejany ręcznie w MailerLite (automatyzacje „Copy of … Powitanie”,
edytor własnego HTML) – API MailerLite nie zmienia treści maili w automatyzacjach.
Wyjście: kampania/mail-beta/mail_pobierz_pl.html, mail_pobierz_en.html.   python _zrodlo/mail_pobierz.py"""
import os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{R}/kampania/mail-beta'
DL = 'https://pub-5518ad395fe14d878b86f94b351fedf1.r2.dev/Montaroo-beta-k7q2x9r4.zip'
F = 'font-family:Inter,Segoe UI,Helvetica,Arial,sans-serif;'
P = lambda t, mb=14: f'<p style="margin:0 0 {mb}px;font-size:16px;line-height:26px;">{t}</p>'

T = {
 'pl': dict(
  site='https://montaroo.com/pl/', subject='Twoje Montaroo 🦘 Pobierz i zrób pierwszy film',
  pre='Pobieranie ruszyło. 3 kroki do pierwszego filmu z wyjazdu.',
  play='m9-play.jpg', play_alt='Kadr z filmu Montaroo z przyciskiem odtwarzania',
  eyebrow='Twój program', h1='Montaroo jest twoje. Zrób pierwszy film z wyjazdu.',
  intro='Dzięki za zapis! Pobieranie ruszyło na stronie. Jeśli coś je przerwało albo zapisałeś(-aś) się z telefonu, pobierz program tutaj – na komputerze z Windows:',
  btn='Pobierz Montaroo (zip, 670 MB)',
  req='Windows 10 lub 11 (64-bit). W becie do 31.01.2027 wszystko jest odblokowane, także 4K.',
  kroki_h='Jak zacząć',
  kroki=['<strong>Rozpakuj zip</strong> – prawy przycisk → „Wyodrębnij wszystkie”. Nic nie trzeba instalować.',
         '<strong>Kliknij dwa razy Montaroo.</strong> Program nie ma jeszcze podpisu cyfrowego, więc Windows może pokazać „System Windows ochronił ten komputer” – kliknij <strong>Więcej informacji → Uruchom mimo to</strong>.',
         '<strong>Wybierz folder z nagraniami</strong> z wyjazdu (telefon, GoPro, DJI – co masz) i kliknij <strong>„Ułóż film”</strong>.'],
  roz_alt='Rozdziały filmu: W drodze, Grand Canyon, Monument Valley',
  roz='Program sam wybierze najlepsze ujęcia, potnie je w rytm muzyki i podzieli wyjazd na rozdziały z nazwami miejsc. Poprawki robisz myszą albo słowami.',
  ops_h='Jak poszło?',
  ops='Odpisz na tego maila: co ci się spodobało, co nie zadziałało, gdzie się zgubiłeś(-aś). Zrzut ekranu bardzo pomaga. Każdą odpowiedź czytam sam, a testerzy, którzy podzielą się opinią, dostaną <strong>50% zniżki</strong> na pełną wersję.',
  ch_k='Prezent na start', ch_h='Checklista: filmuj wyjazd tak, żeby sam się zmontował',
  ch_p='Jedna strona: co ustawić przed wyjazdem, co nagrywać na miejscu i co zrobić po powrocie.',
  ch_a='Pobierz checklistę (PDF) →', ch_pdf='montaroo-checklista-filmowania-wyjazdu.pdf', ch_img='podglad-pl.png', ch_alt='Checklista',
  podpis='twórca Montaroo, pilot liniowy',
  stopka='Dostajesz tego maila, bo zapisałeś(-aś) się na montaroo.com.', wypisz='Wypisz się'),
 'en': dict(
  site='https://montaroo.com/', subject='Your Montaroo 🦘 Download it and make your first film',
  pre='Your download has started. 3 steps to your first trip film.',
  play='m9-play-en.jpg', play_alt='Frame from a Montaroo film with a play button',
  eyebrow='Your app', h1='Montaroo is yours. Make your first trip film.',
  intro='Thanks for signing up! Your download started on the website. If something interrupted it, or you signed up on your phone, get the app here – on a Windows PC:',
  btn='Download Montaroo (zip, 670 MB)',
  req='Windows 10 or 11 (64-bit). In the beta everything is unlocked until 31 Jan 2027, 4K included.',
  kroki_h='How to start',
  kroki=['<strong>Unzip it</strong> – right-click → “Extract All”. Nothing to install.',
         '<strong>Double-click Montaroo.</strong> The app isn’t digitally signed yet, so Windows may show “Windows protected your PC” – click <strong>More info → Run anyway</strong>.',
         '<strong>Pick the folder with your trip clips</strong> (phone, GoPro, DJI, whatever you have) and click <strong>“Make my film”</strong>.'],
  roz_alt='Film chapters: On the road, Grand Canyon, Monument Valley',
  roz='Montaroo picks the best shots, cuts them to the beat of the music and splits the trip into chapters with place names. You fine-tune it with the mouse or in plain words.',
  ops_h='How did it go?',
  ops='Just reply to this email: what you liked, what didn’t work, where you got lost. A screenshot helps a lot. I read every reply myself, and testers who share feedback get <strong>50% off</strong> the full version.',
  ch_k='A small welcome gift', ch_h='Checklist: film your trip so it edits itself',
  ch_p='One page: what to set before you go, what to shoot while you’re there and what to do when you get home.',
  ch_a='Download the checklist (PDF) →', ch_pdf='montaroo-trip-filming-checklist.pdf', ch_img='podglad-en.png', ch_alt='Checklist',
  podpis='maker of Montaroo, airline pilot',
  stopka='You are getting this email because you signed up on montaroo.com.', wypisz='Unsubscribe'),
}


def krok(n, t):
    return (f'<tr><td valign="top" style="padding:0 12px 12px 0;"><span style="display:inline-block;width:26px;height:26px;border-radius:50%;background:#E2642A;'
            f'color:#10251F;font:700 14px/26px Inter,Arial,sans-serif;text-align:center;">{n}</span></td><td style="padding:2px 0 12px;{F}font-size:16px;line-height:24px;color:#10251F;">{t}</td></tr>')


def mail(lang):
    L = T[lang]
    kroki = ''.join(krok(i + 1, t) for i, t in enumerate(L['kroki']))
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only">
<title>{L['subject']}</title><style>
@media (max-width:620px) {{ .wrap {{ width: 100%!important; }} .pad {{ padding-left: 22px!important; padding-right: 22px!important; }} h1 {{ font-size: 26px!important; line-height: 32px!important; }} }}
</style>
</head>
<body style="margin: 0; padding: 0; background: #F4E9D6;">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;">{L['pre']}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F4E9D6;"><tbody><tr><td align="center" style="padding:28px 10px;">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#FFFBF4;border-radius:14px;overflow:hidden;">
<tbody><tr><td style="background:#10251F;padding:24px 40px 20px;" class="pad"><a href="{L['site']}" style="color: #E2642A; text-decoration: none;"><img src="https://montaroo.com/brand/logo/png/montaroo-poziome-kolor-ciemne.png" width="170" alt="montaroo" style="display:block;width:170px;height:auto;border:0;"></a></td></tr>
<tr><td style="background:#10251F;padding:0;"><a href="{L['site']}" style="color: #E2642A;"><img src="https://montaroo.com/assets/mail/{L['play']}" width="600" alt="{L['play_alt']}" style="display:block;width:100%;max-width:600px;height:auto;border:0;"></a></td></tr>
<tr><td style="height:6px;background:#E2642A;line-height:6px;font-size:6px;"> </td></tr>
<tr><td class="pad" style="padding:34px 40px 36px;{F}color:#10251F;">
<p style="margin:0 0 10px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#3E7C68;font-weight:700;">{L['eyebrow']}</p>
<h1 style="margin:0 0 16px;font-size:30px;line-height:36px;font-weight:800;color:#10251F;">{L['h1']}</h1>
{P(L['intro'], 18)}
<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tbody><tr><td style="background:#E2642A;border-radius:999px;">
<a href="{DL}" style="display: inline-block; padding: 14px 28px; {F} font-size: 16px; font-weight: 700; color: #FFFBF4; text-decoration: none;">{L['btn']}</a></td></tr></tbody></table>
<p style="margin:10px 0 26px;font-size:13px;line-height:20px;color:#5b6b66;">{L['req']}</p>
<p style="margin:0 0 12px;font-size:18px;line-height:24px;font-weight:800;">{L['kroki_h']}</p>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 10px;"><tbody>{kroki}</tbody></table>
<img src="https://montaroo.com/assets/mail/{'m7-rozdzialy.jpg' if lang == 'pl' else 'm7-rozdzialy-en.jpg'}" width="520" alt="{L['roz_alt']}" style="display:block;width:100%;max-width:520px;height:auto;border:0;border-radius:10px;margin:0 0 14px;">
{P(L['roz'], 22)}
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#10251F;border-radius:12px;margin:0 0 22px;"><tbody><tr><td style="padding:18px 20px;{F}font-size:15px;line-height:23px;color:#F4E9D6;">
<strong style="color:#F2B544;font-size:16px;">{L['ops_h']}</strong><br>{L['ops']}
</td></tr></tbody></table>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 22px;background:#F4E9D6;border-radius:12px;"><tbody><tr><td width="96" style="padding:16px 0 16px 16px;vertical-align:top;"><a href="https://montaroo.com/assets/checklista/{L['ch_pdf']}" style="color: #E2642A;"><img src="https://montaroo.com/assets/checklista/{L['ch_img']}" width="80" alt="{L['ch_alt']}" style="display:block;width:80px;height:auto;border:0;border-radius:4px;"></a></td><td style="padding:16px 18px;{F}color:#10251F;vertical-align:top;"><p style="margin:0 0 4px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#B4471A;font-weight:700;">{L['ch_k']}</p><p style="margin:0 0 8px;font-size:17px;line-height:23px;font-weight:800;">{L['ch_h']}</p><p style="margin:0 0 10px;font-size:14px;line-height:21px;">{L['ch_p']}</p><a href="https://montaroo.com/assets/checklista/{L['ch_pdf']}" style="font-size: 15px; font-weight: 700; color: #B4471A;">{L['ch_a']}</a></td></tr></tbody></table>
<p style="margin:28px 0 0;font-size:15px;line-height:24px;">Daniel<br><span style="color:#3E7C68;">{L['podpis']}</span></p></td></tr>
<tr><td class="pad" style="background:#10251F;padding:22px 40px;{F}font-size:12px;line-height:19px;color:#F4E9D6;"><strong style="color:#F2B544;">Hop from footage to film.</strong><br>{L['stopka']}<br><a href="{{$unsubscribe}}" style="color: #F2B544;">{L['wypisz']}</a></td></tr>
</tbody></table></td></tr></tbody></table>
</body>
</html>
'''


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for lang in T:
        p = f'{OUT}/mail_pobierz_{lang}.html'
        open(p, 'w', encoding='utf-8').write(mail(lang)); print('ok', p, '| temat:', T[lang]['subject'])
