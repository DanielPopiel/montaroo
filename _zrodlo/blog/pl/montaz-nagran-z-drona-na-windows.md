---
title: Jak zmontować nagrania z drona na Windows (D-Log M, LUT i szybki sposób)
seo_title: Montaż nagrań z drona na Windows: D-Log M, LUT, H.265 (2026)
desc: Szare nagrania D-Log M, pliki H.265, które się nie otwierają, i minuty krążenia nad jednym miejscem. Prosty sposób na nagrania z drona na Windows, od karty do gotowego filmu.
kicker: Poradnik · Film z drona
date: 2026-12-29
foto: dron-nad-droga
foto_alt: Ujęcie z drona: pusta droga przez pustynię na południowym zachodzie USA
pair: edit-drone-footage-on-windows
---

Dron daje najpiękniejsze ujęcia z całego wyjazdu. Daje też najbardziej kłopotliwe pliki: szare, wyprane z kolorów nagrania, filmy H.265, których Windows nie chce odtworzyć, i długie minuty powolnego lotu, z których warto zostawić pięć sekund.

Ten poradnik to praktyczny sposób na nagrania z drona na Windows, dla ludzi, którzy latają na wakacjach, a nie dla zawodowych koloryzatorów. Omawia trzy problemy, na które trafia prawie każdy: **odtwarzanie, kolor i długość**.

## Krok 1: Skopiuj kartę, nie montuj z niej

Zacznij od skopiowania całej karty SD do jednego folderu na komputerze, np. `Wyjazd 2026/Dron`. Nie montuj prosto z karty ani z drona podpiętego kablem: to wolne, a jeden wypięty kabel potrafi zepsuć projekt.

Zostaw oryginalne nazwy plików. Nazwy plików DJI i zapisany w nich czas nagrania pozwalają każdemu programowi (także automatycznemu) ułożyć ujęcia z drona we właściwej kolejności obok nagrań z telefonów.

Jeśli filmowało kilka osób, każde urządzenie wrzuć do osobnego podfolderu. Cały sposób opisaliśmy w tekście [jak zrobić jeden film z telefonów całej rodziny](/pl/blog/jeden-film-z-telefonow-calej-rodziny/).

## Krok 2: Naucz Windows odtwarzać H.265 (HEVC)

Wiele dronów DJI może nagrywać w H.265, czyli HEVC. Pliki są mniejsze przy tej samej jakości, ale na Windows często kończy się to czarnym podglądem, brakiem miniatury albo błędem w aplikacji Zdjęcia.

