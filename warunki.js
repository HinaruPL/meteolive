// Tabela warunków dla największych miast (MET Norway, CC BY 4.0).
// Użycie: <div data-warunki="wiatr|kierowcy|astro"></div>
(function () {
  const box = document.querySelector('[data-warunki]');
  if (!box) return;
  const mode = box.dataset.warunki;
  const CITIES = [
    ["warszawa", "Warszawa", 52.23, 21.0111],
    ["krakow", "Kraków", 50.0614, 19.9372],
    ["lodz", "Łódź", 51.75, 19.4667],
    ["wroclaw", "Wrocław", 51.11, 17.0325],
    ["poznan", "Poznań", 52.4083, 16.9336],
    ["gdansk", "Gdańsk", 54.3483, 18.654],
    ["szczecin", "Szczecin", 53.4247, 14.5553],
    ["lublin", "Lublin", 51.25, 22.5667],
    ["bialystok", "Białystok", 53.1324, 23.1687],
    ["katowice", "Katowice", 50.25, 19],
    ["rzeszow", "Rzeszów", 50.0411, 21.9989],
    ["olsztyn", "Olsztyn", 53.7784, 20.4801]
  ];
  const CACHE = 'meteolive_warunki_v1';
  const TTL = 60 * 60 * 1000;
  const DIRS = ['północny', 'płn.-wsch.', 'wschodni', 'płd.-wsch.', 'południowy', 'płd.-zach.', 'zachodni', 'płn.-zach.'];
  const num = (v, digits = 0) => Number(v).toLocaleString('pl-PL', { minimumFractionDigits: digits, maximumFractionDigits: digits });
  const hourPl = (t) => Number(new Intl.DateTimeFormat('en-GB', { hour: '2-digit', hourCycle: 'h23', timeZone: 'Europe/Warsaw' }).format(new Date(t)));

  // Zapisujemy tylko potrzebne pola z najbliższych 36 godzin.
  const reduce = (json) => json.properties.timeseries.slice(0, 36).map((e) => {
    const d = e.data.instant.details;
    const n = e.data.next_1_hours;
    return {
      t: Date.parse(e.time), temp: d.air_temperature, hum: d.relative_humidity,
      wind: d.wind_speed * 3.6, dir: d.wind_from_direction,
      cloud: d.cloud_area_fraction, low: d.cloud_area_fraction_low, high: d.cloud_area_fraction_high,
      fog: d.fog_area_fraction || 0, rain: n ? n.details.precipitation_amount : 0
    };
  });

  const readCache = () => {
    try {
      const c = JSON.parse(localStorage.getItem(CACHE));
      return c && Date.now() - c.savedAt < TTL ? c : null;
    } catch (e) { return null; }
  };

  async function load() {
    const cached = readCache();
    if (cached) return cached;
    const results = await Promise.allSettled(CITIES.map(async ([slug, , lat, lon]) => {
      const r = await fetch(`https://api.met.no/weatherapi/locationforecast/2.0/complete?lat=${lat}&lon=${lon}`, { headers: { Accept: 'application/json' } });
      if (!r.ok) throw new Error(String(r.status));
      return [slug, reduce(await r.json())];
    }));
    const data = Object.fromEntries(results.filter((r) => r.status === 'fulfilled').map((r) => r.value));
    if (!Object.keys(data).length) throw new Error('brak danych');
    const fresh = { savedAt: Date.now(), data };
    if (Object.keys(data).length === CITIES.length) {
      try { localStorage.setItem(CACHE, JSON.stringify(fresh)); } catch (e) { /* brak miejsca lub blokada */ }
    }
    return fresh;
  }

  const upcoming = (series) => series.filter((p) => p.t > Date.now() - 60 * 60 * 1000);
  const avg = (list, key) => list.reduce((sum, p) => sum + p[key], 0) / list.length;
  const tag = (text, kind) => `<span class="warunki-tag warunki-${kind}">${text}</span>`;

  const VIEWS = {
    start: {
      limit: 7,
      head: ['Miasto', 'Teraz', 'Opad (6 h)', 'Wiatr'],
      row(series) {
        const s = upcoming(series).slice(0, 6);
        return { sort: 0, cells: [`<strong>${num(s[0].temp)}°C</strong>`, `${num(s.reduce((sum, p) => sum + p.rain, 0), 1)} mm`, `${num(s[0].wind)} km/h`] };
      }
    },
    wiatr: {
      head: ['Miasto', 'Teraz', 'Kierunek (skąd wieje)', 'Najsilniej w ciągu 12 h'],
      row(series) {
        const s = upcoming(series).slice(0, 12);
        const max = s.reduce((a, b) => (b.wind > a.wind ? b : a));
        return { sort: -s[0].wind, cells: [`<strong>${num(s[0].wind)} km/h</strong>`, DIRS[Math.round(s[0].dir / 45) % 8], `${num(max.wind)} km/h ok. ${hourPl(max.t)}:00`] };
      }
    },
    kierowcy: {
      head: ['Miasto', 'Temperatura', 'Opad w ciągu 6 h', 'Wiatr średni', 'Na co uważać'],
      row(series) {
        const s = upcoming(series).slice(0, 6);
        const min = Math.min(...s.map((p) => p.temp));
        const rain = s.reduce((sum, p) => sum + p.rain, 0);
        const wind = Math.max(...s.map((p) => p.wind));
        const tags = [];
        if (min <= 2 && (rain > 0 || s.some((p) => p.hum >= 90))) tags.push(tag('możliwa śliskość', 'bad'));
        else if (min <= 0) tags.push(tag('mróz', 'mid'));
        if (s.some((p) => p.fog >= 50)) tags.push(tag('mgła', 'mid'));
        if (rain >= 5 || s.some((p) => p.rain >= 2)) tags.push(tag('intensywny opad', 'mid'));
        else if (rain >= 0.2) tags.push(tag('mokra droga', 'mid'));
        if (wind >= 35) tags.push(tag('silny wiatr', 'mid'));
        return { sort: 0, cells: [`<strong>${num(s[0].temp)}°C</strong> (min. ${num(min)}°C)`, `${num(rain, 1)} mm`, `do ${num(wind)} km/h`, tags.join(' ') || 'brak sygnałów w prognozie'] };
      }
    },
    astro: {
      head: ['Miasto', 'Chmury w nocy', 'Niskie', 'Wysokie', 'Ocena'],
      row(series) {
        // Najbliższa noc: ciągły blok godzin 21:00–3:00 czasu polskiego.
        const night = [];
        for (const p of upcoming(series)) {
          const h = hourPl(p.t);
          if (h >= 21 || h < 3) night.push(p);
          else if (night.length) break;
        }
        if (!night.length) return null;
        const c = avg(night, 'cloud');
        const verdict = c <= 25 ? tag('dobre okno', 'good') : c <= 60 ? tag('możliwe przejaśnienia', 'mid') : tag('pochmurno', 'bad');
        return { sort: c, cells: [`<strong>${num(c)}%</strong>`, `${num(avg(night, 'low'))}%`, `${num(avg(night, 'high'))}%`, verdict] };
      }
    }
  };

  function render({ savedAt, data }) {
    const view = VIEWS[mode];
    const rows = CITIES.filter(([slug]) => data[slug] && upcoming(data[slug]).length)
      .map(([slug, name]) => ({ slug, name, row: view.row(data[slug]) }))
      .filter((r) => r.row).sort((a, b) => a.row.sort - b.row.sort).slice(0, view.limit);
    if (!rows.length) throw new Error('brak wierszy');
    const time = new Date(savedAt).toLocaleTimeString('pl-PL', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Warsaw' });
    box.innerHTML = `<div class="warunki-scroll"><table class="warunki${view.head.length > 4 ? ' warunki-stos' : ''}"><thead><tr>${view.head.map((h) => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${
      rows.map((r) => `<tr><th scope="row"><a href="/pogoda/${r.slug}/">${r.name}</a></th>${r.row.cells.map((c, i) => `<td data-label="${view.head[i + 1]}">${c}</td>`).join('')}</tr>`).join('')
    }</tbody></table></div><p class="notice">Pobrano o ${time}. Prognoza modelowa, nie pomiar. Dane: <a href="https://api.met.no/" rel="nofollow noopener">MET Norway</a> (CC BY 4.0), przetworzone przez MeteoLive.</p>`;
  }

  load().then(render).catch(() => {
    box.innerHTML = '<p class="notice">Prognoza jest chwilowo niedostępna. Sprawdź <a href="/pogoda/">pogodę dla swojego miasta</a> albo odśwież stronę za kilka minut.</p>';
  });
})();
