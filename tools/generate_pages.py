import os
import json

root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities_path = os.path.join(root_dir, 'data', 'weather-cities.json')

regions = [
  { 'name': 'Dolnośląskie', 'slug': 'dolnoslaskie' },
  { 'name': 'Kujawsko-pomorskie', 'slug': 'kujawsko-pomorskie' },
  { 'name': 'Lubelskie', 'slug': 'lubelskie' },
  { 'name': 'Lubuskie', 'slug': 'lubuskie' },
  { 'name': 'Łódzkie', 'slug': 'lodzkie' },
  { 'name': 'Małopolskie', 'slug': 'malopolskie' },
  { 'name': 'Mazowieckie', 'slug': 'mazowieckie' },
  { 'name': 'Opolskie', 'slug': 'opolskie' },
  { 'name': 'Podkarpackie', 'slug': 'podkarpackie' },
  { 'name': 'Podlaskie', 'slug': 'podlaskie' },
  { 'name': 'Pomorskie', 'slug': 'pomorskie' },
  { 'name': 'Śląskie', 'slug': 'slaskie' },
  { 'name': 'Świętokrzyskie', 'slug': 'swietokrzyskie' },
  { 'name': 'Warmińsko-mazurskie', 'slug': 'warminsko-mazurskie' },
  { 'name': 'Wielkopolskie', 'slug': 'wielkopolskie' },
  { 'name': 'Zachodniopomorskie', 'slug': 'zachodniopomorskie' }
]

def escape_html(val):
    return str(val).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;').replace("'", '&#039;')

def validate_city(city):
    return (
        city and
        isinstance(city.get('name'), str) and
        isinstance(city.get('slug'), str) and
        isinstance(city.get('voivodeship'), str) and
        isinstance(city.get('voivodeshipSlug'), str) and
        isinstance(city.get('county'), str) and
        (isinstance(city.get('lat'), (int, float))) and
        (isinstance(city.get('lon'), (int, float)))
    )

def city_count_text(count):
    if count == 1:
        return '1 miasto'
    if count in [2, 3, 4]:
        return f'{count} miasta'
    return f'{count} miast'