Winny jest kodek. Żeby odtwarzać H.265 we własnych aplikacjach, Windows potrzebuje dodatku **HEVC Video Extensions** ze sklepu Microsoft Store, a Microsoft sprzedaje go jako płatny dodatek ([Windows Central](https://www.windowscentral.com/microsoft-now-charging-hevc-video-extensions)). Na części komputerów producent instaluje go od razu. Masz trzy wyjścia:

- zainstalować rozszerzenie HEVC ze sklepu Microsoft Store,
- użyć programu z własnym dekoderem (ma go wiele płatnych edytorów i darmowe odtwarzacze, np. VLC),
- albo na następny wyjazd przełączyć drona na **H.264**, jeśli Twój model to umożliwia. Pliki są większe, ale otwierają się wszędzie.

Jeśli komputer nie radzi sobie nawet z odtwarzaniem, problemem może być 4K w wysokiej liczbie klatek, a nie kodek. Większość programów potrafi zrobić lżejsze kopie robocze (proxy) do montażu.

## Krok 3: Zdecyduj, co zrobić z D-Log M

D-Log M to płaski profil koloru w nowszych dronach DJI. Zachowuje więcej szczegółów w jasnym niebie i ciemnych cieniach, ale prosto z drona wygląda szaro i bez życia. Tak ma być: ten obraz jest do korekty.

[[grafika dron]]

Kolor możesz odzyskać na dwa proste sposoby:

- **Oficjalny LUT od DJI.** DJI udostępnia za darmo pliki LUT do swoich kamer na [stronie z LUT-ami](https://www.dji.com/lut). LUT to mały plik, który zamienia płaski obraz z powrotem w naturalne kolory. Prawie każdy program do montażu na Windows z korekcją koloru wczyta LUT w formacie `.cube`: nakładasz go na ujęcie, a potem poprawiasz jasność i nasycenie.
- **Odzyskiwanie koloru w DJI Fly.** Edytor w aplikacji DJI Fly ma opcję Color Recovery, która jednym dotknięciem nakłada LUT DJI na nagranie D-Log M. Według [DroneXL](https://dronexl.co/2025/10/30/dji-mini-5-pro-dlog-m-color-color-grading) działa m.in. z Air 3, Flip, Mavic 4 Pro i Mini 5 Pro. Wystarczy do pojedynczego klipu na Instagram, mniej do całego wyjazdu.

Nasza szczera rada na wakacje: **jeśli nie lubisz korekcji koloru, nagrywaj w profilu Normal.** Tracisz trochę rozpiętości tonalnej, ale każde ujęcie nadaje się od razu do filmu, lepiej pasuje do nagrań z telefonu i działa z każdym automatycznym programem. D-Log M zostaw na loty, przy których wiesz, że posiedzisz nad kolorem.

[[cta]]

## Krok 4: Wytnij krążenie, zostaw odsłonięcie

Ujęcia z drona są długie. Start, wznoszenie, szukanie kadru, właściwy przelot, powrót. Z trzyminutowego klipu najlepsze bywa kilka sekund odsłonięcia: moment, w którym otwiera się kanion albo pod dronem pojawia się droga.

Kilka zasad, które działają w filmach z podróży:

- **Jedno ujęcie z drona na miejsce.** Najwyżej dwa. Pierwsze ujęcie z góry zachwyca, czwarte już nudzi.
- **Zostaw 4–8 sekund.** Tyle, żeby poczuć ruch, i nie tyle, żeby film zwolnił.
- **Dronem otwieraj rozdział.** Ujęcie z góry, a po nim nagrania z telefonu z ziemi, to klasyczna budowa filmu z podróży.
- **Tnij w ruchu.** Zaczynaj klip, kiedy dron już leci, a nie kiedy jeszcze się obraca.

Na naszym 10-dniowym wyjeździe do USA nagrania z drona były małą częścią z **1 434 nagrań**, ale to one nadały filmowi rytm: prawie każde nowe miejsce w filmie (ok. 12 minut) zaczyna się z powietrza.

[[foto kanion-z-gory|Wielki Kanion z drona: typowe ujęcie otwierające nowy rozdział wyjazdu]]

## Krok 5: Wrzuć drona na jedną oś czasu z telefonami

Dron to tylko jedna kamera. Reszta historii jest w telefonach: ludzie, jedzenie, samochód, żarty. Najlepsze filmy z podróży mieszają jedno i drugie w kolejności nagrywania.

Dwie rzeczy do sprawdzenia przed montażem:

- **Ten sam zegar.** Dron bierze czas z telefonu, do którego jest podłączony, więc zwykle ma go dobrze. Rozjeżdżają się raczej kamerki sportowe i starsze aparaty. Porównaj jedno ujęcie z każdego urządzenia z telefonem.
- **Ta sama liczba klatek na osi czasu.** Jeśli dron nagrywał 4K w 60 kl./s do zwolnień, ustaw projekt na 25 albo 30 kl./s i pozwól programowi zwolnić ujęcie, zamiast mieszać klatkaże przypadkiem.

## Krok 6: Eksportuj raz, w dobrym formacie

Do filmu rodzinnego oglądanego na telewizorze albo laptopie najbezpieczniejsze jest 1080p lub 4K w H.264: odtworzy się wszędzie. Na YouTube wrzuć najwyższą jakość, jaką masz. Na Reels i Shorts zrób osobną, pionową i krótką wersję. O długości pisaliśmy w tekście [ile powinien trwać film z wakacji](/pl/blog/ile-powinien-trwac-film-z-wakacji/).

## Gdzie tu Montaroo

Montaroo to aplikacja na Windows, która montuje wyjazd za Ciebie, offline. Wskazujesz folder z nagraniami ze wszystkich urządzeń, razem z dronem, a program układa je według czasu nagrania, wybiera najlepsze momenty i składa film z muzyką. Każdy fragment możesz potem zmienić.

Najlepiej działa z nagraniami, które już dobrze wyglądają, więc przy dronie polecamy profil Normal albo wcześniej nałożony LUT. Montaroo jest w darmowej becie na Windows od początku 2027 roku; po becie będzie jednorazowa opłata, bez subskrypcji.

## Najczęstsze pytania

### Dlaczego nagrania z drona DJI są szare?

Najpewniej nagrywasz w D-Log M (albo innym profilu log). To płaski profil, który zachowuje więcej szczegółów do korekcji koloru. Nałóż oficjalny LUT DJI do swojego drona albo nagrywaj w profilu Normal, jeśli nie chcesz korygować koloru.

### Dlaczego filmy z drona nie odtwarzają się na Windows?

Zwykle dlatego, że są w H.265 (HEVC), a w Windows nie ma dekodera HEVC. Zainstaluj HEVC Video Extensions ze sklepu Microsoft Store, użyj odtwarzacza lub programu z własnym dekoderem albo nagrywaj w H.264.

### Skąd wziąć oficjalny LUT DJI?

Ze strony DJI z plikami LUT: dji.com/lut. Wybierz plik do swojego modelu i wczytaj go w programie jako LUT `.cube`.

### D-Log M czy Normal na wakacje?

Jeśli lubisz korekcję koloru i chcesz maksimum szczegółów, D-Log M. Jeśli chcesz ujęć gotowych od razu i pasujących do nagrań z telefonu, Normal. Do większości filmów z wakacji Normal jest szybszy.

### Ile powinno trwać ujęcie z drona w filmie z podróży?

Zwykle 4–8 sekund. Tyle, żeby poczuć ruch, i nie dłużej, żeby film nie zwolnił. Jedno lub dwa ujęcia z góry na miejsce w zupełności wystarczą.
