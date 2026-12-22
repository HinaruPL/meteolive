import fs from 'node:fs';
import path from 'node:path';

const rootDir = process.cwd();
const citiesPath = path.join(rootDir, 'data', 'weather-cities.json');

const regions = [
  { name: 'Dolnośląskie', slug: 'dolnoslaskie' },
  { name: 'Kujawsko-pomorskie', slug: 'kujawsko-pomorskie' },
  { name: 'Lubelskie', slug: 'lubelskie' },
  { name: 'Lubuskie', slug: 'lubuskie' },
  { name: 'Łódzkie', slug: 'lodzkie' },
  { name: 'Małopolskie', slug: 'malopolskie' },
  { name: 'Mazowieckie', slug: 'mazowieckie' },
  { name: 'Opolskie', slug: 'opolskie' },
  { name: 'Podkarpackie', slug: 'podkarpackie' },
  { name: 'Podlaskie', slug: 'podlaskie' },
  { name: 'Pomorskie', slug: 'pomorskie' },
  { name: 'Śląskie', slug: 'slaskie' },
  { name: 'Świętokrzyskie', slug: 'swietokrzyskie' },
  { name: 'Warmińsko-mazurskie', slug: 'warminsko-mazurskie' },
  { name: 'Wielkopolskie', slug: 'wielkopolskie' },
  { name: 'Zachodniopomorskie', slug: 'zachodniopomorskie' }
];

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

function cityCountText(count) {
  if (count === 1) return '1 miasto';
  if ([2, 3, 4].includes(count)) return `${count} miasta`;
  return `${count} miast`;
}

function generateCityCards(cities) {
  return cities.map((city) => `          <a class="card" data-city-card data-city-name="${escapeHtml(city.name)}" data-city-slug="${escapeHtml(city.slug)}" href="/pogoda/${escapeHtml(city.slug)}/"><div><div class="icon">🏙</div><h3>${escapeHtml(city.name)}</h3><p>Powiat: ${escapeHtml(city.county)}. Prognoza, radary i mapy dla miasta ${escapeHtml(city.name)}.</p></div><span class="card-link">Otwórz prognozę →</span></a>`).join('\n');
}

