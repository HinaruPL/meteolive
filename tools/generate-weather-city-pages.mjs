import fs from 'node:fs';
import path from 'node:path';

const rootDir = process.cwd();
const citiesPath = path.join(rootDir, 'data', 'weather-cities.json');

function escapeHtml(value) {
  return String(value)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
    .replaceAll("'", '&#039;');
}

function validateCity(city) {
  return city &&
    typeof city.name === 'string' &&
    typeof city.slug === 'string' &&
    typeof city.voivodeship === 'string' &&
    typeof city.voivodeshipSlug === 'string' &&
    typeof city.county === 'string' &&
    Number.isFinite(city.lat) &&
    Number.isFinite(city.lon);
}

function cityPage(city) {
  const name = escapeHtml(city.name);
  const slug = escapeHtml(city.slug);
  const voivodeship = escapeHtml(city.voivodeship);
  const county = escapeHtml(city.county);
  const lat = Number(city.lat).toFixed(4);
  const lon = Number(city.lon).toFixed(4);
  const windyRain = `https://embed.windy.com/embed2.html?lat=${lat}&lon=${lon}&detailLat=${lat}&detailLon=${lon}&width=650&height=450&zoom=9&level=surface&overlay=radar&product=radar&menu=&message=true&marker=true&calendar=now&pressure=&type=map&location=coordinates&detail=&metricWind=km%2Fh&metricTemp=%C2%B0C&radarRange=-1`;
  const windyWind = `https://embed.windy.com/embed2.html?lat=${lat}&lon=${lon}&detailLat=${lat}&detailLon=${lon}&width=650&height=450&zoom=9&level=surface&overlay=wind&product=ecmwf&menu=&message=true&marker=true&calendar=now&pressure=&type=map&location=coordinates&detail=&metricWind=km%2Fh&metricTemp=%C2%B0C`;
  const description = `Pogoda ${city.name}: prognoza na teraz i kolejne dni, radar opadów, radar burz, mapa wiatru, temperatura i ostrzeżenia pogodowe dla województwa ${city.voivodeship}.`;

  const ldJson = [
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
          "item": `https://meteolive.pl/pogoda/${escapeHtml(city.voivodeshipSlug)}/`
        },
        {
          "@type": "ListItem",
          "position": 4,
          "name": name,
          "item": `https://meteolive.pl/pogoda/${slug}/`
        }
      ]
    },
    {
      "@context": "https://schema.org",
      "@type": "WebPage",
      "name": `Pogoda ${name}`,
      "description": description,
      "url": `https://meteolive.pl/pogoda/${slug}/`,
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
          "latitude": Number(lat),
          "longitude": Number(lon)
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
          "name": `Jak sprawdzić aktualny radar opadów dla miasta ${name}?`,
          "acceptedAnswer": {
            "@type": "Answer",
            "text": `Aktualne opady dla miasta ${name} możesz śledzić na osadzonej powyżej interaktywnej mapie radarowej. Pokazuje ona fizyczny opad deszczu, śniegu i gradu w czasie rzeczywistym z częstotliwością aktualizacji co 10-15 minut. Kolory określają natężenie opadów nad powiatem ${county}.`
          }
        },
        {
          "@type": "Question",
          "name": `Skąd pochodzą prognozy pogody i dane meteorologiczne dla ${name}?`,
          "acceptedAnswer": {
            "@type": "Answer",
            "text": `Prognoza pogody dla lokalizacji ${name} bazuje na danych meteorologicznych dostarczanych przez norweski instytut MET Norway (modele numeryczne ECMWF i GFS). Dane radarowe i animacje wiatru pochodzą z platformy Windy, natomiast ostrzeżenia pogodowe są zintegrowane bezpośrednio z komunikatami IMGW-PIB.`
          }
        },
        {
          "@type": "Question",
          "name": `Czym jest temperatura odczuwalna i jak jest obliczana w ${name}?`,
          "acceptedAnswer": {
            "@type": "Answer",
            "text": `Temperatura odczuwalna w ${name} to wskaźnik łączący rzeczywistą temperaturę powietrza z prędkością wiatru oraz wilgotnością. Przy silnym wietrze ciepło jest szybciej odprowadzane z powierzchni skóry, co powoduje, że odczuwamy niższą temperaturę niż wskazuje termometr. Do jej obliczenia stosuje się m.in. wzór na wskaźnik Wind Chill (temperatury odczuwalnej).`
          }
        },
        {
          "@type": "Question",
          "name": `Gdzie szukać oficjalnych ostrzeżeń pogodowych dla miasta ${name}?`,
          "acceptedAnswer": {
            "@type": "Answer",
            "text": `Oficjalne i prawnie wiążące ostrzeżenia meteorologiczne oraz hydrologiczne dla miasta ${name} (i całego powiatu ${county}) wydaje wyłącznie Instytut Meteorologii i Gospodarki Wodnej (IMGW-PIB). Zawsze zalecamy weryfikację alertów na oficjalnych stronach instytutu w przypadku zagrożeń żywiołowych.`
          }
        }
      ]
    }
  ];

  return `<!doctype html>
<html lang="pl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Pogoda ${name} — radar, prognoza, wiatr i ostrzeżenia | MeteoLive</title>
  <meta name="description" content="${escapeHtml(description)}">
  <link rel="canonical" href="https://meteolive.pl/pogoda/${slug}/">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="article">
  <meta property="og:title" content="Pogoda ${name} — prognoza i radary | MeteoLive">
  <meta property="og:description" content="${escapeHtml(description)}">
  <meta property="og:url" content="https://meteolive.pl/pogoda/${slug}/">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:title" content="Pogoda ${name} — MeteoLive">
  <meta name="twitter:description" content="${escapeHtml(description)}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7645481846348914"
     crossorigin="anonymous"></script>
  <script type="application/ld+json">${JSON.stringify(ldJson)}</script>
  <script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
</head>
<body>
  <header class="site-header"><div class="container nav"><a class="logo" href="/" aria-label="MeteoLive — strona główna"><span class="logo-mark">☁</span><span>MeteoLive</span></a><nav class="nav-links" aria-label="Główna nawigacja"><a href="/pogoda/">Pogoda</a><a href="/radar-opadow/">Radar opadów</a><a href="/radar-burz/">Radar burz</a><a href="/radar-wiatru/">Radar wiatru</a><a href="/ostrzezenia-pogodowe/">Ostrzeżenia</a><a href="/kalkulatory/">Kalkulatory</a><a href="/slownik/">Słownik</a><a href="/poradniki/">Poradniki</a></nav></div></header>
  <main>
    <section class="hero"><div class="container"><nav class="breadcrumbs" aria-label="Okruszki"><a href="/">Strona główna</a><span>›</span><a href="/pogoda/">Pogoda</a><span>›</span><a href="/pogoda/${escapeHtml(city.voivodeshipSlug)}/">${voivodeship}</a><span>›</span><span>${name}</span></nav><span class="eyebrow"><span class="pulse"></span> Pogoda dla miasta</span><h1>Pogoda ${name}.</h1><p class="lead">Sprawdź lokalną prognozę pogody dla miasta ${name}, radar opadów ustawiony na okolice miasta, radar burz, mapę wiatru, temperaturę oraz oficjalne ostrzeżenia pogodowe. Województwo: ${voivodeship}. Powiat: ${county}.</p></div></section>

    <section class="ad-slot" aria-label="Miejsce na reklamę">
      <!-- Google AdSense display ad slot can be placed here after approval/configuration in AdSense panel. -->
    </section>

    <section class="section"><div class="container content-card"><h2>Radar opadów ${name} — podgląd na żywo</h2><p class="section-intro">Mapa Windy poniżej jest ustawiona na współrzędne miasta ${name} (${lat}, ${lon}) i przybliżona do okolicy miasta.</p><div class="embed-box"><iframe title="Radar opadów Windy dla ${name}" src="${windyRain}" loading="lazy"></iframe></div><div class="attribution">Mapa: <a href="https://www.windy.com/" rel="nofollow noopener" target="_blank">Windy.com</a>. To podgląd orientacyjny — przy groźnej pogodzie sprawdzaj oficjalne ostrzeżenia IMGW-PIB.</div></div></section>

    <section class="section">
      <div class="container content-card">
        <h2>Kompleksowa analiza meteorologiczna i prognoza dla: ${name}</h2>
        <p>Precyzyjne planowanie dnia wymaga dostępu do wiarygodnych wskaźników atmosferycznych. Serwis MeteoLive umożliwia analizę pogody dla miejscowości <strong>${name}</strong> w oparciu o zaawansowane modele matematyczno-fizyczne, takie jak europejski <strong>ECMWF</strong> oraz amerykański <strong>GFS</strong>. Poniżej znajduje się kompendium wiedzy, które pomoże w pełni zinterpretować prezentowane dane radarowe i synoptyczne dla regionu ${voivodeship}.</p>
        
        <h3>Jak powstaje lokalna prognoza pogody?</h3>
        <p>Współczesna synoptyka nie opiera się wyłącznie na prostych pomiarach termometrem. Modele numeryczne dzielą atmosferę nad Polską na trójwymiarową siatkę obliczeniową. Dla każdego węzła tej siatki superkomputery rozwiązują układy równań hydrodynamiki i termodynamiki. W rezultacie otrzymujemy prognozy temperatury, ciśnienia, kierunku wiatru i wilgotności. Dla miejscowości <strong>${name}</strong> prezentujemy dane o wysokiej rozdzielczości przestrzennej, co pozwala na dokładne określenie momentu wejścia frontu atmosferycznego.</p>

        <h3>Wskaźniki fizyczne w interpretacji pogody</h3>
        <p>Aby właściwie ocenić warunki panujące na zewnątrz w okolicach powiatu ${county}, warto poznać kluczowe parametry meteo:</p>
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
          \[ T_{WC} = 13.12 + 0.6215 \cdot T - 11.37 \cdot V^{0.16} + 0.3965 \cdot T \cdot V^{0.16} \]
        </div>

        <p>Gdzie poszczególne zmienne oznaczają:</p>
        <ul style="list-style-type: none; padding-left: 0;">
          <li><strong>\(T_{WC}\)</strong> — obliczona temperatura odczuwalna (Wind Chill) w stopniach Celsjusza (°C)</li>
          <li><strong>\(T\)</strong> — rzeczywista temperatura powietrza zmierzona przez czujniki (°C)</li>
          <li><strong>\(V\)</strong> — prędkość wiatru wyrażona w kilometrach na godzinę (km/h)</li>
        </ul>
        <p>Wzór ten ma zastosowanie, gdy temperatura powietrza spada poniżej 10°C, a wiatr wieje z prędkością większą niż 4.8 km/h. Pozwala on uświadomić sobie, dlaczego podczas mroźnego, ale bezwietrznego dnia w ${name} możemy odczuwać mniejsze zimno niż przy temperaturze bliskiej 0°C z towarzyszącym silnym wiatrem halnym lub północno-wschodnim.</p>
      </div>
    </section>

    <section class="section"><div class="container content-card"><h2>${name} — najważniejsze mapy pogodowe</h2><div class="grid"><a class="card" href="/radar-opadow/"><div><div class="icon">🌧</div><h3>Radar opadów</h3><p>Sprawdź większy widok opadów nad Polską i regionem.</p></div><span class="card-link">Otwórz →</span></a><a class="card" href="/radar-burz/"><div><div class="icon">⚡</div><h3>Radar burz</h3><p>Zobacz, czy w pobliżu występują burze i wyładowania.</p></div><span class="card-link">Otwórz →</span></a><a class="card" href="/radar-wiatru/"><div><div class="icon">💨</div><h3>Mapa wiatru</h3><p>Sprawdź kierunek i siłę wiatru w okolicy.</p></div><span class="card-link">Otwórz →</span></a><a class="card" href="/mapa-temperatury/"><div><div class="icon">🌡</div><h3>Temperatura</h3><p>Porównaj temperaturę w regionie i w Polsce.</p></div><span class="card-link">Otwórz →</span></a><a class="card" href="/ostrzezenia-pogodowe/"><div><div class="icon">⚠️</div><h3>Ostrzeżenia</h3><p>Przejdź do linków z oficjalnymi ostrzeżeniami IMGW-PIB.</p></div><span class="card-link">Sprawdź →</span></a><a class="card" href="/pogoda/"><div><div class="icon">🏙</div><h3>Inne miasta</h3><p>Wróć do listy miast i województw w MeteoLive.</p></div><span class="card-link">Zobacz →</span></a></div></div></section>

    <section class="section">
      <div class="container content-card">
        <h2>Zasady bezpieczeństwa pogodowego w miejscowości ${name}</h2>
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
                <td style="padding: 12px; border-right: 1px solid var(--border);"><strong>Gwałtowna burza</strong></td>
                <td style="padding: 12px; border-right: 1px solid var(--border);">Grzmoty, nagłe porywy wiatru, chmura szelfowa, spadek ciśnienia</td>
                <td style="padding: 12px;">Schroń się w murowanym budynku. Opuść otwarte akweny wodne. Odłącz urządzenia elektryczne od sieci. Jeśli jedziesz samochodem w ${name}, zjedź na bezpieczny parking z dala od drzew.</td>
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
        <h2>Najczęściej zadawane pytania — FAQ dla ${name}</h2>
        <div style="display: flex; flex-direction: column; gap: 1.5rem; margin-top: 1.5rem;">
          <div>
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Jak sprawdzić aktualny radar opadów dla miasta ${name}?</h3>
            <p>Aktualne opady dla miasta ${name} możesz śledzić na osadzonej powyżej interaktywnej mapie radarowej Windy. Pokazuje ona fizyczny opad deszczu, śniegu i gradu w czasie rzeczywistym z częstotliwością aktualizacji co 10-15 minut. Kolory określają intensywność opadów nad regionem.</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Skąd pochodzą prognozy pogody i dane dla ${name}?</h3>
            <p>Prognoza pogody dla lokalizacji ${name} bazuje na oficjalnych danych dostarczanych przez norweski instytut MET Norway (modele numeryczne ECMWF i GFS). Dane radarowe i animacje wiatru pochodzą z platformy Windy, natomiast ostrzeżenia meteorologiczne są zintegrowane z komunikatami IMGW-PIB.</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Czym jest temperatura odczuwalna i jak jest obliczana w ${name}?</h3>
            <p>Temperatura odczuwalna w ${name} to wskaźnik łączący temperaturę powietrza z prędkością wiatru oraz wilgotnością. Przy silnym wietrze ciepło jest szybciej odprowadzane z powierzchni skóry, przez co odczuwamy niższą temperaturę niż wskazuje termometr. Do jej obliczenia stosuje się m.in. wzór na wskaźnik Wind Chill (temperatury odczuwalnej).</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Gdzie szukać oficjalnych ostrzeżeń pogodowych dla miasta ${name}?</h3>
            <p>Oficjalne i prawnie wiążące ostrzeżenia meteorologiczne oraz hydrologiczne dla miasta ${name} (i całego powiatu ${county}) wydaje wyłącznie Instytut Meteorologii i Gospodarki Wodnej (IMGW-PIB). Zawsze zalecamy weryfikację alertów na oficjalnych stronach instytutu w przypadku zagrożeń żywiołowych.</p>
          </div>
        </div>
      </div>
    </section>

    <section class="section"><div class="container two-col"><article class="content-card"><h2>Jak sprawdzać pogodę dla miasta ${name}?</h2><p>Najpierw zobacz prognozę na górze strony, potem porównaj ją z radarem opadów i mapą wiatru. Przy burzowej pogodzie sprawdź też radar burz oraz oficjalne ostrzeżenia.</p></article><article class="content-card"><h2>Mapa wiatru dla okolicy</h2><div class="embed-box"><iframe title="Mapa wiatru Windy dla ${name}" src="${windyWind}" loading="lazy"></iframe></div></article></div></section>
  </main>
  <footer class="footer">
    <div class="container footer-grid">
      <span>© <span data-year></span> MeteoLive</span>
      <span><a href="/">Strona główna</a> · <a href="/pogoda/">Pogoda</a> · <a href="/radar-opadow/">Radar opadów</a> · <a href="/radar-burz/">Radar burz</a> · <a href="/kalkulatory/">Kalkulatory</a> · <a href="/slownik/">Słownik</a> · <a href="/poradniki/">Poradniki</a> · <a href="/skad-bierzemy-dane-pogodowe/">Źródła danych</a> · <a href="/o-nas/">O nas</a> · <a href="/kontakt/">Kontakt</a> · <a href="/polityka-prywatnosci/">Polityka prywatności</a> · <a href="/cookies/">Cookies</a> · <a href="/regulamin/">Regulamin</a></span>
    </div>
  </footer>
  <script src="/script.js?v=city-search-ranking-20260614"></script>
</body>
</html>
`;
}

function main() {
  const rawCities = JSON.parse(fs.readFileSync(citiesPath, 'utf8'));
  const cities = rawCities.filter(validateCity).sort((a, b) => a.slug.localeCompare(b.slug));
  const slugs = new Set();
  cities.forEach((city) => {
    if (slugs.has(city.slug)) throw new Error(`Duplikat sluga miasta: ${city.slug}`);
    slugs.add(city.slug);
    const outputDir = path.join(rootDir, 'pogoda', city.slug);
    const outputPath = path.join(outputDir, 'index.html');
    fs.mkdirSync(outputDir, { recursive: true });
    fs.writeFileSync(outputPath, cityPage(city), 'utf8');
    console.log(`Wygenerowano ${path.relative(rootDir, outputPath)} — ${city.name}`);
  });
}

main();