def generate_city_page(city):
    name = escape_html(city['name'])
    slug = escape_html(city['slug'])
    voivodeship = escape_html(city['voivodeship'])
    county = escape_html(city['county'])
    lat = f"{city['lat']:.4f}"
    lon = f"{city['lon']:.4f}"
    
    windy_rain = f"https://embed.windy.com/embed2.html?lat={lat}&lon={lon}&detailLat={lat}&detailLon={lon}&width=650&height=450&zoom=9&level=surface&overlay=radar&product=radar&menu=&message=true&marker=true&calendar=now&pressure=&type=map&location=coordinates&detail=&metricWind=km%2Fh&metricTemp=%C2%B0C&radarRange=-1"
    windy_wind = f"https://embed.windy.com/embed2.html?lat={lat}&lon={lon}&detailLat={lat}&detailLon={lon}&width=650&height=450&zoom=9&level=surface&overlay=wind&product=ecmwf&menu=&message=true&marker=true&calendar=now&pressure=&type=map&location=coordinates&detail=&metricWind=km%2Fh&metricTemp=%C2%B0C"
    description = f"Pogoda {city['name']}: prognoza na teraz i kolejne dni, radar opadów, radar burz, mapa wiatru, temperatura i ostrzeżenia pogodowe dla województwa {city['voivodeship']}."

    ld_json = [
        {
          "@context": "https://schema.org",
          "@type": "BreadcrumbList",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "name": "Strona główna",
              "item": "https://meteolive.pl/"
            },
            {
              "@type": "ListItem",
              "position": 2,
              "name": "Pogoda",
              "item": "https://meteolive.pl/pogoda/"
            },
            {
              "@type": "ListItem",
              "position": 3,
              "name": voivodeship,
              "item": f"https://meteolive.pl/pogoda/{escape_html(city['voivodeshipSlug'])}/"
            },
            {
              "@type": "ListItem",
              "position": 4,
              "name": name,
              "item": f"https://meteolive.pl/pogoda/{slug}/"
            }
          ]
        },
        {
          "@context": "https://schema.org",
          "@type": "WebPage",
          "name": f"Pogoda {name}",
          "description": description,
          "url": f"https://meteolive.pl/pogoda/{slug}/",
          "inLanguage": "pl-PL",
          "isPartOf": {
            "@type": "WebSite",
            "name": "MeteoLive",
            "url": "https://meteolive.pl/"
          },
          "about": {
            "@type": "Place",
            "name": name,
            "geo": {
              "@type": "GeoCoordinates",
              "latitude": float(lat),
              "longitude": float(lon)
            },
            "address": {
              "@type": "PostalAddress",
              "addressLocality": name,
              "addressRegion": voivodeship,
              "addressCountry": "PL"
            }
          }
        },
        {
          "@context": "https://schema.org",
          "@type": "FAQPage",
          "mainEntity": [
            {
              "@type": "Question",
              "name": f"Jak sprawdzić aktualny radar opadów dla miasta {name}?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": f"Aktualne opady dla miasta {name} możesz śledzić na osadzonej powyżej interaktywnej mapie radarowej. Pokazuje ona fizyczny opad deszczu, śniegu i gradu w czasie rzeczywistym z częstotliwością aktualizacji co 10-15 minut. Kolory określają natężenie opadów nad powiatem {county}."
              }
            },
            {
              "@type": "Question",
              "name": f"Skąd pochodzą prognozy pogody i dane meteorologiczne dla {name}?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": f"Prognoza pogody dla lokalizacji {name} bazuje na danych meteorologicznych dostarczanych przez norweski instytut MET Norway (modele numeryczne ECMWF i GFS). Dane radarowe i animacje wiatru pochodzą z platformy Windy, natomiast ostrzeżenia pogodowe są zintegrowane bezpośrednio z komunikatami IMGW-PIB."
              }
            },
            {
              "@type": "Question",
              "name": f"Czym jest temperatura odczuwalna i jak jest obliczana w {name}?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": f"Temperatura odczuwalna w ${name} to wskaźnik łączący rzeczywistą temperaturę powietrza z prędkością wiatru oraz wilgotnością. Przy silnym wietrze ciepło jest szybciej odprowadzane z powierzchni skóry, co powoduje, że odczuwamy niższą temperaturę niż wskazuje termometr. Do jej obliczenia stosuje się m.in. wzór na wskaźnik Wind Chill (temperatury odczuwalnej)."
              }
            },
            {
              "@type": "Question",
              "name": f"Gdzie szukać oficjalnych ostrzeżeń pogodowych dla miasta {name}?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": f"Oficjalne i prawnie wiążące ostrzeżenia meteorologiczne oraz hydrologiczne dla miasta {name} (i całego powiatu {county}) wydaje wyłącznie Instytut Meteorologii i Gospodarki Wodnej (IMGW-PIB). Zawsze zalecamy weryfikację alertów na oficjalnych stronach instytutu w przypadku zagrożeń żywiołowych."
              }
            }
          ]
        }
    ]

    return f"""<!doctype html>
<html lang="pl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pogoda {name} — radar, prognoza, wiatr i ostrzeżenia | MeteoLive</title>
  <meta name="description" content="{escape_html(description)}">
  <link rel="canonical" href="https://meteolive.pl/pogoda/{slug}/">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="article">
  <meta property="og:title" content="Pogoda {name} — prognoza i radary | MeteoLive">
  <meta property="og:description" content="{escape_html(description)}">
  <meta property="og:url" content="https://meteolive.pl/pogoda/{slug}/">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="Pogoda {name} — MeteoLive">
  <meta name="twitter:description" content="{escape_html(description)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7645481846348914"
     crossorigin="anonymous"></script>
  <script type="application/ld+json">{json.dumps(ld_json)}</script>
  <script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
</head>
<body>
  <header class="site-header"><div class="container nav"><a class="logo" href="/" aria-label="MeteoLive — strona główna"><span class="logo-mark">☁</span><span>MeteoLive</span></a><nav class="nav-links" aria-label="Główna nawigacja"><a href="/pogoda/">Pogoda</a><a href="/radar-opadow/">Radar opadów</a><a href="/radar-burz/">Radar burz</a><a href="/radar-wiatru/">Radar wiatru</a><a href="/jakosc-powietrza/">Jakość powietrza</a><a href="/dla-rolnikow/">Dla rolników</a><a href="/kalkulatory/">Kalkulatory</a><a href="/atlas-chmur/">Atlas chmur</a><a href="/raporty/">Raporty</a><a href="/slownik/">Słownik</a><a href="/poradniki/">Poradniki</a></nav></div></header>
  <main>
    <section class="hero"><div class="container"><nav class="breadcrumbs" aria-label="Okruszki"><a href="/">Strona główna</a><span>›</span><a href="/pogoda/">Pogoda</a><span>›</span><a href="/pogoda/{escape_html(city['voivodeshipSlug'])}/">{voivodeship}</a><span>›</span><span>{name}</span></nav><span class="eyebrow"><span class="pulse"></span> Pogoda dla miasta</span><h1>Pogoda {name}.</h1><p class="lead">Sprawdź lokalną prognozę pogody dla miasta {name}, radar opadów ustawiony na okolice miasta, radar burz, mapę wiatru, temperaturę oraz oficjalne ostrzeżenia pogodowe. Województwo: {voivodeship}. Powiat: {county}.</p></div></section>

    <section class="ad-slot" aria-label="Miejsce na reklamę">
      <!-- Google AdSense display ad slot can be placed here after approval/configuration in AdSense panel. -->
    </section>

    <section class="section"><div class="container content-card"><h2>Radar opadów {name} — podgląd na żywo</h2><p class="section-intro">Mapa Windy poniżej jest ustawiona na współrzędne miasta {name} ({lat}, {lon}) i przybliżona do okolicy miasta.</p><div class="embed-box"><iframe title="Radar opadów Windy dla {name}" src="{windy_rain}" loading="lazy"></iframe></div><div class="attribution">Mapa: <a href="https://www.windy.com/" rel="nofollow noopener" target="_blank">Windy.com</a>. To podgląd orientacyjny — przy groźnej pogodzie sprawdzaj oficjalne ostrzeżenia IMGW-PIB.</div></div></section>

    <section class="section">
      <div class="container content-card">
        <h2>Kompleksowa analiza meteorologiczna i prognoza dla: {name}</h2>
        <p>Precyzyjne planowanie dnia wymaga dostępu do wiarygodnych wskaźników atmosferycznych. Serwis MeteoLive umożliwia analizę pogody dla miejscowości <strong>{name}</strong> w oparciu o zaawansowane modele matematyczno-fizyczne, takie jak europejski <strong>ECMWF</strong> oraz amerykański <strong>GFS</strong>. Poniżej znajduje się kompendium wiedzy, które pomoże w pełni zinterpretować prezentowane dane radarowe i synoptyczne dla regionu {voivodeship}.</p>
        
        <h3>Jak powstaje lokalna prognoza pogody?</h3>
        <p>Współczesna synoptyka nie opiera się wyłącznie na prostych pomiarach termometrem. Modele numeryczne dzielą atmosferę nad Polską na trójwymiarową siatkę obliczeniową. Dla każdego węzła tej siatki superkomputery rozwiązują układy równań hydrodynamiki i termodynamiki. W rezultacie otrzymujemy prognozy temperatury, ciśnienia, kierunku wiatru i wilgotności. Dla miejscowości <strong>{name}</strong> prezentujemy dane o wysokiej rozdzielczości przestrzennej, co pozwala na dokładne określenie momentu wejścia frontu atmosferycznego.</p>

        <h3>Wskaźniki fizyczne w interpretacji pogody</h3>
        <p>Aby właściwie ocenić warunki panujące na zewnątrz w okolicach powiatu {county}, warto poznać kluczowe parametry meteo:</p>
        <ul>
          <li><strong>Wilgotność względna (Relative Humidity):</strong> Wyrażany w procentach stosunek rzeczywistej ilości pary wodnej w powietrzu do maksymalnej ilości, jaką powietrze może utrzymać w danej temperaturze. Wysoka wilgotność latem wzmaga odczucie upału, a zimą potęguje uczucie chłodu.</li>
          <li><strong>Punkt rosy (Dew Point):</strong> Temperatura, do której musi schłodzić się powietrze, aby zawarta w nim para wodna uległa skropleniu i utworzyła mgłę lub rosę. Im bliżej temperatury powietrza znajduje się punkt rosy, tym wyższe jest prawdopodobieństwo opadów lub gęstej mgły.</li>
          <li><strong>Indeks UV:</strong> Międzynarodowy standard pomiaru intensywności promieniowania ultrafioletowego słońca. Wartości powyżej 5 wymagają stosowania filtrów ochronnych, zwłaszcza w okresie letnim w godzinach południowych.</li>
          <li><strong>Ciśnienie atmosferyczne:</strong> Siła, z jaką słup powietrza naciska na powierzchnię ziemi. Zmiany ciśnienia (zwłaszcza nagłe spadki) są bezpośrednio powiązane z przechodzeniem układów niskiego ciśnienia (niżów) i frontów, co u osób wrażliwych (biometeopatów) wywołuje bóle głowy czy senność.</li>
        </ul>
      </div>
    </section>

    <section class="section section-light">
      <div class="container content-card">
        <h2>Temperatura odczuwalna — Fizyka i Wzór matematyczny</h2>
        <p>Rzeczywista temperatura mierzona w tzw. klatce meteorologicznej na wysokości 2 metrów często różni się od tego, jak reaguje ludzki organizm. Najważniejszym czynnikiem modyfikującym odczuwanie temperatury jest wiatr. Ruch powietrza przyspiesza parowanie wilgoci z powierzchni skóry, co prowadzi do szybszego chłodzenia organizmu.</p>
        <p>W meteorologii do obliczania temperatury odczuwalnej (wskaźnik <em>Wind Chill Index</em>) stosuje się kanadyjsko-amerykański wzór empiryczny, opracowany na podstawie zaawansowanych badań termodynamicznych. Wzór ten ma następującą postać matematyczną:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \[ T_{{WC}} = 13.12 + 0.6215 \cdot T - 11.37 \cdot V^{{0.16}} + 0.3965 \cdot T \cdot V^{{0.16}} \]
        </div>

        <p>Gdzie poszczególne zmienne oznaczają:</p>
        <ul style="list-style-type: none; padding-left: 0;">
          <li><strong>\(T_{{WC}}\)</strong> — obliczona temperatura odczuwalna (Wind Chill) w stopniach Celsjusza (°C)</li>
          <li><strong>\(T\)</strong> — rzeczywista temperatura powietrza zmierzona przez czujniki (°C)</li>
          <li><strong>\(V\)</strong> — prędkość wiatru wyrażona w kilometrach na godzinę (km/h)</li>
        </ul>
        <p>Wzór ten ma zastosowanie, gdy temperatura powietrza spada poniżej 10°C, a wiatr wieje z prędkością większą niż 4.8 km/h. Pozwala on uświadomić sobie, dlaczego podczas mroźnego, ale bezwietrznego dnia w {name} możemy odczuwać mniejsze zimno niż przy temperaturze bliskiej 0°C z towarzyszącym silnym wiatrem halnym lub północno-wschodnim.</p>
      </div>
    </section>

    <section class="section"><div class="container content-card"><h2>{name} — najważniejsze mapy pogodowe</h2><div class="grid"><a class="card" href="/radar-opadow/"><div><div class="icon">🌧</div><h3>Radar opadów</h3><p>Sprawdź większy widok opadów nad Polską i regionem.</p></div><span class="card-link">Otwórz →</span></a><a class="card" href="/radar-burz/"><div><div class="icon">⚡</div><h3>Radar burz</h3><p>Zobacz, czy w pobliżu występują burze i wyładowania.</p></div><span class="card-link">Otwórz →</span></a><a class="card" href="/radar-wiatru/"><div><div class="icon">💨</div><h3>Mapa wiatru</h3><p>Sprawdź kierunek i siłę wiatru w okolicy.</p></div><span class="card-link">Otwórz →</span></a><a class="card" href="/mapa-temperatury/"><div><div class="icon">🌡</div><h3>Temperatura</h3><p>Porównaj temperaturę w regionie i w Polsce.</p></div><span class="card-link">Otwórz →</span></a><a class="card" href="/ostrzezenia-pogodowe/"><div><div class="icon">⚠️</div><h3>Ostrzeżenia</h3><p>Przejdź do linków z oficjalnymi ostrzeżeniami IMGW-PIB.</p></div><span class="card-link">Sprawdź →</span></a><a class="card" href="/pogoda/"><div><div class="icon">🏙</div><h3>Inne miasta</h3><p>Wróć do listy miast i województw w MeteoLive.</p></div><span class="card-link">Zobacz →</span></a></div></div></section>

    <section class="section">
      <div class="container content-card">
        <h2>Zasady bezpieczeństwa pogodowego w miejscowości {name}</h2>
        <p>Ekstremalne zjawiska pogodowe stają się coraz częstsze. Właściwa reakcja na alerty pogodowe może uratować zdrowie i życie. Przedstawiamy zestawienie kluczowych zasad bezpieczeństwa podczas najpopularniejszych zagrożeń:</p>
        
        <div class="table-wrap" style="margin: 1.5rem 0; overflow-x: auto;">
          <table style="width: 100%; border-collapse: collapse; border: 1px solid var(--border); background: var(--bg-soft); border-radius: 12px;">
            <thead>
              <tr style="border-bottom: 2px solid var(--border); text-align: left; background: rgba(255,255,255,0.05);">
                <th style="padding: 12px; border-right: 1px solid var(--border);">Zjawisko</th>
                <th style="padding: 12px; border-right: 1px solid var(--border);">Sygnały ostrzegawcze</th>
                <th style="padding: 12px;">Zalecane postępowanie</th>
              </tr>
            </thead>
            <tbody>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 12px; border-right: 1px solid var(--border);"><strong>Gwałtowana burza</strong></td>
                <td style="padding: 12px; border-right: 1px solid var(--border);">Grzmoty, nagłe porywy wiatru, chmura szelfowa, spadek ciśnienia</td>
                <td style="padding: 12px;">Schroń się w murowanym budynku. Opuść otwarte akweny wodne. Odłącz urządzenia elektryczne od sieci. Jeśli jedziesz samochodem w {name}, zjedź na bezpieczny parking z dala od drzew.</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 12px; border-right: 1px solid var(--border);"><strong>Wichury i huraganowy wiatr</strong></td>
                <td style="padding: 12px; border-right: 1px solid var(--border);">Świst powietrza, kołysanie się gałęzi, alerty RCB o silnym wietrze</td>
                <td style="padding: 12px;">Zabezpiecz okna, usuń wolnostojące przedmioty z balkonu i ogrodu. Unikaj parkowania pojazdów pod drzewami i liniami energetycznymi. Ogranicz wyjścia z domu do minimum.</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 12px; border-right: 1px solid var(--border);"><strong>Ekstremalny upał</strong></td>
                <td style="padding: 12px; border-right: 1px solid var(--border);">Temperatura przekraczająca 30°C w cieniu przez kilka dni</td>
                <td style="padding: 12px;">Pij duże ilości wody (minimum 2.5-3 litry dziennie). Unikaj przebywania na słońcu w godzinach 11:00-15:00. Noś nakrycie głowy i stosuj kremy z filtrem UV. Dbaj o osoby starsze i zwierzęta.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section-light">
      <div class="container content-card">
        <h2>Najczęściej zadawane pytania — FAQ dla {name}</h2>
        <div style="display: flex; flex-direction: column; gap: 1.5rem; margin-top: 1.5rem;">
          <div>
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Jak sprawdzić aktualny radar opadów dla miasta {name}?</h3>
            <p>Aktualne opady dla miasta {name} możesz śledzić na osadzonej powyżej interaktywnej mapie radarowej Windy. Pokazuje ona fizyczny opad deszczu, śniegu i gradu w czasie rzeczywistym z częstotliwością aktualizacji co 10-15 minut. Kolory określają intensywność opadów nad regionem.</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Skąd pochodzą prognozy pogody i dane dla {name}?</h3>
            <p>Prognoza pogody dla lokalizacji {name} bazuje na oficjalnych danych dostarczanych przez norweski instytut MET Norway (modele numeryczne ECMWF i GFS). Dane radarowe i animacje wiatru pochodzą z platformy Windy, natomiast ostrzeżenia meteorologiczne są zintegrowane z komunikatami IMGW-PIB.</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Czym jest temperatura odczuwalna i jak jest obliczana w {name}?</h3>
            <p>Temperatura odczuwalna w {name} to wskaźnik łączący temperaturę powietrza z prędkością wiatru oraz wilgotnością. Przy silnym wietrze ciepło jest szybciej odprowadzane z powierzchni skóry, przez co odczuwamy niższą temperaturę niż wskazuje termometr. Do jej obliczenia stosuje się m.in. wzór na wskaźnik Wind Chill (temperatury odczuwalnej).</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Gdzie szukać oficjalnych ostrzeżeń pogodowych dla miasta {name}?</h3>
            <p>Oficjalne i prawnie wiążące ostrzeżenia meteorologiczne oraz hydrologiczne dla miasta {name} (i całego powiatu {county}) wydaje wyłącznie Instytut Meteorologii i Gospodarki Wodnej (IMGW-PIB). Zawsze zalecamy weryfikację alertów na oficjalnych stronach instytutu w przypadku zagrożeń żywiołowych.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section"><div class="container two-col"><article class="content-card"><h2>Jak sprawdzać pogodę dla miasta {name}?</h2><p>Najpierw zobacz prognozę na górze strony, potem porównaj ją z radarem opadów i mapą wiatru. Przy burzowej pogodzie sprawdź też radar burz oraz oficjalne ostrzeżenia.</p></article><article class="content-card"><h2>Mapa wiatru dla okolicy</h2><div class="embed-box"><iframe title="Mapa wiatru Windy dla {name}" src="{windy_wind}" loading="lazy"></iframe></div></article></div></section>
  </main>
  <footer class="footer">
    <div class="container footer-grid">
      <span>© <span data-year></span> MeteoLive</span>
      <span><a href="/">Strona główna</a> · <a href="/pogoda/">Pogoda</a> · <a href="/najpopularniejsze-miasta-pogoda/">Najpopularniejsze miasta</a> · <a href="/radar-opadow/">Radar opadów</a> · <a href="/radar-burz/">Radar burz</a> · <a href="/radar-wiatru/">Radar wiatru</a> · <a href="/jakosc-powietrza/">Jakość powietrza</a> · <a href="/dla-rolnikow/">Dla rolników</a> · <a href="/dla-kierowcow/">Dla kierowców</a> · <a href="/dla-alergikow/">Dla alergików</a> · <a href="/temperatura-wody/">Temperatura wody</a> · <a href="/astronomia/">Astronomia</a> · <a href="/bezpieczenstwo-kryzysowe/">Bezpieczeństwo</a> · <a href="/atlas-chmur/">Atlas chmur</a> · <a href="/widzet-pogodowy/">Widżet WWW</a> · <a href="/raporty/">Raporty</a> · <a href="/kalkulatory/">Kalkulatory</a> · <a href="/slownik/">Słownik</a> · <a href="/poradniki/">Poradniki</a> · <a href="/skad-bierzemy-dane-pogodowe/">Źródła danych</a> · <a href="/o-nas/">O nas</a> · <a href="/kontakt/">Kontakt</a> · <a href="/polityka-prywatnosci/">Polityka prywatności</a> · <a href="/cookies/">Cookies</a> · <a href="/regulamin/">Regulamin</a></span>
    </div>
  </footer>
  <script src="/script.js?v=city-search-ranking-20260614"></script>
</body>
</html>
"""