function generateRegionPage(region, cities) {
  const regionNameLower = region.name.toLowerCase();
  const regionNameClean = escapeHtml(region.name);
  const cityNames = cities.map((city) => city.name).join(', ');
  const introCityText = cityNames || 'kolejne miasta zostaną dodane w następnych etapach';
  const cards = cities.length
    ? generateCityCards(cities)
    : '          <article class="content-card"><h3>Miasta w przygotowaniu</h3><p>To województwo ma już przygotowany adres. Miasta zostaną dodane po uzupełnieniu bazy danych.</p></article>';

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
          "name": regionNameClean,
          "item": `https://meteolive.pl/pogoda/${escapeHtml(region.slug)}/`
        }
      ]
    },
    {
      "@context": "https://schema.org",
      "@type": "FAQPage",
      "mainEntity": [
        {
          "@type": "Question",
          "name": `Jakie miasta z województwa ${regionNameClean} są dostępne w MeteoLive?`,
          "acceptedAnswer": {
            "@type": "Answer",
            "text": `Obecnie w naszej bazie danych dla województwa ${regionNameClean} znajduje się ${cities.length} lokalizacji, w tym m.in. ${introCityText}. Baza jest stale rozbudowywana.`
          }
        },
        {
          "@type": "Question",
          "name": `Jak korzystać z radarów pogodowych dla regionu ${regionNameClean}?`,
          "acceptedAnswer": {
            "@type": "Answer",
            "text": `Wybierz konkretne miasto z listy powyżej. Na stronie każdego miasta znajdziesz osadzone, dedykowane mapy radarowe Windy pokazujące deszcz, śnieg, wyładowania oraz siłę wiatru przybliżone dokładnie do wybranej lokalizacji.`
          }
        },
        {
          "@type": "Question",
          "name": `Gdzie sprawdzić oficjalne ostrzeżenia IMGW dla województwa ${regionNameClean}?`,
          "acceptedAnswer": {
            "@type": "Answer",
            "text": `Wszystkie oficjalne alerty meteorologiczne dla województwa ${regionNameClean} publikowane są na stronach Instytutu Meteorologii i Gospodarki Wodnej (IMGW-PIB). Bezpośrednie linki do tych ostrzeżeń znajdziesz na naszej dedykowanej stronie z alertami.`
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
  <title>Pogoda ${escapeHtml(regionNameLower)} — miasta i prognozy | MeteoLive</title>
  <meta name="description" content="Pogoda w województwie ${escapeHtml(regionNameLower)}. Sprawdź dostępne miasta, prognozę MET Norway, radary pogodowe i linki do oficjalnych ostrzeżeń IMGW-PIB.">
  <link rel="canonical" href="https://meteolive.pl/pogoda/${escapeHtml(region.slug)}/">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Pogoda ${escapeHtml(regionNameLower)} — miasta | MeteoLive">
  <meta property="og:description" content="Dostępne miasta w województwie ${escapeHtml(regionNameLower)}: ${escapeHtml(introCityText)}.">
  <meta property="og:url" content="https://meteolive.pl/pogoda/${escapeHtml(region.slug)}/">
  <meta name="twitter:card" content="summary">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/style.css">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7645481846348914"
     crossorigin="anonymous"></script>
  <script type="application/ld+json">${JSON.stringify(ldJson)}</script>
</head>
<body>
  <header class="site-header"><div class="container nav"><a class="logo" href="/" aria-label="MeteoLive — strona główna"><span class="logo-mark">☁</span><span>MeteoLive</span></a><nav class="nav-links" aria-label="Główna nawigacja"><a href="/pogoda/" aria-current="true">Pogoda</a><a href="/radar-opadow/">Radar opadów</a><a href="/radar-burz/">Burze</a><a href="/radar-wiatru/">Wiatr</a><a href="/ostrzezenia-pogodowe/">Ostrzeżenia</a><a href="/dla-kierowcow/">Dla kierowców</a><a href="/kalkulatory/">Kalkulatory</a><a href="/poradniki/">Poradniki</a></nav></div></header>

  <main>
    <section class="hero">
      <div class="container">
        <nav class="breadcrumbs" aria-label="Okruszki"><a href="/">Strona główna</a><span>›</span><a href="/pogoda/">Pogoda</a><span>›</span><span>${escapeHtml(region.name)}</span></nav>
        <span class="eyebrow"><span class="pulse"></span> Województwo ${escapeHtml(regionNameLower)}</span>
        <h1>Pogoda ${escapeHtml(regionNameLower)}.</h1>
        <p class="lead">Poniżej znajdziesz miasta z województwa ${escapeHtml(regionNameLower)}, które są już dostępne w MeteoLive. Każda strona miasta prowadzi do prognozy MET Norway, radarów pogodowych i linków do oficjalnych ostrzeżeń IMGW-PIB.</p>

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
          <p class="city-search-status" data-city-search-count>Znaleziono ${cityCountText(cities.length)}.</p>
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
${cards}
        </div>
      </div>
    </section>

    <section class="section section-light">
      <div class="container content-card">
        <h2>Charakterystyka meteorologiczna regionu: ${regionNameClean}</h2>
        <p>Województwo <strong>${regionNameClean}</strong> charakteryzuje się unikalnymi uwarunkowaniami klimatycznymi ze względu na swoje położenie geograficzne. Występują tu specyficzne zjawiska pogodowe determinowane rzeźbą terenu, odległością od zbiorników wodnych lub stopniem zalesienia. Śledzenie prognoz lokalnych dla poszczególnych powiatów ma kluczowe znaczenie zarówno dla rolnictwa, gospodarki komunalnej, jak i turystyki oraz planowania rekreacji.</p>
        
        <h3>Wpływ mas powietrza na warunki regionalne</h3>
        <p>Pogoda w regionie <strong>${regionNameClean}</strong> kształtowana jest przez ścieranie się mas powietrza polarnego morskiego (napływającego znad Oceanu Atlantyckiego) oraz polarnego kontynentalnego (ze wschodu). Zależnie od pory roku prowadzi to do gwałtownych zmian temperatury. Zimą zderzenie tych frontów może powodować intensywne opady śniegu i oblodzenia, natomiast latem stwarza idealne warunki do powstawania burz wielokomórkowych oraz groźnych linii szkwałowych.</p>

        <h3>Rola radarów w prewencji pogodowej</h3>
        <p>Dla mieszkańców województwa ${regionNameClean} kluczowe jest nie tylko sprawdzanie temperatury, ale również stały podgląd na żywo radarów opadów. Radary meteorologiczne wysyłają sygnały mikrofalowe, które po odbiciu się od chmur (deszczowych lub burzowych) powracają do detektora. Dzięki temu możemy na mapie w czasie rzeczywistym zobaczyć zbliżający się opad i określić jego typ (deszcz, deszcz ze śniegiem, śnieg, grad) oraz natężenie.</p>
      </div>
    </section>

    <section class="section">
      <div class="container content-card">
        <h2>Procedury postępowania przy alertach pogodowych</h2>
        <p>Województwo ${regionNameClean} bywa nawiedzane przez niebezpieczne zjawiska atmosferyczne, dla których IMGW-PIB wydaje ostrzeżenia meteorologiczne. Przedstawiamy zestawienie zalecanych zachowań dla każdego stopnia zagrożenia:</p>
        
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
        <h2>FAQ — Najczęściej zadawane pytania regionalne dla ${regionNameClean}</h2>
        <div style="display: flex; flex-direction: column; gap: 1.5rem; margin-top: 1.5rem;">
          <div>
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Jakie miasta z województwa ${regionNameClean} są dostępne w MeteoLive?</h3>
            <p>Obecnie w naszej bazie danych dla województwa ${regionNameClean} znajduje się ${cities.length} lokalizacji. Dla każdego z tych miast wygenerowaliśmy dedykowaną stronę pogodową zawierającą prognozy oraz radar Windy. Lista ta obejmuje główne ośrodki miejskie oraz mniejsze gminy w powiecie.</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Jak korzystać z radarów pogodowych dla regionu ${regionNameClean}?</h3>
            <p>Aby sprawdzić chmury opadowe lub burzowe, kliknij wybrane miasto z listy powyżej. Na dedykowanej stronie każdego miasta zintegrowaliśmy interaktywny radar opadów Windy ustawiony dokładnie na współrzędne geograficzne tego miasta. Możesz tam przybliżać i oddalać mapę, aby kontrolować sytuację w sąsiednich gminach.</p>
          </div>
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">Gdzie sprawdzić oficjalne ostrzeżenia IMGW dla województwa ${regionNameClean}?</h3>
            <p>Wszystkie oficjalne i wiążące alerty meteorologiczne dla województwa ${regionNameClean} wydaje Instytut Meteorologii i Gospodarki Wodnej. Bezpośrednie informacje o alertach i mapy ostrzeżeń dla wszystkich powiatów w regionie znajdziesz na naszej dedykowanej stronie z alertami pogodowymi, która agreguje te źródła.</p>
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
  const cities = rawCities.filter(validateCity).sort((a, b) => a.name.localeCompare(b.name, 'pl'));

  if (cities.length !== rawCities.length) {
    console.warn(`Pominięto ${rawCities.length - cities.length} niepełnych rekordów miast.`);
  }

  regions.forEach((region) => {
    const regionCities = cities.filter((city) => city.voivodeshipSlug === region.slug);
    const outputDir = path.join(rootDir, 'pogoda', region.slug);
    const outputPath = path.join(outputDir, 'index.html');
    fs.mkdirSync(outputDir, { recursive: true });
    fs.writeFileSync(outputPath, generateRegionPage(region, regionCities), 'utf8');
    console.log(`Wygenerowano ${path.relative(rootDir, outputPath)} — ${cityCountText(regionCities.length)}`);
  });
}

main();
