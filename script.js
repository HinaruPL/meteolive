// MeteoLive.pl — Main JavaScript Controller
// Formatted and extended with UV Index estimation and Biometeo algorithms

const yearEl = document.querySelector('[data-year]');
if (yearEl) yearEl.textContent = new Date().getFullYear();

// Na telefonie menu przewija się w poziomie: pokaż bieżącą pozycję.
const navEl = document.querySelector('.nav-links');
const navCurrent = navEl?.querySelector('[aria-current]');
if (navCurrent) navEl.scrollLeft = navCurrent.offsetLeft - navEl.offsetLeft - 60;

const statusEl = document.querySelector('[data-live-status]');
if (statusEl) {
  const now = new Date();
  const formatter = new Intl.DateTimeFormat('pl-PL', { hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit', year: 'numeric' });
  statusEl.textContent = `Ostatnie odświeżenie widoku: ${formatter.format(now)}`;
}

const siteBaseUrl = 'https://meteolive.pl';
const currentPath = window.location.pathname;
const weatherCitiesDataUrl = '/data/weather-cities.json?v=20260613-structured-data';
const citySearchResultLimit = 16;
const imgwWarningsApiUrl = '/api/imgw-warnings';
const imgwWarningsDirectApiUrl = 'https://danepubliczne.imgw.pl/api/data/warningsmeteo';

let weatherCities = [];
let weatherCitiesBySlug = {};
let weatherCitiesLoadPromise = null;

const weatherRegions = [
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

function validateCityRecord(city) {
  return Boolean(
    city &&
    typeof city.name === 'string' &&
    typeof city.slug === 'string' &&
    typeof city.voivodeship === 'string' &&
    typeof city.voivodeshipSlug === 'string' &&
    typeof city.county === 'string' &&
    Number.isFinite(city.lat) &&
    Number.isFinite(city.lon)
  );
}

async function loadWeatherCities() {
  if (weatherCitiesLoadPromise) return weatherCitiesLoadPromise;

  weatherCitiesLoadPromise = fetch(weatherCitiesDataUrl, { headers: { 'Accept': 'application/json' } })
    .then((response) => {
      if (!response.ok) throw new Error(`Nie udało się pobrać bazy miast: ${response.status}`);
      return response.json();
    })
    .then((cities) => {
      if (!Array.isArray(cities)) throw new Error('Baza miast ma nieprawidłowy format.');
      const validCities = cities.filter(validateCityRecord);
      weatherCities = validCities;
      weatherCitiesBySlug = Object.fromEntries(validCities.map((city) => [city.slug, city]));
      return validCities;
    })
    .catch((error) => {
      console.error(error);
      weatherCities = [];
      weatherCitiesBySlug = {};
      return [];
    });

  return weatherCitiesLoadPromise;
}

function getCityInfo(slug) {
  return weatherCitiesBySlug[slug] || null;
}

function getRegionCityCount(regionSlug) {
  return weatherCities.filter((city) => city.voivodeshipSlug === regionSlug).length;
}

const guideSchemas = {
  '/poradniki/jak-czytac-radar-opadow/': 'Jak czytać radar opadów?',
  '/poradniki/jak-sprawdzic-czy-bedzie-padac/': 'Jak sprawdzić, czy będzie padać?',
  '/poradniki/jak-sprawdzic-pogode-przed-podroza/': 'Jak sprawdzić pogodę przed podróżą?',
  '/poradniki/jak-sprawdzic-pogode-na-weekend/': 'Jak sprawdzić pogodę na weekend?',
  '/poradniki/kiedy-burza-jest-blisko/': 'Kiedy burza jest blisko?',
  '/poradniki/jak-zabezpieczyc-balkon-przed-wichura/': 'Jak zabezpieczyć balkon przed wichurą?',
  '/poradniki/co-oznaczaja-kolory-na-radarze-pogodowym/': 'Co oznaczają kolory na radarze pogodowym?',
  '/poradniki/jak-sprawdzic-czy-bedzie-burza/': 'Jak sprawdzić, czy będzie burza?',
  '/poradniki/jak-przygotowac-sie-na-burze/': 'Jak przygotować się na burzę?',
  '/poradniki/jak-sprawdzic-kierunek-wiatru/': 'Jak sprawdzić kierunek wiatru?',
  '/poradniki/jak-sprawdzic-silny-wiatr/': 'Jak sprawdzić silny wiatr?',
  '/poradniki/jak-przetrwac-upal/': 'Jak przetrwać upał?',
  '/poradniki/czym-rozni-sie-prognoza-od-radaru/': 'Czym różni się prognoza od radaru?',
  '/poradniki/co-oznaczaja-ostrzezenia-imgw/': 'Co oznaczają ostrzeżenia IMGW?'
};

function addJsonLd(schema) {
  const script = document.createElement('script');
  script.type = 'application/ld+json';
  script.textContent = JSON.stringify(schema);
  document.head.appendChild(script);
}

function buildSitePublisher() {
  return { '@type': 'Organization', name: 'MeteoLive', url: siteBaseUrl, logo: `${siteBaseUrl}/assets/favicon.svg` };
}

function injectImgwWarningsStyles() {
  if (document.getElementById('meteolive-imgw-warnings-styles')) return;
  const style = document.createElement('style');
  style.id = 'meteolive-imgw-warnings-styles';
  style.textContent = `
    .imgw-warnings-shell { display: grid; gap: 1rem; }
    .imgw-warnings-grid { display: grid; gap: 1rem; margin-top: 1rem; }
    .imgw-warning-card { border: 1px solid rgba(148, 163, 184, .18); border-radius: 18px; padding: 1rem; background: rgba(15, 23, 42, .42); }
    .imgw-warning-card h3 { margin: 0 0 .35rem; font-size: 1.1rem; }
    .imgw-warning-meta { display: flex; flex-wrap: wrap; gap: .5rem .75rem; align-items: center; color: #cbd5e1; font-size: .92rem; }
    .imgw-warning-badge { display: inline-flex; align-items: center; border-radius: 999px; background: rgba(14, 165, 233, .18); color: #e0f2fe; padding: .2rem .65rem; font-size: .78rem; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; }
    .imgw-warning-card p { margin: .75rem 0 0; color: #e2e8f0; }
    .imgw-warning-details { margin-top: .85rem; display: grid; gap: .5rem; color: #cbd5e1; }
    .imgw-warning-details strong { color: #f8fafc; }
    .imgw-warning-list { margin: .65rem 0 0; padding-left: 1.1rem; color: #cbd5e1; }
    .imgw-warning-empty, .imgw-warning-error { border: 1px solid rgba(148, 163, 184, .18); border-radius: 18px; padding: 1rem; background: rgba(15, 23, 42, .36); color: #e2e8f0; }
    .imgw-warning-note { margin-top: 1rem; color: #cbd5e1; }
    .imgw-warning-source { margin-top: 1rem; color: #94a3b8; font-size: .95rem; }
    .imgw-warning-source a { color: #e2e8f0; }
    .imgw-warning-error { border-color: rgba(248, 113, 113, .35); background: rgba(127, 29, 29, .22); }
    .imgw-warning-footer { margin-top: 1rem; display: grid; gap: .35rem; color: #94a3b8; font-size: .9rem; }
    .imgw-warning-footer a { color: #e2e8f0; }
  `;
  document.head.appendChild(style);
}

function parseImgwDate(value) {
  if (!value) return null;
  const parsed = new Date(String(value).replace(' ', 'T'));
  return Number.isNaN(parsed.getTime()) ? null : parsed;
}

function formatImgwDateTime(value) {
  const parsed = parseImgwDate(value);
  if (!parsed) return 'brak danych';
  return new Intl.DateTimeFormat('pl-PL', { dateStyle: 'medium', timeStyle: 'short' }).format(parsed);
}

function collectImgwAreaNames(item) {
  const names = [];
  const add = (value) => {
    if (typeof value === 'string') {
      const trimmed = value.trim();
      if (trimmed && !names.includes(trimmed)) names.push(trimmed);
    }
  };

  add(item.wojewodztwo);
  add(item.powiat);
  add(item.gmina);
  add(item.obszar);

  if (Array.isArray(item.obszary)) {
    item.obszary.forEach((entry) => {
      add(entry?.wojewodztwo);
      add(entry?.powiat);
      add(entry?.gmina);
      add(entry?.nazwa);
      add(entry?.opis);
    });
  }

  if (Array.isArray(item.teryt) && item.teryt.length) {
    add(`wybrane lokalizacje objęte ostrzeżeniem (${item.teryt.length})`);
  }

  return names;
}

function buildImgwAreaSummary(item) {
  const names = collectImgwAreaNames(item);
  if (names.length) {
    if (names.length === 1) return `Obszar: ${names[0]}`;
    if (names.length === 2) return `Obszar: ${names[0]}, ${names[1]}`;
    return `Obszar: ${names.slice(0, 3).join(', ')}${names.length > 3 ? ' i kolejne lokalizacje' : ''}`;
  }

  const count = Number(item.liczba_lokalizacji || item.liczba_powiatow || item.liczba_gmin || item.teryt?.length);
  if (Number.isFinite(count) && count > 0) {
    return `Obszar: ${count} lokalizacji objętych ostrzeżeniem`;
  }

  return 'Obszar: wybrane powiaty lub gminy — szczegóły sprawdź w IMGW-PIB';
}

function transformImgwWarningRecord(item) {
  return {
    id: item.id || null,
    eventName: item.nazwa_zdarzenia || 'Ostrzeżenie meteorologiczne',
    degree: Number.isFinite(Number(item.stopien)) ? Number(item.stopien) : null,
    probability: Number.isFinite(Number(item.prawdopodobienstwo)) ? Number(item.prawdopodobienstwo) : null,
    validFrom: item.obowiazuje_od || null,
    validTo: item.obowiazuje_do || null,
    publishedAt: item.opublikowano || null,
    bureau: item.biuro || null,
    areaSummary: buildImgwAreaSummary(item),
    areaDetails: collectImgwAreaNames(item),
    description: item.tresc || '',
    note: item.komentarz && item.komentarz !== 'Brak.' ? item.komentarz : ''
  };
}

function normalizeImgwWarningsPayload(data) {
  if (Array.isArray(data)) {
    return {
      fetchedAt: new Date().toISOString(),
      sourceName: 'Instytut Meteorologii i Gospodarki Wodnej – Państwowy Instytut Badawczy',
      sourceUrl: 'https://meteo.imgw.pl/dyn/',
      processedBy: 'MeteoLive',
      counts: { meteorological: data.length },
      meteorological: data.map(transformImgwWarningRecord)
    };
  }

  if (Array.isArray(data?.meteorological)) {
    return data;
  }

  return null;
}

async function fetchImgwWarningsPayload() {
  const tryFetch = async (url) => {
    const response = await fetch(url, { headers: { Accept: 'application/json' }, cache: 'no-store' });
    const data = await response.json().catch(() => null);
    return response.ok ? normalizeImgwWarningsPayload(data) : null;
  };

  const proxied = await tryFetch(imgwWarningsApiUrl);
  if (proxied) return proxied;

  const direct = await tryFetch(imgwWarningsDirectApiUrl);
  if (direct) return direct;

  throw new Error('IMGW warnings fetch failed');
}

function getWarningDegreeLabel(warning) {
  if (warning.degree === null || warning.degree === undefined) return 'Brak stopnia';
  return `Stopień ${warning.degree}`;
}

function renderImgwWarningCard(warning) {
  const details = Array.isArray(warning.areaDetails) ? warning.areaDetails : [];
  const detailsMarkup = details.length ? `<ul class="imgw-warning-list">${details.map((area) => `<li>${area}</li>`).join('')}</ul>` : '';

  return `<article class="imgw-warning-card"><div class="imgw-warning-meta"><span class="imgw-warning-badge">Meteorologiczne</span><strong>${warning.eventName}</strong><span>${getWarningDegreeLabel(warning)}</span><span>Prawdopodobieństwo: ${warning.probability ?? 'brak danych'}%</span></div><p>${warning.description || 'Brak opisu dla tego ostrzeżenia.'}</p><div class="imgw-warning-details"><div><strong>${warning.areaSummary || 'Obszar: brak danych'}</strong></div><div><strong>Obowiązuje od:</strong> ${formatImgwDateTime(warning.validFrom)}</div><div><strong>Obowiązuje do:</strong> ${formatImgwDateTime(warning.validTo)}</div>${warning.bureau ? `<div><strong>Biuro:</strong> ${warning.bureau}</div>` : ''}${warning.note ? `<div><strong>Uwagi:</strong> ${warning.note}</div>` : ''}${detailsMarkup}</div><div class="imgw-warning-source"><a class="card-link" href="https://meteo.imgw.pl/dyn/" rel="nofollow noopener" target="_blank">Sprawdź szczegóły w IMGW-PIB →</a></div></article>`;
}

function renderImgwWarnings(container, data) {
  const meteorological = Array.isArray(data?.meteorological) ? data.meteorological : [];
  const fetchedAt = data?.fetchedAt ? new Intl.DateTimeFormat('pl-PL', { dateStyle: 'medium', timeStyle: 'short' }).format(new Date(data.fetchedAt)) : null;
  const officialMapUrl = data?.sourceUrl || 'https://meteo.imgw.pl/dyn/';
  const sourceName = data?.sourceName || 'Instytut Meteorologii i Gospodarki Wodnej – Państwowy Instytut Badawczy';

  if (!meteorological.length) {
    container.innerHTML = `<div class="imgw-warning-empty"><h3>Brak aktywnych ostrzeżeń</h3><p>Nie ma teraz aktywnych ostrzeżeń IMGW-PIB albo dane nie zawierają jeszcze nowych komunikatów.</p></div><div class="imgw-warning-footer"><div>Źródło danych: ${sourceName}.</div><div>Dane IMGW-PIB zostały przetworzone przez MeteoLive w celu czytelnej prezentacji.</div><div>MeteoLive nie jest oficjalnym serwisem ostrzegawczym. W sytuacjach zagrożenia zawsze sprawdzaj oficjalne komunikaty IMGW-PIB oraz lokalnych służb.</div><div><a href="${officialMapUrl}" rel="nofollow noopener" target="_blank">Sprawdź oficjalną mapę IMGW-PIB</a></div>${fetchedAt ? `<div>Ostatnie pobranie: ${fetchedAt}</div>` : ''}</div>`;
    return;
  }

  container.innerHTML = `<div class="imgw-warnings-shell"><div class="imgw-warning-footer"><div>Źródło danych: ${sourceName}.</div><div>Dane IMGW-PIB zostały przetworzone przez MeteoLive w celu czytelnej prezentacji.</div><div>MeteoLive nie jest oficjalnym serwisem ostrzegawczym. W sytuacjach zagrożenia zawsze sprawdzaj oficjalne komunikaty IMGW-PIB oraz lokalnych służb.</div><div><a href="${officialMapUrl}" rel="nofollow noopener" target="_blank">Sprawdź oficjalną mapę IMGW-PIB</a></div>${fetchedAt ? `<div>Ostatnie pobranie: ${fetchedAt}</div>` : ''}</div><div class="imgw-warnings-grid"><section class="imgw-warning-group"><h3>Ostrzeżenia meteorologiczne</h3>${meteorological.map(renderImgwWarningCard).join('')}</section></div></div>`;
}

async function loadImgwWarnings() {
  const container = document.querySelector('[data-imgw-warnings]');
  if (!container) return;
  injectImgwWarningsStyles();
  container.innerHTML = '<div class="imgw-warning-empty">Ładuję aktualne ostrzeżenia IMGW-PIB...</div>';

  try {
    const data = await fetchImgwWarningsPayload();
    renderImgwWarnings(container, data);
  } catch (error) {
    container.innerHTML = `<div class="imgw-warning-error"><h3>Nie udało się chwilowo pobrać danych ostrzeżeń.</h3><p>Sprawdź oficjalną mapę IMGW-PIB.</p></div><div class="imgw-warning-footer"><div>Źródło danych: Instytut Meteorologii i Gospodarki Wodnej – Państwowy Instytut Badawczy.</div><div><a href="https://meteo.imgw.pl/dyn/" rel="nofollow noopener" target="_blank">Sprawdź oficjalną mapę IMGW-PIB</a></div></div>`;
  }
}

if (currentPath === '/poradniki/') {
  addJsonLd({
    '@context': 'https://schema.org',
    '@type': 'CollectionPage',
    name: 'Poradniki pogodowe',
    description: 'Proste poradniki pogodowe MeteoLive o radarach, opadach, burzach, wietrze, upale, podróży i ostrzeżeniach.',
    url: `${siteBaseUrl}/poradniki/`,
    publisher: buildSitePublisher(),
    mainEntity: {
      '@type': 'ItemList',
      itemListElement: Object.entries(guideSchemas).map(([path, name], index) => ({ '@type': 'ListItem', position: index + 1, name, url: `${siteBaseUrl}${path}` }))
    }
  });
}

if (guideSchemas[currentPath]) {
  const title = guideSchemas[currentPath];
  addJsonLd({
    '@context': 'https://schema.org',
    '@type': 'Article',
    headline: title,
    description: `${title} — praktyczny poradnik pogodowy MeteoLive napisany prostym językiem.`,
    inLanguage: 'pl-PL',
    url: `${siteBaseUrl}${currentPath}`,
    mainEntityOfPage: `${siteBaseUrl}${currentPath}`,
    author: buildSitePublisher(),
    publisher: buildSitePublisher()
  });
}

const weatherCodeLabels = {
  clearsky: 'bezchmurnie', fair: 'pogodnie', partlycloudy: 'częściowe zachmurzenie', cloudy: 'pochmurno',
  lightrain: 'słaby deszcz', rain: 'deszcz', heavyrain: 'silny deszcz', lightsnow: 'słaby śnieg', snow: 'śnieg', heavysnow: 'silny śnieg',
  sleet: 'deszcz ze śniegiem', fog: 'mgła', lightrainshowers: 'przelotny słaby deszcz', rainshowers: 'przelotny deszcz', heavyrainshowers: 'silne przelotne opady',
  thunderstorm: 'burza', rainandthunder: 'deszcz i burza', heavyrainandthunder: 'silny deszcz i burza'
};

function injectForecastStyles() {
  if (document.getElementById('meteolive-forecast-styles')) return;
  const style = document.createElement('style');
  style.id = 'meteolive-forecast-styles';
  style.textContent = `
    .forecast-widget { margin-top: 0; }
    .forecast-widget h2 { margin-top: .6rem; }
    .forecast-widget h3 { margin-top: 1.6rem; }
    .forecast-metric:first-child strong { font-size: 2.4rem; line-height: 1.1; }
    .forecast-hour p, .forecast-day p { margin: .35rem 0; }
    .forecast-header, .city-search-actions { display: flex; justify-content: space-between; gap: 1rem; align-items: flex-start; }
    .forecast-current { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 1rem; margin-top: 1rem; }
    .forecast-metric, .forecast-hour, .forecast-day, .search-result-card { border: 1px solid rgba(148, 163, 184, .18); border-radius: 18px; padding: 1rem; background: rgba(15, 23, 42, .42); }
    .forecast-metric strong { display: block; font-size: 1.45rem; margin-top: .25rem; color: #f8fafc; }
    .forecast-metric span, .forecast-hour span, .forecast-day span, .forecast-source, .city-search-help, .search-result-card span { color: #94a3b8; font-size: .9rem; }
    .forecast-hours { display: grid; grid-auto-flow: column; grid-auto-columns: 172px; gap: .75rem; margin-top: 1rem; padding-bottom: .75rem; overflow-x: auto; scrollbar-color: rgba(148, 163, 184, .5) transparent; }
    .forecast-days { display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 1rem; margin-top: 1rem; }
    .forecast-hour strong, .forecast-day strong, .search-result-card strong { display: block; margin: .35rem 0; color: #f8fafc; }
    .forecast-source { margin-top: 1rem; }
    .forecast-error { border: 1px solid rgba(248, 113, 113, .35); background: rgba(127, 29, 29, .22); padding: 1rem; border-radius: 18px; }
    .city-search-box { margin-top: 1.5rem; }
    .city-search-form { display: grid; grid-template-columns: 1fr auto; gap: .75rem; margin-top: 1rem; }
    .city-search-form input { width: 100%; border: 1px solid rgba(148, 163, 184, .28); background: rgba(15, 23, 42, .72); color: #f8fafc; border-radius: 16px; padding: 1rem; font: inherit; }
    .city-search-form input::placeholder { color: #94a3b8; }
    .city-search-status { margin-top: .85rem; color: #cbd5e1; }
    .city-card-hidden { display: none !important; }
    .city-search-results { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .85rem; margin-top: 1rem; }
    .search-result-card { text-decoration: none; color: inherit; }
    .search-result-card:hover { transform: translateY(-2px); }
    @media (max-width: 1100px) { .forecast-current { grid-template-columns: repeat(3, minmax(0, 1fr)); } .forecast-days, .city-search-results { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
    @media (max-width: 800px) { .forecast-current { grid-template-columns: 1fr 1fr; } .city-search-results { grid-template-columns: 1fr 1fr; } .forecast-header, .city-search-actions { display: block; } .city-search-form { grid-template-columns: 1fr; } }
    @media (max-width: 520px) { .forecast-current, .forecast-days { grid-template-columns: 1fr 1fr; gap: .6rem; } .forecast-metric, .forecast-hour, .forecast-day { padding: .8rem; } .city-search-results { grid-template-columns: 1fr; } }
  `;
  document.head.appendChild(style);
}

function normalizeText(value) {
  return String(value || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/ł/g, 'l');
}

function scoreCitySearchMatch(city, query) {
  const normalizedQuery = normalizeText(query);
  if (!normalizedQuery) return null;

  const name = normalizeText(city.name);
  const slug = normalizeText(city.slug);
  const county = normalizeText(city.county);
  const voivodeship = normalizeText(city.voivodeship);
  const voivodeshipSlug = normalizeText(city.voivodeshipSlug);

  if (name === normalizedQuery || slug === normalizedQuery) return 0;
  if (name.startsWith(normalizedQuery)) return 10;
  if (slug.startsWith(normalizedQuery)) return 15;
  if (name.includes(normalizedQuery)) return 25;
  if (slug.includes(normalizedQuery)) return 35;
  if (county.includes(normalizedQuery)) return 60;
  if (voivodeship.includes(normalizedQuery)) return 70;
  if (voivodeshipSlug.includes(normalizedQuery)) return 80;
  return null;
}

function compareCitySearchResults(a, b) {
  if (a.score !== b.score) return a.score - b.score;
  return a.city.name.localeCompare(b.city.name, 'pl');
}

function cleanSymbolCode(symbol) {
  if (!symbol) return 'prognoza';
  return symbol.replace(/_(day|night|polartwilight)$/g, '');
}

function describeWeather(symbol) {
  const clean = cleanSymbolCode(symbol);
  return weatherCodeLabels[clean] || clean.replaceAll('_', ' ');
}

function getPrecipitation(block) {
  return block?.data?.next_1_hours?.details?.precipitation_amount ?? block?.data?.next_6_hours?.details?.precipitation_amount ?? 0;
}

function formatForecastTime(time) {
  return new Intl.DateTimeFormat('pl-PL', { weekday: 'short', hour: '2-digit', minute: '2-digit' }).format(new Date(time));
}

function formatForecastDay(dateKey) {
  return new Intl.DateTimeFormat('pl-PL', { weekday: 'short', day: '2-digit', month: '2-digit' }).format(new Date(`${dateKey}T12:00:00`));
}

function buildDailyForecast(timeseries) {
  const daily = {};
  timeseries.forEach((block) => {
    const date = new Date(block.time);
    const dateKey = date.toISOString().slice(0, 10);
    const hour = date.getUTCHours();
    const details = block.data.instant.details || {};
    const temp = details.air_temperature;
    const symbol = cleanSymbolCode(block.data.next_6_hours?.summary?.symbol_code || block.data.next_1_hours?.summary?.symbol_code || '');
    if (!Number.isFinite(temp)) return;
    if (!daily[dateKey]) daily[dateKey] = { min: temp, max: temp, precipitation: 0, symbols: {} };
    daily[dateKey].min = Math.min(daily[dateKey].min, temp);
    daily[dateKey].max = Math.max(daily[dateKey].max, temp);
    daily[dateKey].symbols[symbol] = (daily[dateKey].symbols[symbol] || 0) + 1;
    if (hour % 6 === 0) daily[dateKey].precipitation += block.data.next_6_hours?.details?.precipitation_amount ?? getPrecipitation(block);
  });
  return Object.entries(daily).slice(0, 7).map(([dateKey, value]) => {
    const dominantSymbol = Object.entries(value.symbols).sort((a, b) => b[1] - a[1])[0]?.[0] || '';
    return { dateKey, min: Math.round(value.min), max: Math.round(value.max), precipitation: value.precipitation, description: describeWeather(dominantSymbol) };
  });
}

function createForecastSection(cityName) {
  injectForecastStyles();
  const section = document.createElement('section');
  section.className = 'section forecast-widget';
  section.innerHTML = `<div class="container content-card" data-forecast-widget><div class="forecast-header"><div><span class="eyebrow"><span class="pulse"></span> Prognoza zewnętrzna</span><h2>Pogoda ${cityName} — prognoza</h2><p class="section-intro">Prognoza jest pobierana z MET Norway na podstawie współrzędnych miasta i zapisywana lokalnie w przeglądarce na około 60 minut.</p></div></div><p>Ładuję prognozę...</p></div>`;
  const hero = document.querySelector('.hero');
  if (hero?.parentNode) hero.parentNode.insertBefore(section, hero.nextSibling);
  return section.querySelector('[data-forecast-widget]');
}

// Astronomical calculation of UV index
function estimateUvIndexFromCoords(lat, lon, cloudPercent) {
  const now = new Date();
  const hour = now.getUTCHours() + 1.5; // Polish offset UTC+1 / UTC+2 approx
  const dayOfYear = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000);
  const declination = 23.45 * Math.sin((360 / 365) * (dayOfYear - 80) * Math.PI / 180);
  const hourAngle = (hour - 12) * 15;
  const latRad = lat * Math.PI / 180;
  const declRad = declination * Math.PI / 180;
  const haRad = hourAngle * Math.PI / 180;
  const sinElevation = Math.sin(latRad) * Math.sin(declRad) + Math.cos(latRad) * Math.cos(declRad) * Math.cos(haRad);
  const elevationDeg = Math.asin(sinElevation) * 180 / Math.PI;

  if (elevationDeg <= 0) return 0.0;
  
  let clearSkyUv = 12.5 * sinElevation;
  const seasonalFactor = 0.8 + 0.2 * Math.cos((360/365)*(dayOfYear - 172)*Math.PI/180);
  clearSkyUv *= seasonalFactor;
  
  const cloudFactor = 1.0 - 0.75 * Math.pow(cloudPercent / 100, 2);
  const calculated = clearSkyUv * cloudFactor;
  return parseFloat(Math.max(0.0, calculated).toFixed(1));
}

function getUvLabel(uv) {
  if (uv >= 8) return 'Bardzo silny 🔴';
  if (uv >= 6) return 'Silny 🟠';
  if (uv >= 3) return 'Umiarkowany 🟡';
  if (uv > 0) return 'Słaby 🟢';
  return 'Brak ⚪';
}

// Biometeo calculation
function calculateBiomet(timeseries, nowBlock) {
  const currentDetails = nowBlock.data.instant.details || {};
  const pNow = currentDetails.air_pressure_at_sea_level;
  const pFuture = timeseries[3]?.data?.instant?.details?.air_pressure_at_sea_level; // +3 hours
  const windSpeed = currentDetails.wind_speed || 0;
  const humidity = currentDetails.relative_humidity || 0;

  let pressureTrend = 0;
  if (pNow && pFuture) {
    pressureTrend = pFuture - pNow; // change in 3 hours
  }

  // Favorable: Stable pressure, light wind, moderate humidity, no rain
  // Unfavorable: rapid pressure drops or high wind
  let status = 'neutral';
  let label = 'Obojętny';
  let desc = 'Brak wyraźnego wpływu pogody na samopoczucie.';
  let tagClass = 'biometeo-tag-neutral';

  if (pressureTrend < -1.5 || windSpeed > 7.5 || getPrecipitation(nowBlock) > 1.0) {
    status = 'unfavorable';
    label = 'Niekorzystny 🔴';
    desc = 'Możliwe bóle głowy, senność, spadek koncentracji i rozdrażnienie.';
    tagClass = 'biometeo-tag-unfavorable';
  } else if (pressureTrend > 1.5) {
    status = 'unfavorable';
    label = 'Niekorzystny 🔴';
    desc = 'Możliwe skoki ciśnienia tętniczego krwi, niepokój i trudności z zasypianiem.';
    tagClass = 'biometeo-tag-unfavorable';
  } else if (windSpeed < 4 && humidity > 40 && humidity < 75 && !getPrecipitation(nowBlock)) {
    status = 'favorable';
    label = 'Korzystny 🟢';
    desc = 'Wzrost energii życiowej, wysoki poziom koncentracji i dobre samopoczucie.';
    tagClass = 'biometeo-tag-favorable';
  }

  return { status, label, desc, tagClass };
}

function renderForecast(container, cityName, data, lat, lon) {
  const timeseries = data?.properties?.timeseries || [];
  if (!timeseries.length) throw new Error('Brak danych prognozy');
  const nowBlock = timeseries[0];
  const details = nowBlock.data.instant.details || {};
  const symbol = nowBlock.data.next_1_hours?.summary?.symbol_code || nowBlock.data.next_6_hours?.summary?.symbol_code || '';
  const nextBlocks = timeseries.slice(0, 12);
  const dailyForecast = buildDailyForecast(timeseries);
  const updatedAt = new Intl.DateTimeFormat('pl-PL', { day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' }).format(new Date());

  // Calculate UV Index
  const cloudPercent = details.cloud_area_fraction ?? 0;
  const uvVal = estimateUvIndexFromCoords(lat || 52.23, lon || 21.01, cloudPercent);
  const uvLabel = getUvLabel(uvVal);

  // Calculate Biometeo
  const biomet = calculateBiomet(timeseries, nowBlock);

  container.innerHTML = `
    <div class="forecast-header">
      <div>
        <span class="eyebrow"><span class="pulse"></span> Prognoza zewnętrzna</span>
        <h2>Pogoda ${cityName} — teraz i kolejne dni</h2>
        <p class="section-intro">Dane orientacyjne dla współrzędnych miasta. Przy groźnej pogodzie sprawdzaj też oficjalne ostrzeżenia IMGW-PIB.</p>
      </div>
      <p class="notice">Aktualizacja widoku: ${updatedAt}</p>
    </div>
    
    <div class="forecast-current">
      <div class="forecast-metric">
        <span>Temperatura</span>
        <strong>${Math.round(details.air_temperature)}°C</strong>
      </div>
      <div class="forecast-metric">
        <span>Warunki</span>
        <strong>${describeWeather(symbol)}</strong>
      </div>
      <div class="forecast-metric">
        <span>Wiatr</span>
        <strong>${Math.round((details.wind_speed || 0) * 3.6)} km/h</strong>
      </div>
      <div class="forecast-metric">
        <span>Opad</span>
        <strong>${getPrecipitation(nowBlock).toFixed(1)} mm</strong>
      </div>
      <div class="forecast-metric">
        <span>Indeks UV</span>
        <strong>${uvVal}</strong>
        <span>${uvLabel}</span>
        <a href="/kalkulatory/bezpieczne-opalanie/?uv=${uvVal}" style="font-size: 0.8rem; color: var(--accent); display: block; margin-top: 4px; font-weight: 700;">Bezpieczne opalanie →</a>
      </div>
      <div class="forecast-metric biometeo-card">
        <span>Biomet</span>
        <span class="biometeo-status-tag ${biomet.tagClass}">${biomet.label}</span>
        <span style="font-size: 0.78rem; line-height: 1.35; margin-top: 2px;">${biomet.desc}</span>
      </div>
    </div>

    <h3>Najbliższe 12 godzin</h3>
    <div class="forecast-hours" tabindex="0" role="group" aria-label="Prognoza godzinowa, przewijana w poziomie">
      ${nextBlocks.map((block) => {
        const itemDetails = block.data.instant.details || {};
        const itemSymbol = block.data.next_1_hours?.summary?.symbol_code || block.data.next_6_hours?.summary?.symbol_code || '';
        return `
          <div class="forecast-hour">
            <span>${formatForecastTime(block.time)}</span>
            <strong>${Math.round(itemDetails.air_temperature)}°C</strong>
            <p>${describeWeather(itemSymbol)}</p>
            <span>Wiatr: ${Math.round((itemDetails.wind_speed || 0) * 3.6)} km/h · Opad: ${getPrecipitation(block).toFixed(1)} mm</span>
          </div>
        `;
      }).join('')}
    </div>

    <h3>Prognoza na kolejne dni</h3>
    <div class="forecast-days">
      ${dailyForecast.map((day) => `
        <div class="forecast-day">
          <span>${formatForecastDay(day.dateKey)}</span>
          <strong>${day.min}°C / ${day.max}°C</strong>
          <p>${day.description}</p>
          <span>Opad: ${day.precipitation.toFixed(1)} mm</span>
        </div>
      `).join('')}
    </div>
    
    <p class="forecast-source">Dalsza prognoza jest orientacyjna i może się zmieniać. Źródło prognozy: <a href="https://api.met.no/" rel="nofollow noopener">MET Norway / api.met.no</a>. MeteoLive nie jest oficjalnym serwisem ostrzeżeń — komunikaty bezpieczeństwa sprawdzaj w IMGW-PIB.</p>
  `;
}

async function loadCityForecast() {
  const match = currentPath.match(/^\/pogoda\/([^/]+)\/$/);
  if (!match) return;
  const slug = match[1];
  const city = getCityInfo(slug);
  if (!city) return;
  const { name: cityName, lat, lon } = city;
  const container = createForecastSection(cityName);
  const cacheKey = `meteolive_forecast_${slug}_v2`;
  const maxAgeMs = 60 * 60 * 1000;
  try {
    const cached = JSON.parse(localStorage.getItem(cacheKey) || 'null');
    if (cached && Date.now() - cached.savedAt < maxAgeMs) {
      renderForecast(container, cityName, cached.data, lat, lon);
      return;
    }
    const url = `https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=${lat.toFixed(4)}&lon=${lon.toFixed(4)}`;
    const response = await fetch(url, { headers: { 'Accept': 'application/json' } });
    if (!response.ok) throw new Error(`MET Norway API error: ${response.status}`);
    const data = await response.json();
    localStorage.setItem(cacheKey, JSON.stringify({ savedAt: Date.now(), data }));
    renderForecast(container, cityName, data, lat, lon);
  } catch (error) {
    container.innerHTML = `<h2>Pogoda ${cityName} — prognoza chwilowo niedostępna</h2><div class="forecast-error"><p>Nie udało się pobrać prognozy z MET Norway. Radary i mapy pogodowe poniżej nadal działają.</p></div><p class="forecast-source">Źródło prognozy: <a href="https://api.met.no/" rel="nofollow noopener">MET Norway / api.met.no</a>.</p>`;
  }
}

function distanceKm(lat1, lon1, lat2, lon2) {
  const radius = 6371;
  const toRad = (value) => value * Math.PI / 180;
  const dLat = toRad(lat2 - lat1);
  const dLon = toRad(lon2 - lon1);
  const a = Math.sin(dLat / 2) ** 2 + Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2;
  return radius * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
}

function initCitySearch() {
  const input = document.querySelector('[data-city-search-input]');
  const cards = Array.from(document.querySelectorAll('[data-city-card]'));
  const countEl = document.querySelector('[data-city-search-count]');
  const status = document.querySelector('[data-city-location-status]');
  const locateButton = document.querySelector('[data-city-locate-button]');
  const results = document.querySelector('[data-city-search-results]');
  if (!input) return;
  injectForecastStyles();

  const updateCount = (visible, label = 'miast') => {
    if (!countEl) return;
    if (visible === 1) countEl.textContent = `Znaleziono 1 ${label === 'województw' ? 'województwo' : 'miasto'}.`;
    else countEl.textContent = `Znaleziono ${visible} ${label}.`;
  };

  const renderSearchResults = (items) => {
    if (!results) return;
    results.innerHTML = items.slice(0, citySearchResultLimit).map((city) => `<a class="search-result-card" href="/pogoda/${city.slug}/"><span>${city.voivodeship || 'Miasto'}</span><strong>${city.name}</strong><span>Powiat: ${city.county || '—'} · Otwórz prognozę →</span></a>`).join('');
  };

  const filterCities = () => {
    const query = normalizeText(input.value.trim());

    if (cards.length) {
      let visibleCards = 0;
      cards.forEach((card) => {
        const name = normalizeText(card.dataset.cityName || card.dataset.regionName || card.textContent);
        const slug = normalizeText(card.dataset.citySlug || card.dataset.regionSlug || '');
        const matches = !query || name.includes(query) || slug.includes(query);
        card.classList.toggle('city-card-hidden', !matches);
        if (matches) visibleCards += 1;
      });
      updateCount(visibleCards, document.querySelector('[data-region-grid]') ? 'województw' : 'miast');
    }

    if (results) {
      if (!query) {
        results.innerHTML = '';
        if (!cards.length) updateCount(weatherCities.length, 'miast');
        return;
      }
      const matchedCities = weatherCities
        .map((city) => ({ city, score: scoreCitySearchMatch(city, query) }))
        .filter((item) => item.score !== null)
        .sort(compareCitySearchResults)
        .map((item) => item.city);
      renderSearchResults(matchedCities);
      updateCount(matchedCities.length, 'miast');
    }
  };

  input.addEventListener('input', filterCities);
  if (cards.length) updateCount(cards.length, document.querySelector('[data-region-grid]') ? 'województw' : 'miast');
  if (results) renderSearchResults([]);

  if (locateButton) {
    locateButton.addEventListener('click', () => {
      if (!navigator.geolocation) {
        if (status) status.textContent = 'Twoja przeglądarka nie obsługuje geolokalizacji.';
        return;
      }
      if (status) status.textContent = 'Sprawdzam najbliższe miasto...';
      navigator.geolocation.getCurrentPosition((position) => {
        const { latitude, longitude } = position.coords;
        const nearest = weatherCities.map((city) => ({ ...city, distance: distanceKm(latitude, longitude, city.lat, city.lon) })).sort((a, b) => a.distance - b.distance)[0];
        if (!nearest) return;
        if (status) status.textContent = `Najbliższe dostępne miasto: ${nearest.name} (${Math.round(nearest.distance)} km). Przekierowuję...`;
        window.location.href = `/pogoda/${nearest.slug}/`;
      }, () => {
        if (status) status.textContent = 'Nie udało się pobrać lokalizacji. Wpisz nazwę miasta ręcznie.';
      }, { enableHighAccuracy: false, timeout: 10000, maximumAge: 600000 });
    });
  }
}

async function addWeatherCollectionSchemas() {
  await loadWeatherCities();

  if (currentPath === '/pogoda/') {
    addJsonLd({
      '@context': 'https://schema.org',
      '@type': 'CollectionPage',
      name: 'Pogoda w Polsce według województw',
      description: 'Indeks pogody MeteoLive: województwa, wyszukiwarka miast i lokalne prognozy pogody.',
      url: `${siteBaseUrl}/pogoda/`,
      publisher: buildSitePublisher(),
      mainEntity: {
        '@type': 'ItemList',
        itemListElement: weatherRegions.map((region, index) => ({
          '@type': 'ListItem',
          position: index + 1,
          name: region.name,
          url: `${siteBaseUrl}/pogoda/${region.slug}/`,
          description: `Miasta w bazie MeteoLive: ${getRegionCityCount(region.slug)}`
        }))
      }
    });
  }

  if (currentPath === '/pogoda/mazowieckie/') {
    const mazowieckieCities = weatherCities.filter((city) => city.voivodeshipSlug === 'mazowieckie');
    addJsonLd({
      '@context': 'https://schema.org',
      '@type': 'CollectionPage',
      name: 'Pogoda mazowieckie',
      description: 'Miasta i powiaty w województwie mazowieckim dostępne w MeteoLive.',
      url: `${siteBaseUrl}/pogoda/mazowieckie/`,
      publisher: buildSitePublisher(),
      mainEntity: {
        '@type': 'ItemList',
        itemListElement: mazowieckieCities.map((city, index) => ({ '@type': 'ListItem', position: index + 1, name: city.name, url: `${siteBaseUrl}/pogoda/${city.slug}/` }))
      }
    });
  }
}

async function initWeatherFeatures() {
  await loadWeatherCities();
  await loadCityForecast();
  initCitySearch();
  addWeatherCollectionSchemas();
}

initWeatherFeatures();
loadImgwWarnings();

const cookieConsentKey = 'meteolive_cookie_consent_v1';
const gaMeasurementId = 'G-MQ1X7GSLXX';

function loadGoogleAnalytics() {
  if (window.meteoliveGaLoaded) return;
  window.meteoliveGaLoaded = true;
  const gaScript = document.createElement('script');
  gaScript.async = true;
  gaScript.src = `https://www.googletagmanager.com/gtag/js?id=${gaMeasurementId}`;
  document.head.appendChild(gaScript);
  window.dataLayer = window.dataLayer || [];
  function gtag(){ window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('js', new Date());
  gtag('config', gaMeasurementId, { anonymize_ip: true });
}

function createCookieConsentBanner() {
  if (localStorage.getItem(cookieConsentKey)) return;
  const banner = document.createElement('section');
  banner.className = 'cookie-banner';
  banner.setAttribute('aria-label', 'Informacja o cookies');
  banner.innerHTML = `<div class="cookie-banner__content"><strong>Cookies, zewnętrzne mapy i analityka</strong><p>MeteoLive korzysta z podstawowych rozwiązań technicznych, zewnętrznych map pogodowych i prognozy MET Norway. Google Analytics uruchomimy tylko po kliknięciu „Akceptuję”.</p><a href="/cookies/">Dowiedz się więcej</a></div><div class="cookie-banner__actions"><button type="button" class="btn cookie-secondary" data-cookie-choice="necessary">Tylko niezbędne</button><button type="button" class="btn primary" data-cookie-choice="accepted">Akceptuję</button></div>`;
  banner.querySelectorAll('[data-cookie-choice]').forEach((button) => {
    button.addEventListener('click', () => {
      const choice = button.dataset.cookieChoice || 'closed';
      localStorage.setItem(cookieConsentKey, choice);
      if (choice === 'accepted') loadGoogleAnalytics();
      banner.remove();
    });
  });
  document.body.appendChild(banner);
}

if (localStorage.getItem(cookieConsentKey) === 'accepted') loadGoogleAnalytics();
createCookieConsentBanner();