def generate_region_page(region, cities):
    region_name_lower = region['name'].lower()
    region_name_clean = escape_html(region['name'])
    city_names = ", ".join([c['name'] for c in cities])
    intro_city_text = city_names if city_names else 'kolejne miasta zostaną dodane w następnych etapach'
    
    cards_html = []
    for city in cities:
        city_name_esc = escape_html(city['name'])
        city_slug_esc = escape_html(city['slug'])
        city_county_esc = escape_html(city['county'])
        cards_html.append(f"""          <a class="card" data-city-card data-city-name="{city_name_esc}" data-city-slug="{city_slug_esc}" href="/pogoda/{city_slug_esc}/"><div><div class="icon">🏙</div><h3>{city_name_esc}</h3><p>Powiat: {city_county_esc}. Prognoza, radary i mapy dla miasta {city_name_esc}.</p></div><span class="card-link">Otwórz prognozę →</span></a>""")
        
    cards = "\n".join(cards_html) if cities else '          <article class="content-card"><h3>Miasta w przygotowaniu</h3><p>To województwo ma już przygotowany adres. Miasta zostaną dodane po uzupełnieniu bazy danych.</p></article>'

    ld_json = [
        {
          "@context": "https://schema.org",
          "@type": "BreadcrumbList",
          "itemListElement": [
            {
              "@type": "ListItem",
              "position": 1,
              "name": "Strona główna",
              "item": "https://meteolive.pl/"
            },
            {
              "@type": "ListItem",
              "position": 2,
              "name": "Pogoda",
              "item": "https://meteolive.pl/pogoda/"
            },
            {
              "@type": "ListItem",
              "position": 3,
              "name": region_name_clean,
              "item": f"https://meteolive.pl/pogoda/{escape_html(region['slug'])}/"
            }
          ]
        },
        {
          "@context": "https://schema.org",
          "@type": "FAQPage",
          "mainEntity": [
            {
              "@type": "Question",
              "name": f"Jakie miasta z województwa {region_name_clean} są dostępne w MeteoLive?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": f"Obecnie w naszej bazie danych dla województwa {region_name_clean} znajduje się {len(cities)} lokalizacji, w tym m.in. {intro_city_text}. Baza jest stale rozbudowywana."
              }
            },
            {
              "@type": "Question",
              "name": f"Jak korzystać z radarów pogodowych dla regionu {region_name_clean}?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": f"Wybierz konkretne miasto z listy powyżej. Na stronie każdego miasta znajdziesz osadzone, dedykowane mapy radarowe Windy pokazujące deszcz, śnieg, wyładowania oraz siłę wiatru przybliżone dokładnie do wybranej lokalizacji."
              }
            },
            {
              "@type": "Question",
              "name": f"Gdzie sprawdzić oficjalne ostrzeżenia IMGW dla województwa {region_name_clean}?",
              "acceptedAnswer": {
                "@type": "Answer",
                "text": f"Wszystkie oficjalne alerty meteorologiczne dla województwa {region_name_clean} publikowane są na stronach Instytutu Meteorologii i Gospodarki Wodnej (IMGW-PIB). Bezpośrednie linki do tych ostrzeżeń znajdziesz na naszej dedykowanej stronie z alertami."
              }
            }
          ]
        }
    ]

    return f"""<!doctype html>
<html lang="pl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pogoda {escape_html(region_name_lower)} — miasta i prognozy | MeteoLive</title>
  <meta name="description" content="Pogoda w województwie {escape_html(region_name_lower)}. Sprawdź dostępne miasta, prognozę MET Norway, radary pogodowe i linki do oficjalnych ostrzeżeń IMGW-PIB.">
  <link rel="canonical" href="https://meteolive.pl/pogoda/{escape_html(region['slug'])}/">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Pogoda {escape_html(region_name_lower)} — miasta | MeteoLive">
  <meta property="og:description" content="Dostępne miasta w województwie {escape_html(region_name_lower)}: {escape_html(intro_city_text)}.">
  <meta property="og:url" content="https://meteolive.pl/pogoda/{escape_html(region['slug'])}/">
  <meta name="twitter:card" content="summary">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7645481846348914"
     crossorigin="anonymous"></script>
  <script type="application/ld+json">{json.dumps(ld_json)}</script>
</head>
<body>
  <header class="site-header"><div class="container nav"><a class="logo" href="/" aria-label="MeteoLive — strona główna"><span class="logo-mark">☁</span><span>MeteoLive</span></a><nav class="nav-links" aria-label="Główna nawigacja"><a href="/pogoda/">Pogoda</a><a href="/radar-opadow/">Radar opadów</a><a href="/radar-burz/">Radar burz</a><a href="/radar-wiatru/">Radar wiatru</a><a href="/jakosc-powietrza/">Jakość powietrza</a><a href="/dla-rolnikow/">Dla rolników</a><a href="/kalkulatory/">Kalkulatory</a><a href="/atlas-chmur/">Atlas chmur</a><a href="/raporty/">Raporty</a><a href="/slownik/">Słownik</a><a href="/poradniki/">Poradniki</a></nav></div></header>

  <main>
    <section class="hero">
      <div class="container">
        <nav class="breadcrumbs" aria-label="Okruszki"><a href="/">Strona główna</a><span>›</span><a href="/pogoda/">Pogoda</a><span>›</span><span>{escape_html(region['name'])}</span></nav>
        <span class="eyebrow"><span class="pulse"></span> Województwo {escape_html(region_name_lower)}</span>
        <h1>Pogoda {escape_html(region_name_lower)}.</h1>
        <p class="lead">Poniżej znajdziesz miasta z województwa {escape_html(region_name_lower)}, które są już dostępne w MeteoLive. Każda strona miasta prowadzi do prognozy MET Norway, radarów pogodowych i linków do oficjalnych ostrzeżeń IMGW-PIB.</p>

        <div class="content-card city-search-box" aria-label="Wyszukiwarka miast">
          <div class="city-search-actions">
            <div>
              <h2>Znajdź miasto</h2>
              <p class="city-search-help">Szukaj po nazwie miasta, województwie albo powiecie. Wyszukiwarka korzysta z pliku data/weather-cities.json.</p>
            </div>
            <button class="btn primary" type="button" data-city-locate-button>Użyj mojej lokalizacji</button>
          </div>
          <div class="city-search-form">
            <input type="search" data-city-search-input placeholder="Wpisz miasto lub województwo..." aria-label="Wpisz nazwę miasta">
            <a class="btn" href="/pogoda/">Wszystkie województwa</a>
          </div>
          <p class="city-search-status" data-city-search-count>Znaleziono {city_count_text(len(cities))}.</p>
          <p class="city-search-status" data-city-location-status></p>
          <div class="city-search-results" data-city-search-results aria-live="polite"></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Miasta w bazie</h2>
        <p class="section-intro">Na razie pokazujemy miasta, które już mają działające strony w MeteoLive. Kolejne miasta z tego województwa będą dodawane z jednej bazy danych.</p>
        <div class="grid">
{cards}
        </div>
      </div>
    </section>

    <section class="section section-light">
      <div class="container content-card">
        <h2>Charakterystyka meteorologiczna regionu: {region_name_clean}</h2>
        <p>Województwo <strong>{region_name_clean}</strong> charakteryzuje się unikalnymi uwarunkowaniami klimatycznymi ze względu na swoje położenie geograficzne. Występują tu specyficzne zjawiska pogodowe determinowane rzeźbą terenu, odległością od zbiorników wodnych lub stopniem zalesienia. Śledzenie prognoz lokalnych dla poszczególnych powiatów ma kluczowe znaczenie zarówno dla rolnictwa, gospodarki komunalnej, jak i turystyki oraz planowania rekreacji.</p>
        
        <h3>Wpływ mas powietrza na warunki regionalne</h3>
        <p>Pogoda w regionie <strong>{region_name_clean}</strong> kształtowana jest przez ścieranie się mas powietrza polarnego morskiego (napływającego znad Oceanu Atlantyckiego) oraz polarnego kontynentalnego (ze wschodu). Zależnie od pory roku prowadzi to do gwałtownych zmian temperatury. Zimą zderzenie tych frontów może powodować intensywne opady śniegu i oblodzenia, natomiast latem stwarza idealne warunki do powstawania burz wielokomórkowych oraz groźnych linii szkwałowych.</p>

        <h3>Rola radarów w prewencji pogodowej</h3>
        <p>Dla mieszkańców województwa {region_name_clean} kluczowe jest nie tylko sprawdzanie temperatury, ale również stały podgląd na żywo radarów opadów. Radary meteorologiczne wysyłają sygnały mikrofalowe, które po odbiciu się od chmur (deszczowych lub burzowych) powracają do detektora. Dzięki temu możemy na mapie w czasie rzeczywistym zobaczyć zbliżający się opad i określić jego typ (deszcz, deszcz ze śniegiem, śnieg, grad) oraz natężenie.</p>
      </div>
    </section>

    <section class="section">
      <div class="container content-card">
        <h2>Procedury postępowania przy alertach pogodowych</h2>
        <p>Województwo {region_name_clean} bywa nawiedzane przez niebezpieczne zjawiska atmosferyczne, dla których IMGW-PIB wydaje ostrzeżenia meteorologiczne. Przedstawiamy zestawienie zalecanych zachowań dla każdego stopnia zagrożenia:</p>
        
        <div class="table-wrap" style="margin: 1.5rem 0; overflow-x: auto;">
          <table style="width: 100%; border-collapse: collapse; border: 1px solid var(--border); background: var(--bg-soft); border-radius: 12px;">
            <thead>
              <tr style="border-bottom: 2px solid var(--border); text-align: left; background: rgba(255,255,255,0.05);">
                <th style="padding: 12px; border-right: 1px solid var(--border);">Stopień alertu</th>
                <th style="padding: 12px; border-right: 1px solid var(--border);">Opis zagrożenia</th>
                <th style="padding: 12px;">Zalecane działania</th>
              </tr>
            </thead>
            <tbody>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 12px; border-right: 1px solid var(--border); color: #ecc94b;"><strong>1. Stopień (Żółty)</strong></td>
                <td style="padding: 12px; border-right: 1px solid var(--border);">Warunki sprzyjające wystąpieniu niebezpiecznych zjawisk, które mogą powodować szkody materialne i zagrożenie życia.</td>
                <td style="padding: 12px;">Śledź komunikaty pogodowe i radary opadów na bieżąco. Zachowaj ostrożność podczas prowadzenia pojazdów i przebywania na otwartej przestrzeni.</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 12px; border-right: 1px solid var(--border); color: #dd6b20;"><strong>2. Stopień (Pomarańczowy)</strong></td>
                <td style="padding: 12px; border-right: 1px solid var(--border);">Duże prawdopodobieństwo wystąpienia groźnych zjawisk powodujących poważne zniszczenia, zakłócenia w komunikacji oraz bezpośrednie niebezpieczeństwo dla zdrowia.</td>
                <td style="padding: 12px;">Zabezpiecz balkony i ogrody. Ogranicz przemieszczanie się. Przygotuj alternatywne źródła oświetlenia (np. latarki) na wypadek przerw w dostawie prądu.</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--border);">
                <td style="padding: 12px; border-right: 1px solid var(--border); color: #e53e3e;"><strong>3. Stopień (Czerwony)</strong></td>
                <td style="padding: 12px; border-right: 1px solid var(--border);">Katastrofalne zjawiska na skalę masową. Zagrożenie życia na bardzo dużym obszarze. Ogromne zniszczenia infrastruktury.</td>
                <td style="padding: 12px;">Bezwzględnie pozostań w bezpiecznym schronieniu. Stosuj się do poleceń służb ratunkowych i obrony cywilnej. Zabezpiecz zapasy wody oraz niezbędnych leków.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section-light">
      <div class="container content-card">
        <h2>FAQ — Najczęściej zadawane pytania regionalne dla {region_name_clean}</h2>
        <div style="display: flex; flex-direction: column; gap: 1.5rem; margin-top: 1.5rem;">
          <div>
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Jakie miasta z województwa {region_name_clean} są dostępne w MeteoLive?</h3>
            <p>Obecnie w naszej bazie danych dla województwa {region_name_clean} znajduje się {len(cities)} lokalizacji. Dla każdego z tych miast wygenerowaliśmy dedykowaną stronę pogodową zawierającą prognozy oraz radar Windy. Lista ta obejmuje główne ośrodki miejskie oraz mniejsze gminy w powiecie.</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Jak korzystać z radarów pogodowych dla regionu {region_name_clean}?</h3>
            <p>Aby sprawdzić chmury opadowe lub burzowe, kliknij wybrane miasto z listy powyżej. Na dedykowanej stronie każdego miasta zintegrowaliśmy interaktywny radar opadów Windy ustawiony dokładnie na współrzędne geograficzne tego miasta. Możesz tam przybliżać i oddalać mapę, aby kontrolować sytuację w sąsiednich gminach.</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Gdzie sprawdzić oficjalne ostrzeżenia IMGW dla województwa {region_name_clean}?</h3>
            <p>Wszystkie oficjalne i wiążące alerty meteorologiczne dla województwa {region_name_clean} wydaje Instytut Meteorologii i Gospodarki Wodnej. Bezpośrednie informacje o alertach i mapy ostrzeżeń dla wszystkich powiatów w regionie znajdziesz na naszej dedykowanej stronie z alertami pogodowymi, która agreguje te źródła.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container two-col">
        <article class="content-card"><h2>Jak korzystać z tej strony?</h2><p>Wybierz miasto z listy albo użyj wyszukiwarki. Strona miasta pokaże prognozę z MET Norway, prognozę godzinową i kilkudniową oraz szybkie linki do map pogodowych.</p></article>
        <article class="content-card"><h2>Ważne przy ostrzeżeniach</h2><p>MeteoLive nie jest oficjalnym serwisem ostrzeżeń. Przy burzach, wichurach, ulewach, upałach i innych groźnych zjawiskach sprawdzaj komunikaty IMGW-PIB.</p></article>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="container footer-grid">
      <span>© <span data-year></span> MeteoLive</span>
      <span><a href="/">Strona główna</a> · <a href="/pogoda/">Pogoda</a> · <a href="/najpopularniejsze-miasta-pogoda/">Najpopularniejsze miasta</a> · <a href="/radar-opadow/">Radar opadów</a> · <a href="/radar-burz/">Radar burz</a> · <a href="/radar-wiatru/">Radar wiatru</a> · <a href="/jakosc-powietrza/">Jakość powietrza</a> · <a href="/dla-rolnikow/">Dla rolników</a> · <a href="/dla-kierowcow/">Dla kierowców</a> · <a href="/dla-alergikow/">Dla alergików</a> · <a href="/temperatura-wody/">Temperatura wody</a> · <a href="/astronomia/">Astronomia</a> · <a href="/bezpieczenstwo-kryzysowe/">Bezpieczeństwo</a> · <a href="/atlas-chmur/">Atlas chmur</a> · <a href="/widzet-pogodowy/">Widżet WWW</a> · <a href="/raporty/">Raporty</a> · <a href="/kalkulatory/">Kalkulatory</a> · <a href="/slownik/">Słownik</a> · <a href="/poradniki/">Poradniki</a> · <a href="/skad-bierzemy-dane-pogodowe/">Źródła danych</a> · <a href="/o-nas/">O nas</a> · <a href="/kontakt/">Kontakt</a> · <a href="/polityka-prywatnosci/">Polityka prywatności</a> · <a href="/cookies/">Cookies</a> · <a href="/regulamin/">Regulamin</a></span>
    </div>
  </footer>
  <script src="/script.js?v=city-search-ranking-20260614"></script>
</body>
</html>
"""

def main():
    with open(cities_path, 'r', encoding='utf-8') as f:
        raw_cities = json.load(f)
        
    valid_cities = [c for c in raw_cities if validate_city(c)]
    valid_cities.sort(key=lambda x: x['slug'])
    
    # 1. Generate City Pages
    for city in valid_cities:
        output_dir = os.path.join(root_dir, 'pogoda', city['slug'])
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, 'index.html')
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(generate_city_page(city))
            
    print(f"Wygenerowano {len(valid_cities)} stron miast w Pythonie!")
    
    # 2. Generate Region Pages
    valid_cities.sort(key=lambda x: x['name']) # sort by name for region lists
    for region in regions:
        region_cities = [c for c in valid_cities if c['voivodeshipSlug'] == region['slug']]
        output_dir = os.path.join(root_dir, 'pogoda', region['slug'])
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, 'index.html')
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(generate_region_page(region, region_cities))
            
        print(f"Wygenerowano region {region['name']} ({len(region_cities)} miast)")

if __name__ == '__main__':
    main()
