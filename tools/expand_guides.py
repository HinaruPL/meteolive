import os
import re
import json

root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
guides_dir = os.path.join(root_dir, 'poradniki')

guide_expansions = {
    'co-oznaczaja-kolory-na-radarze-pogodowym': {
        'faq': [
            {"question": "Co oznacza kolor fioletowy na radarze opadów?", "answer": "Kolor fioletowy (oraz biały) oznacza ekstremalne natężenie opadów, przekraczające zazwyczaj 55 dBZ. W okresie letnim prawie zawsze zwiastuje to opad gradu o znacznej średnicy oraz gwałtowne zjawiska burzowe."},
            {"question": "Jak odróżnić rzeczywisty deszcz od zakłóceń radaru?", "answer": "Zakłócenia (tzw. ground clutter) zazwyczaj nie poruszają się w spójnym kierunku, pojawiają się punktowo i znikają w kolejnych klatkach animacji. Rzeczywisty deszcz tworzy spójne strefy przemieszczające się zgodnie z kierunkiem wiatru."},
            {"question": "Jak sieć POLRAD mierzy opady w Polsce?", "answer": "W Polsce działa sieć POLRAD składająca się z 10 nowoczesnych radarów dopplerowskich (np. w Legionowie, Poznaniu, Gdańsku). Skanują one niebo co 10 minut w promieniu do 250 km."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Fizyka teledetekcji: Reflektywność i jednostka dBZ</h2>
        <p>Interpretacja kolorów na radarze opadów wymaga zrozumienia podstawowych praw fizyki rządzących teledetekcją aktywnej. Radar pogodowy wysyła kierunkową wiązkę mikrofalową, która po napotkaniu hydrometeorów (kropel deszczu, gradu, płatków śniegu) ulega rozproszeniu wstecznemu. Moc powracającego echa jest przeliczana na współczynnik reflektywności meteorologicznej (\(Z\)), wyrażany w skali logarytmicznej jako \(dBZ\) (decybele reflektywności):</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ Z_{\\text{dBZ}} = 10 \\cdot \\log_{10} \\left( \\frac{Z}{Z_0} \\right) \\[
        </div>

        <p>Gdzie \(Z_0 = 1 \\text{ mm}^6/\\text{m}^3\) oznacza reflektywność odniesienia. Zależność ta sprawia, że każdy przyrost o 10 dBZ oznacza dziesięciokrotny wzrost natężenia odbitego sygnału. Skala kolorów jest skalibrowana w taki sposób, aby odzwierciedlać ten wykładniczy wzrost gęstości wody w chmurze.</p>
        
        <h3>Szczegółowa klasyfikacja kolorów na radarze opadów</h3>
        <p>Aby ułatwić użytkownikom szybką ocenę sytuacji pogodowej, dane radarowe są prezentowane w postaci mapy barwnej. Poniżej znajduje się szczegółowy opis interpretacyjny poszczególnych zakresów:</p>
        <ul>
          <li><strong>Jasnoniebieski do ciemnoniebieskiego (5–15 dBZ):</strong> Bardzo słabe opady, mżawka lub chmury piętra niskiego. Często krople wyparowują w suchym powietrzu przed dotarciem do gruntu (virga).</li>
          <li><strong>Zielony do jasnozielonego (20–30 dBZ):</strong> Słaby do umiarkowanego opad deszczu. Klasyczny opad wielkoskalowy, stabilny i bez gwałtownych porywów wiatru.</li>
          <li><strong>Żółty do pomarańczowego (35–45 dBZ):</strong> Intensywny opad deszczu. Może wskazywać na konwekcyjne chmury opadowe, pierwsze komórki burzowe lub przechodzenie frontu chłodnego.</li>
          <li><strong>Czerwony do ciemnoczerwonego (50–55 dBZ):</strong> Bardzo silne, nawalne opady deszczu. Prawie zawsze związane z dojrzałymi chmurami burzowymi Cumulonimbus. Duże ryzyko podtopień.</li>
          <li><strong>Fioletowy do białego (powyżej 55 dBZ):</strong> Ekstremalne opady deszczu i gradu. Taki odczyt oznacza obecność dużych brył lodu odbijających wiązkę radaru (zjawisko Mie).</li>
        </ul>

        <h3>Tłumienie wiązki radarowej i inne zakłócenia</h3>
        <p>Warto pamiętać, że radar meteorologiczny ma swoje fizyczne ograniczenia. Najważniejszym z nich jest <strong>tłumienie wiązki (attenuation)</strong>. Gdy sygnał przechodzi przez strefę skrajnie silnej ulewy lub gradu, ulega znacznemu osłabieniu. W rezultacie chmury znajdujące się bezpośrednio za tą ulewą mogą wydawać się na radarze znacznie słabsze niż są w rzeczywistości. Ponadto w pobliżu farm wiatrowych, gór lub wysokich budynków powstają stałe echa (ground clutter), które algorytmy filtrujące starają się usuwać, lecz czasami mogą one pojawiać się na mapie jako nieruchome plamy.</p>
      </div>
    </section>
        """
    },
    'co-oznaczaja-ostrzezenia-imgw': {
        'faq': [
            {"question": "Co oznacza 1. stopień ostrzeżenia IMGW?", "answer": "1. stopień (kolor żółty) oznacza wystąpienie warunków sprzyjających powstawaniu niebezpiecznych zjawisk meteorologicznych, które mogą powodować szkody materialne oraz zagrożenie zdrowia i życia przy braku ostrożności."},
            {"question": "Czym różni się 2. stopień od 3. stopnia ostrzeżenia?", "answer": "2. stopień (pomarańczowy) dotyczy zjawisk bardzo groźnych, mogących sparaliżować infrastrukturę. 3. stopień (czerwony) to alert najwyższy, oznaczający zjawiska katastrofalne o ogromnej sile niszczącej i bezpośrednim zagrożeniu życia."},
            {"question": "Gdzie szukać wiążących komunikatów ostrzegawczych?", "answer": "Jedynym oficjalnym źródłem w Polsce jest serwis IMGW-PIB oraz komunikaty Rządowego Centrum Bezpieczeństwa (Alert RCB)."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Prawne i naukowe podstawy działania ostrzeżeń meteorologicznych</h2>
        <p>Instytut Meteorologii i Gospodarki Wodnej — Państwowy Instytut Badawczy (IMGW-PIB) jest jedyną instytucją w Polsce odpowiedzialną za państwową służbę hydrologiczno-meteorologiczną. Ostrzeżenia wydawane przez synoptyków opierają się na analizie numerycznej modeli oraz pomiarach rzeczywistych z setek stacji synoptycznych i klimatologicznych. Prawdopodobieństwo wystąpienia zjawiska szacuje się matematycznie:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ P_{\\text{alert}} = \\frac{S_{\\text{modele}}}{S_{\\text{suma}}} \\cdot 100\\% \\[
        </div>

        <p>Gdzie \(S_{\\text{modele}}\) to liczba modeli prognostycznych wykazujących przekroczenie progów alarmowych, a \(S_{\\text{suma}}\) to całkowita liczba modeli w zespole prognostycznym. Alert jest wydawany, gdy prawdopodobieństwo \(P_{\\text{alert}}\) przekracza ustaloną wartość (zazwyczaj 70-80%).</p>
        
        <h3>Charakterystyka stopni ostrzeżeń i progi alarmowe</h3>
        <p>System ostrzeżeń w Polsce dzieli się na trzy poziomy, zintegrowane z europejską siecią Meteoalarm:</p>
        <ul>
          <li><strong>1. Stopień (Żółty):</strong> Zjawiska dość częste, ale mogące stwarzać zagrożenie. Np. wiatr w porywach 70–90 km/h, opady deszczu 30–50 mm w 24h, upał 30–34°C. Zalecana jest ostrożność i śledzenie radarów opadów.</li>
          <li><strong>2. Stopień (Pomarańczowy):</strong> Zjawiska rzadsze i znacznie silniejsze. Np. wiatr w porywach 90–115 km/h, opady deszczu 50–90 mm, upał powyżej 34°C. Istnieje duże ryzyko uszkodzenia budynków, drzew i przerw w dostawie prądu.</li>
          <li><strong>3. Stopień (Czerwony):</strong> Zjawiska ekstremalne, występujące niezwykle rzadko. Np. wiatr w porywach powyżej 115 km/h, opady powyżej 90 mm, silny mróz poniżej -30°C. Wywołują one katastrofalne zniszczenia, paraliż komunikacyjny i bezpośrednie zagrożenie życia.</li>
        </ul>

        <h3>Procedura postępowania w przypadku otrzymania Alertu RCB</h3>
        <p>Rządowe Centrum Bezpieczeństwa wysyła wiadomości SMS (Alert RCB) do użytkowników na obszarach zagrożonych 2. i 3. stopniem ostrzeżenia. Po otrzymaniu takiego komunikatu należy bezwzględnie: zabezpieczyć okna, schować przedmioty z balkonu i ogrodu, naładować telefony komórkowe oraz latarki, ograniczyć podróże do minimum i unikać przebywania pod drzewami i liniami energetycznymi.</p>
      </div>
    </section>
        """
    },
    'czym-rozni-sie-prognoza-od-radaru': {
        'faq': [
            {"question": "Co jest dokładniejsze: prognoza czy radar?", "answer": "Radar jest nieporównywalnie dokładniejszy w określaniu bieżącej lokalizacji i intensywności opadów (pokazuje stan rzeczywisty). Prognoza natomiast jest niezbędna, jeśli planujesz czas z wyprzedzeniem kilkunastu godzin lub dni."},
            {"question": "Dlaczego prognoza pogody nie przewidziała burzy u mnie?", "answer": "Burze to zjawiska lokalne (konwekcyjne) o średnicy zaledwie kilku kilometrów. Modele numeryczne o siatce np. 9 km mogą nie 'zauważyć' tak małej komórki burzowej na etapie obliczeń."},
            {"question": "Jakie modele pogodowe są najlepsze dla Polski?", "answer": "Dla Polski najwyższą sprawdzalnością cechuje się europejski model ECMWF oraz mezoskalowy model ALARO (używany m.in. przez IMGW)."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Metodologia numerycznego prognozowania pogody (NWP)</h2>
        <p>Prognozowanie pogody opiera się na rozwiązywaniu układów równań hydrodynamiki i termodynamiki opisujących stan atmosfery. Superkomputery przetwarzają dane z satelitów, balonów meteorologicznych i stacji naziemnych, tworząc trójwymiarową siatkę. Modele numeryczne (np. <strong>ECMWF</strong>, <strong>GFS</strong>, <strong>ICON</strong>) wyliczają przyszły stan atmosfery na kolejne dni. Błąd prognozy rośnie wraz z horyzontem czasowym, co opisuje średni błąd kwadratowy (<em>RMSE</em>):</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ \\text{RMSE} = \\sqrt{\\frac{1}{n}\\sum_{i=1}^{n} (P_i - O_i)^2} \\[
        </div>

        <p>Gdzie \(P_i\) to wartość prognozowana, a \(O_i\) to wartość rzeczywiście zaobserwowana. Z powodu natury chaotycznej atmosfery (efekt motyla), prognozy na okres powyżej 7-10 dni charakteryzują się bardzo niską sprawdzalnością.</p>
        
        <h3>Fizyczny pomiar radarowy — stan faktyczny na żywo</h3>
        <p>W przeciwieństwie do modeli komputerowych, radary meteorologiczne nie symulują przyszłości. Wysyłają one fizyczne fale radiowe i mierzą odbicie od kropel wody w powietrzu. Dzięki temu wiemy z dokładnością do kilkuset metrów, gdzie w tej chwili pada deszcz i w którą stronę się przemieszcza. Rozdzielczość radaru opadów (np. 250 m) jest znacznie wyższa niż rozdzielczość siatki modeli numerycznych (zazwyczaj od 2 do 13 km).</p>

        <h3>Porównanie i zasada synergii danych</h3>
        <p>Aby uzyskać optymalne rezultaty, synoptycy łączą oba narzędzia. Prognoza pozwala zaplanować dzień i określić, czy po południu istnieje ryzyko deszczu. Gdy nadchodzi prognozowana pora, uruchamia się radar opadów i radar burz, aby na bieżąco kontrolować fizyczne przemieszczanie się frontów deszczowych i komórek burzowych nad Twoją miejscowością.</p>
      </div>
    </section>
        """
    },
    'jak-czytac-radar-opadow': {
        'faq': [
            {"question": "Jak sprawdzić, w którą stronę idzie deszcz?", "answer": "Najprostszym sposobem jest uruchomienie animacji radarowej (pętli czasowej) z ostatnich 1-2 godzin. Kierunek przemieszczania się plam opadowych wskazuje kierunek ich ruchu."},
            {"question": "Czy radar wykryje mżawkę lub mgłę?", "answer": "Mżawka składa się z bardzo małych kropel, które słabo odbijają fale radaru (niska reflektywność). W odległości powyżej 50-80 km od stacji radarowej mżawka może być niewidoczna z powodu zakrzywienia wiązki."},
            {"question": "Jak odróżnić deszcz od śniegu na mapie?", "answer": "Nowoczesne radary polaryzacyjne mierzą fazę opadu, co pozwala na automatyczne pokolorowanie stref opadów deszczu (np. na niebiesko/zielono) i śniegu (np. na różowo/biało)."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Geometria propagacji fal radarowych i zakrzywienie Ziemi</h2>
        <p>Radar meteorologiczny wysyła wiązkę pod określonym kątem wzniesienia (\(\\theta\)). Z powodu zakrzywienia Ziemi oraz refrakcji atmosferycznej (ugięcia fal w chłodniejszym powietrzu), wysokość wiązki radarowej nad gruntem rośnie wraz z odległością od stacji radarowej:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ H \\approx \\frac{d^2}{2 R'_e} + d \\cdot \\sin(\\theta) \\[
        </div>

        <p>Gdzie \(d\) to odległość od nadajnika radarowego, a \(R'_e \\approx 8500 \\text{ km}\) to efektywny promień Ziemi uwzględniający refrakcję. W odległości 150 km wiązka bada chmury na wysokości powyżej 2–3 kilometrów. Z tego powodu radar może nie widzieć niskich chmur opadowych znajdujących się pod wiązką (tzw. problem horyzontu radarowego).</p>
        
        <h3>Praktyczny poradnik interpretacji mapy radarowej</h3>
        <p>Podczas korzystania z radaru opadów na smartfonie lub komputerze, wykonaj następujące kroki, aby prawidłowo ocenić sytuację:</p>
        <ol>
          <li><strong>Zlokalizuj punkt markerem:</strong> Znajdź swoją miejscowość na mapie i przyjrzyj się otoczeniu w promieniu 50 km.</li>
          <li><strong>Uruchom animację ruchu:</strong> Zobacz, czy strefa deszczu porusza się w Twoim kierunku i z jaką prędkością. Jeśli plama opadu pokonała 30 km w ciągu godziny, oznacza to prędkość ruchu frontu ok. 30 km/h.</li>
          <li><strong>Przeanalizuj intensywność:</strong> Zwróć uwagę na rdzenie opadów (kolory żółte i czerwone). Jeśli zbliża się czerwony obszar, przygotuj się na nagłą ulewę.</li>
        </ol>

        <h3>Zjawisko virga i anomalna propagacja</h3>
        <p>Niekiedy na radarze widać wyraźne opady, a na ziemi nie spada ani jedna kropla deszczu. Jest to zjawisko <strong>virga</strong> – opad deszczu paruje w suchej warstwie powietrza pod chmurą. Innym problemem jest <strong>anomalna propagacja (anaprop)</strong>, czyli silne ugięcie wiązki radarowej ku ziemi w warunkach inwersji temperatury, co sprawia, że radar odbija się od wzgórz lub morza, generując fałszywe echa.</p>
      </div>
    </section>
        """
    },
    'jak-przetrwac-upal': {
        'faq': [
            {"question": "Jakie są pierwsze objawy przegrzania organizmu?", "answer": "Objawy to silne pragnienie, ból i zawroty głowy, nudności, osłabienie, skurcze mięśni oraz przyspieszone tętno. Wymagają one natychmiastowego odpoczynku w chłodnym miejscu i nawodnienia."},
            {"question": "Dlaczego podczas upału nie należy pić lodowatej wody?", "answer": "Lodowata woda powoduje szok termiczny dla żołądka i zmusza organizm do zużycia dodatkowej energii na podgrzanie płynu. Najlepiej pić wodę o temperaturze pokojowej lub lekko chłodną."},
            {"question": "Jak chronić dzieci i seniorów w upalne dni?", "answer": "Należy dopilnować, aby regularnie pili wodę, nie przebywali na słońcu w godzinach 11:00-15:00, nosili nakrycia głowy i przebywali w najchłodniejszych pokojach."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Fizjologia obciążenia termicznego i wskaźnik Humidex</h2>
        <p>Ludzkie ciało utrzymuje stałą temperaturę wewnętrzną około 36.6°C dzięki mechanizmom termoregulacji. Główną rolę odgrywa parowanie potu z powierzchni skóry. Jednak tempo parowania zależy bezpośrednio od wilgotności powietrza. W warunkach wysokiej wilgotności powietrze jest nasycone parą wodną i parowanie potu staje się utrudnione. Wskaźnik Humidex opisuje to odczuwalne obciążenie organizmu:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ \\text{Humidex} = T + \\frac{5}{9} \\cdot (e - 10) \\[
        </div>

        <p>Gdzie \(T\) to temperatura powietrza w °C, a \(e\) to aktualne ciśnienie pary wodnej w hektopaskalach (hPa). Wartości Humidex powyżej 40 oznaczają wysoki dyskomfort i zagrożenie zdrowia, a powyżej 45 wymagają bezwzględnego unikania wysiłku fizycznego.</p>
        
        <h3>Checklista bezpieczeństwa podczas fali upałów</h3>
        <p>Aby przetrwać upalne dni bez uszczerbku na zdrowiu, wdroż poniższe zasady:</p>
        <ul>
          <li><strong>Odpowiednie nawodnienie:</strong> Pij regularnie małe łyki wody z elektrolitami (minimum 3 litry dziennie). Unikaj słodzonych napojów i alkoholu, które nasilają odwadnianie organizmu.</li>
          <li><strong>Ochrona pasywna mieszkań:</strong> Zasłoń okna roletami w ciągu dnia. Otwieraj okna wyłącznie w nocy i wczesnym rankiem, gdy temperatura zewnętrzna jest niższa niż w mieszkaniu.</li>
          <li><strong>Ubiór i kosmetyki:</strong> Noś luźne ubrania z naturalnych materiałów (len, bawełna) w jasnych kolorach. Zawsze stosuj kremy z filtrem UV (minimum SPF 30) oraz nakrycie głowy.</li>
          <li><strong>Unikaj słońca w godzinach szczytu:</strong> Ogranicz przebywanie na pełnym słońcu w godzinach 11:00-15:00, kiedy indeks promieniowania UV osiąga najwyższe wartości.</li>
        </ul>

        <h3>Udar cieplny a wyczerpanie cieplne — pierwsza pomoc</h3>
        <p>Wyczerpanie cieplne rozwija się powoli i objawia obfitym poceniem, bladością i osłabieniem. Udar cieplny jest stanem bezpośredniego zagrożenia życia – skóra staje się sucha i gorąca, tętno jest bardzo szybkie, pojawiają się zaburzenia świadomości. W przypadku podejrzenia udaru należy natychmiast wezwać pogotowie ratunkowe (tel. 112), przenieść poszkodowanego w chłodne miejsce i delikatnie schładzać jego ciało wilgotnymi kompresami.</p>
      </div>
    </section>
        """
    },
    'jak-przygotowac-sie-na-burze': {
        'faq': [
            {"question": "Co zrobić z autem przed nadchodzącą burzą?", "answer": "Przestaw samochód w bezpieczne miejsce – z dala od drzew, reklam, rusztowań i linii energetycznych. Unikaj parkowania w obniżeniach terenu, gdzie może zbierać się woda opadowa."},
            {"question": "Jak zabezpieczyć urządzenia elektryczne w domu?", "answer": "Odłącz wrażliwy sprzęt RTV/AGD (telewizory, komputery, routery) bezpośrednio z gniazdek elektrycznych. Sama listwa antyprzepięciowa może nie wystarczyć przy bliskim uderzeniu pioruna."},
            {"question": "Czy w czasie burzy bezpiecznie jest brać prysznic?", "answer": "Nie zaleca się brania prysznica ani kąpieli w wannie podczas burzy. Piorun może uderzyć w budynek lub pobliską infrastrukturę wodociągową, a metalowe rury i woda są doskonałymi przewodnikami prądu."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Fizyka wyładowań atmosferycznych i klatka Faradaya</h2>
        <p>Piorun to potężne wyładowanie elektrostatyczne zachodzące w atmosferze. Różnica potencjałów między chmurą a ziemią może sięgać setek milionów woltów, a natężenie prądu przekracza 30 000 amperów. Powietrze w kanale wyładowania rozgrzewa się do około 30 000 K (pięć razy więcej niż powierzchnia Słońca), co wywołuje gwałtowną falę uderzeniową słyszaną jako grzmot.</p>
        
        <h3>Bezpieczeństwo w samochodzie a klatka Faradaya</h3>
        <p>Samochód osobowy o metalowej karoserii stanowi doskonałe schronienie przed burzą dzięki zasadzie fizycznej znanej jako **klatka Faradaya**. Zgodnie z prawem Gaussa dla elektrostatyki, pole elektryczne wewnątrz zamkniętego przewodnika wynosi zero:</p>

        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ \\oint_{S} \\mathbf{E} \\cdot d\\mathbf{A} = \\frac{Q_{\\text{wew}}}{\\varepsilon_0} = 0 \\[
        </div>

        <p>Gdy piorun uderzy w karoserię auta, ładunek elektryczny spływa po zewnętrznej metalowej powierzchni bezpośrednio do opon i ziemi, nie zagrażając pasażerom w środku. Należy jednak pamiętać, aby nie dotykać metalowych elementów konstrukcyjnych połączonych z podwoziem.</p>

        <h3>Plan działań w różnych scenariuszach</h3>
        <p>Sposób postępowania zależy od miejsca, w którym zaskoczy Cię burza:</p>
        <ul>
          <li><strong>W domu:</strong> Zamknij wszystkie okna (silny wiatr może je wybić lub otworzyć). Odłącz urządzenia od prądu. Zabezpiecz meble ogrodowe i doniczki na balkonie.</li>
          <li><strong>Na otwartej przestrzeni:</strong> Nie stój pod pojedynczymi drzewami ani w pobliżu wysokich konstrukcji (masztów, słupów). Znajdź obniżenie terenu, kucnij ze złączonymi stopami (aby uniknąć napięcia krokowego) i nie siadaj bezpośrednio na ziemi.</li>
          <li><strong>W górach:</strong> Natychmiast zejdź z grani i metalowych ubezpieczeń (łańcuchy). Oddal się od cieków wodnych i samotnych skał. Schroń się w miarę możliwości w lesie (ale nie pod najwyższymi drzewami).</li>
          <li><strong>Nad wodą:</strong> Wyjdź natychmiast z wody i oddal się od brzegu. Woda doskonale przewodzi prąd na duże odległości. Jeśli żeglujesz, spłyń do najbliższego portu i złóż maszt.</li>
        </ul>
      </div>
    </section>
        """
    },
    'jak-sprawdzic-czy-bedzie-burza': {
        'faq': [
            {"question": "Co to jest wskaźnik CAPE?", "answer": "CAPE (Convective Available Potential Energy) to energia chwiejności konwekcyjnej wyrażana w J/kg. Określa ona ilość energii dostępnej dla wznoszącej się cząstki powietrza. Im wyższe CAPE, tym silniejsze prądy wstępujące i większa szansa na gwałtowne burze."},
            {"question": "Jak odczytywać mapy wyładowań?", "answer": "Mapy wyładowań (np. z sieci Blitzortung) pokazują uderzenia piorunów w czasie rzeczywistym. Kolory punktów zazwyczaj oznaczają czas, jaki upłynął od uderzenia – np. czerwone to uderzenia sprzed kilku minut, a żółte sprzed godziny."},
            {"question": "Jakie chmury zapowiadają burzę?", "answer": "Najważniejszym zwiastunem jest chmura Cumulonimbus (chmura burzowa), która ma kształt kowadła (incus) w górnej części. Na niebie mogą pojawiać się też chmury Altocumulus castellanus przypominające wieżyczki zamkowe."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Niestabilność termodynamiczna atmosfery i energia CAPE</h2>
        <p>Burze powstają w wyniku pionowego ruchu wilgotnego i ciepłego powietrza, które unosi się w chłodniejszym otoczeniu (zjawisko konwekcji). Do oceny intensywności tego procesu meteorolodzy wykorzystują wskaźnik <strong>CAPE (Convective Available Potential Energy)</strong>. Wskaźnik ten wyraża całkę energii wyporu wznoszącej się cząstki powietrza:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ \\text{CAPE} = \\int_{z_{\\text{LFC}}}^{z_{\\text{EL}}} g \\cdot \\left( \\frac{T_{v,\\text{cząstki}} - T_{v,\\text{otoczenia}}}{T_{v,\\text{otoczenia}}} \\right) dz \\[
        </div>

        <p>Gdzie \(z_{\\text{LFC}}\) to poziom swobodnej konwekcji, \(z_{\\text{EL}}\) to poziom równowagi, a \(T_v\) to temperatury wirtualne. Wartości CAPE powyżej 1000 J/kg oznaczają umiarkowaną chwiejność, a powyżej 2500 J/kg sygnalizują warunki sprzyjające powstawaniu niszczycielskich burz z gradem i silnym wiatrem.</p>
        
        <h3>Kluczowe wskaźniki rozwoju burz konwekcyjnych</h3>
        <p>Aby skutecznie prognozować burze, synoptycy analizują kilka powiązanych parametrów fizycznych:</p>
        <ul>
          <li><strong>Lifted Index (LI):</strong> Różnica temperatur między otoczeniem a wznoszącym się powietrzem na wysokości ok. 5.5 km. Wartości ujemne (np. -4 do -6) oznaczają niestabilną atmosferę i duże prawdopodobieństwo burzy.</li>
          <li><strong>Wind Shear (Uskok wiatru):</strong> Zmiana prędkości i kierunku wiatru wraz z wysokością. Silny uskok wiatru (np. powyżej 20 m/s w warstwie 0-6 km) organizuje burze w spójne układy wielokomórkowe lub superkomórki.</li>
          <li><strong>Wilgotność w dolnej troposferze:</strong> Powietrze u samej ziemi musi być zasobne w wilgoć (punkt rosy powyżej 15°C), aby dostarczyć paliwa (ciepła utajonego) dla prądów wstępujących.</li>
        </ul>

        <h3>Jak samodzielnie ocenić ryzyko burzy?</h3>
        <p>Przed zaplanowaniem wyjścia sprawdź mapę synoptyczną z prognozą CAPE i wskaźnika LI. Jeśli parametry są podwyższone, monitoruj regularnie <strong>radar burz</strong> na żywo oraz satelitarne zdjęcia chmur. Gdy zobaczysz dynamicznie rosnące, jasnoczerwone rdzenie opadów przemieszczające się w Twoim kierunku, oznacza to nieuchronne nadejście burzy.</p>
      </div>
    </section>
        """
    },
    'jak-sprawdzic-czy-bedzie-padac': {
        'faq': [
            {"question": "Co oznacza ciśnienie atmosferyczne w kontekście opadów?", "answer": "Spadek ciśnienia atmosferycznego zazwyczaj zwiastuje nadejście układu niskiego ciśnienia (niżu) oraz związanych z nim frontów atmosferycznych, które przynoszą opady. Rosnące ciśnienie oznacza wyż i poprawę pogody."},
            {"question": "Jak czytać zdjęcia satelitarne chmur?", "answer": "Zdjęcia satelitarne w podczerwieni (IR) pokazują temperaturę wierzchołków chmur. Im chmura jest wyższa i zimniejsza (na zdjęciach oznaczona jaskrawymi kolorami), tym grubsza jest jej warstwa i tym większe prawdopodobieństwo silnych opadów deszczu."},
            {"question": "Czym różni się opad ciągły od przelotnego?", "answer": "Opad ciągły powstaje na frontach ciepłych, trwa wiele godzin i obejmuje duże obszary. Opad przelotny (konwekcyjny) jest intensywny, nagły, krótkotrwały i występuje lokalnie (z chmur Cumulonimbus)."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Fizyka powstawania opadów i relacja Z-R</h2>
        <p>Aby w chmurze powstał opad deszczu, kropelki wody tworzące chmurę muszą ulec powiększeniu. Dzieje się to poprzez koagulację (zderzanie się kropel) oraz proces Bergerona-Findeisena (wzrost kryształków lodu kosztem parowania kropel wody). Intensywność opadu (\(R\) w mm/h) jest bezpośrednio powiązana z reflektywnością radarową (\(Z\)) za pomocą empirycznego wzoru Z-R (formuła Marshalla-Palmera):</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ Z = A \\cdot R^B = 200 \\cdot R^{1.6} \\[
        </div>

        <p>Zależność ta pozwala algorytmom radarowym przekształcić odbity sygnał elektromagnetyczny na czytelną mapę opadów wyrażoną w milimetrach wody na godzinę.</p>
        
        <h3>3 kroki do weryfikacji, czy będzie padać:</h3>
        <ol>
          <li><strong>Sprawdź ciśnienie i fronty:</strong> Zobacz na mapie synoptycznej, czy nad Polskę nadchodzi front ciepły lub chłodny. Front ciepły niesie ze sobą długotrwałe, stabilne opady deszczu, natomiast chłodny wywołuje nagłe, silne ulewy.</li>
          <li><strong>Uruchom radar opadów:</strong> Zlokalizuj swoją pozycję i zobacz, czy w odległości do 100 km na zachód lub południowy zachód (najczęstszy kierunek napływu mas powietrza w Polsce) znajdują się strefy deszczu.</li>
          <li><strong>Analizuj pętlę czasową:</strong> Sprawdź, czy strefa deszczu rośnie w siłę, czy słabnie oraz z jaką prędkością zmierza w Twoim kierunku.</li>
        </ol>

        <h3>Ograniczenia prognozy prawdopodobieństwa (PoP)</h3>
        <p>Warto pamiętać, że wskaźnik szansy na deszcz (np. 60%) podawany w prognozach automatycznych nie oznacza, że przez 60% dnia będzie padać. Określa on matematyczne prawdopodobieństwo, że w danym punkcie spadnie co najmniej 0.1 mm deszczu w prognozowanym przedziale czasowym. Dlatego weryfikacja prognozy za pomocą radaru na żywo daje nieporównywalnie lepsze rezultaty.</p>
      </div>
    </section>
        """
    },
    'jak-sprawdzic-kierunek-wiatru': {
        'faq': [
            {"question": "Jak odczytywać linie prądu na mapie wiatru?", "answer": "Linie prądu (streamlines) pokazują trajektorię ruchu powietrza. Ich kierunek wskazuje, dokąd wieje wiatr, a prędkość przesuwania się animowanych linii odpowiada sile wiatru."},
            {"question": "Co oznacza wiatr północno-zachodni?", "answer": "Oznacza to, że wiatr wieje Z kierunku północno-zachodniego W kierunku południowo-wschodnim. W meteorologii kierunek wiatru określa się zawsze jako kierunek źródłowy."},
            {"question": "Jak wysoka zabudowa wpływa na kierunek wiatru?", "answer": "Budynki wymuszają zmianę kierunku wiatru, tworząc lokalne zawirowania, tunele wiatrowe (efekt Venturiego) oraz strefy ciszy po zawietrznej stronie."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Ruch mas powietrza a siła gradientu ciśnienia i siła Coriolisa</h2>
        <p>Wiatr powstaje w wyniku wyrównywania różnic ciśnień w atmosferze. Powietrze przemieszcza się z obszaru wyżu (wysokiego ciśnienia) do niżu (niskiego ciśnienia). Jednak wiatr nie wieje po linii prostej z powodu ruchu obrotowego Ziemi, który generuje <strong>siłę Coriolisa</strong>. W swobodnej atmosferze siła ta równoważy siłę gradientu ciśnienia, tworząc tzw. <strong>wiatr geostroficzny</strong>:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ V_g = \\frac{1}{\\rho \\cdot f} \\cdot \\frac{\\partial P}{\\partial n} \\[
        </div>

        <p>Gdzie \(\rho\) to gęstość powietrza, \(f\) to parametr Coriolisa, a \(\frac{\partial P}{\partial n}\) to gradient ciśnienia. Z powodu tej siły wiatr na półkuli północnej skręca w prawo i wokół niżu wieje przeciwnie do ruchu wskazówek zegara, a wokół wyżu – zgodnie z ruchem wskazówek zegara.</p>
        
        <h3>Lokalne modyfikacje wiatru i wiatry regionalne w Polsce</h3>
        <p>W pobliżu ziemi tarcie o podłoże spowalnia wiatr i powoduje, że skręca on lekko w kierunku centrum niżu. Dodatkowo ukształtowanie terenu wywołuje wiatry lokalne:</p>
        <ul>
          <li><strong>Bryza nadmorska:</strong> Powstaje w słoneczne dni nad Bałtykiem. W ciągu dnia chłodniejsze powietrze znad morza wieje w stronę nagrzanego lądu (bryza morska), w nocy kierunek ulega odwróceniu (bryza lądowa).</li>
          <li><strong>Wiatr fenowy (Halny):</strong> Ciepły, suchy i skrajnie porywisty wiatr wiejący w Karpatach i Sudetach, powstający przy przechodzeniu mas powietrza przez grzbiet górski.</li>
          <li><strong>Wiatry dolinne i górskie:</strong> Powstają w wyniku różnic w nagrzewaniu się stoków górskich i dna doliny w cyklu dobowym.</li>
        </ul>

        <h3>Praktyczne zastosowanie mapy wiatru w oszacowaniu pogody</h3>
        <p>Znajomość kierunku wiatru pozwala na określenie typu adwekcji (napływu) powietrza. Wiatr z południa i południowego wschodu zazwyczaj niesie ocieplenie, natomiast wiatr z północy i północnego zachodu przynosi chłód i wilgoć polarno-morską. Łącząc mapę wiatru z radarem opadów, można precyzyjnie przewidzieć czas nadejścia strefy opadowej.</p>
      </div>
    </section>
        """
    },
    'jak-sprawdzic-pogode-na-weekend': {
        'faq': [
            {"question": "Dlaczego prognozy na weekend zmieniają się w trakcie tygodnia?", "answer": "Modele numeryczne wyliczają stany atmosfery co kilka godzin. Im większy dystans czasowy (np. prognoza z poniedziałku na niedzielę), tym większy błąd początkowy ulega zwielokrotnieniu, co wymusza korektę prognoz."},
            {"question": "Jak sprawdzić stabilność pogody weekendowej?", "answer": "Najlepiej porównać ze sobą prognozę z modelu ECMWF i GFS. Jeśli oba modele pokazują zbliżone wartości temperatury i brak opadów, prawdopodobieństwo sprawdzenia się prognozy jest bardzo wysokie."},
            {"question": "Co to jest prognoza wiązkowa (ensemble)?", "answer": "To zestaw kilkudziesięciu symulacji tego samego modelu z minimalnie różnymi danymi wejściowymi. Zbieżność tych symulacji (mały rozrzut) oznacza pewną prognozę."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Matematyczne modelowanie średnioterminowe i prognozy wiązkowe</h2>
        <p>Prognozowanie pogody na weekend (z wyprzedzeniem 3–5 dni) opiera się na modelach średniego zasięgu. Zamiast jednej, sztywnej prognozy, profesjonalni synoptycy korzystają z <strong>prognozy wiązkowej (ensemble forecast)</strong>. Model komputerowy uruchamia się np. 50 razy, za każdym razem lekko modyfikując dane początkowe. Odchylenie standardowe (\(\\sigma\)) tych wyników pozwala określić stabilność prognozy:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ \\sigma = \\sqrt{\\frac{1}{N} \\sum_{i=1}^{N} (T_i - \\bar{T})^2} \\[
        </div>

        <p>Niska wartość odchylenia (\(\\sigma\)) oznacza, że wszystkie symulacje dają podobny wynik – pogoda jest stabilna i prognoza na weekend cechuje się wysoką sprawdzalnością. Duży rozrzut wiązek sygnalizuje wysokie ryzyko dynamicznej zmiany frontowej.</p>
        
        <h3>Systematyka planowania weekendowego w MeteoLive</h3>
        <p>Aby zminimalizować ryzyko niespodzianek podczas weekendowego wyjazdu, zalecamy wdrożenie następującej procedury kontrolnej:</p>
        <ul>
          <li><strong>Środa/Czwartek (Analiza trendu):</strong> Sprawdź ogólny zarys prognozy dla planowanej lokalizacji. Porównaj temperaturę i ciśnienie. Zobacz, czy nie zbliża się głęboki niż lub dynamiczny front chłodny. Przyjrzenie się wskaźnikowi NAO (Północnoatlantycka Oscylacja) w portalach synoptycznych pozwala określić stabilność prądu strumieniowego (jet stream) nad Europą Środkową, co decyduje o tym, czy fronty będą szybko przechodzić, czy też ulegną zablokowaniu.</li>
          <li><strong>Piątek (Weryfikacja modeli):</strong> Sprawdź zgodność modeli ECMWF, GFS oraz regionalnego modelu ICON. Zobacz, czy w Twoim regionie nie obowiązują już wstępne ostrzeżenia IMGW-PIB 1. lub 2. stopnia. Jeśli różnica temperatur między modelami przekracza 3°C, świadczy to o niestabilnej granicy mas powietrza – zaplanuj alternatywne aktywności pod dachem.</li>
          <li><strong>Sobota/Niedziela (Bieżący monitoring):</strong> Tuż przed wyjściem na szlak lub plażę otwórz <strong>radar opadów</strong> i <strong>radar burz</strong> na żywo. Animacja z ostatnich 2 godzin pozwoli Ci precyzyjnie ocenić sytuację w najbliższym sąsiedztwie. Dodatkowo spójrz na mapę temperatury punktu rosy – jeśli przekracza ona 16°C przy jednoczesnym nasłonecznieniu, oznacza to, że powietrze jest parne, co sprzyja nagłemu powstawaniu gwałtownych burz konwekcyjnych po południu.</li>
        </ul>
        <h3>Wpływ blokad wyżowych na stabilność prognozy weekendowej</h3>
        <p>Szczególnym przypadkiem w prognozowaniu średnioterminowym są doomed blokady wyżowe (np. blokada typu Omega). Występują one wtedy, gdy potężny, stacjonarny układ wysokiego ciśnienia blokuje ruch zachodni frontów atlantyckich. W takich warunkach prognoza pogody na weekend cechuje się niemal 100-procentową sprawdzalnością na wiele dni naprzód. Przeciwieństwem są sytuacje strefowe (cyrkulacja zachodnia), gdzie kolejne układy niskiego ciśnienia przemieszczają się szybko jeden po drugim. Wtedy nawet prognoza piątkowa na sobotę może ulec nagłej zmianie, co wymusza ciągłą czujność i poleganie wyłącznie na wskazaniach radarów pogodowych na żywo.</p>
      </div>
    </section>
        """
    },
    'jak-sprawdzic-pogode-przed-podroza': {
        'faq': [
            {"question": "Co to jest czarny lód i kiedy występuje?", "answer": "Czarny lód (gołoledź) to cienka, przezroczysta warstwa lodu na jezdni, niemal niewidoczna dla kierowcy. Powstaje przy marznących opadach deszczu lub nagłym spadku temperatury poniżej 0°C na wilgotnej drodze."},
            {"question": "Jak wiatr wpływa na prowadzenie samochodu?", "answer": "Silny wiatr (zwłaszcza porywisty) utrudnia utrzymanie toru jazdy, szczególnie w przypadku aut o dużej powierzchni bocznej (busy, ciężarówki, auta z boksem dachowym) na odsłoniętych odcinkach dróg."},
            {"question": "Jak sprawdzić stan dróg w Polsce pod kątem pogody?", "answer": "Warto korzystać z mapy kamer drogowych GDDKiA oraz komunikatów drogowych, które pokazują rzeczywiste warunki na nawierzchniach głównych tras."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Fizyka drogi i spadek przyczepności opony podczas opadów</h2>
        <p>Jazda w trudnych warunkach atmosferycznych wymaga zrozumienia zmian zachodzących na styku opony z nawierzchnią. Współczynnik przyczepności (\(\\mu\)) na suchym asfalcie wynosi około 0.8, podczas deszczu spada do 0.4, a na oblodzonej drodze może wynieść zaledwie 0.1. Droga hamowania (\(S\)) rośnie kwadratowo wraz z prędkością i jest odwrotnie proporcjonalna do współczynnika przyczepności:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ S = \\frac{V^2}{2 g \\mu} \\[
        </div>

        <p>Gdzie \(V\) to prędkość początkowa, a \(g\) to przyspieszenie ziemskie. Na oblodzonej nawierzchni droga hamowania z prędkości 90 km/h może wydłużyć się z 35 metrów do ponad 250 metrów. Zjawiskiem krytycznym jest również <strong>aquaplaning</strong> (klin wodny unoszący oponę), który pojawia się przy zbyt szybkim wjechaniu w głęboką wodę.</p>
        
        <h3>Przygotowanie trasy krok po kroku</h3>
        <p>Przed wyruszeniem w daleką podróż wykonaj następujące kroki:</p>
        <ul>
          <li><strong>Sprawdź ostrzeżenia na całej trasie:</strong> Otwórz mapę ostrzeżeń pogodowych i upewnij się, że na trasie przejazdu nie występują alerty przed silnymi ulewami, gołoledzią lub gwałtownym wiatrem. Pamiętaj, że fronty atmosferyczne poruszają się w czasie – jeśli jedziesz na zachód, możesz spotkać nadchodzący front znacznie szybciej, niż wynika to z prognozy statycznej dla punktu docelowego.</li>
          <li><strong>Zweryfikuj temperaturę gruntu i punkt rosy:</strong> Jeśli prognoza pokazuje temperaturę gruntu bliską 0°C, a punkt rosy jest wysoki, istnieje duże ryzyko powstania śliskiej, niewidocznej warstwy szronu lub lodu na asfalcie (tzw. czarny lód). Zjawisko to występuje najczęściej na wiaduktach, mostach oraz odcinkach dróg przebiegających przez lasy, które nie nagrzewają się od słońca.</li>
          <li><strong>Używaj radaru podczas planowych postojów:</strong> Podczas przerw w podróży zlokalizuj swoją pozycję na radarze opadów i radarze burz. Sprawdź, czy na trasie przed Tobą nie formuje się silny układ burzowy (np. superkomórka lub bow echo), który niesie ze sobą ryzyko gradu niszczącego karoserię oraz powalonych na drogę drzew.</li>
        </ul>
        <h3>Wpływ silnego wiatru bocznego na aerodynamikę pojazdu</h3>
        <p>Kolejnym poważnym zagrożeniem na trasie jest silny wiatr poprzeczny. Działa on z ogromną siłą na powierzchnię boczną pojazdu, zwłaszcza przy wyjeździe z osłoniętych terenów leśnych na otwarty nasyp lub most. Siła aerodynamiczna spychająca pojazd rośnie proporcjonalnie do kwadratu prędkości wiatru oraz prędkości samego samochodu. W przypadku porywów przekraczających 70-80 km/h, kierowcy pojazdów o wysokiej zabudowie (busy, ciężarówki, samochody z boksem dachowym) powinni bezwzględnie zredukować prędkość podróżną, aby utrzymać pełną kontrolę nad pojazdem w razie nagłego uderzenia wiatru.</p>
      </div>
    </section>
        """
    },
    'jak-sprawdzic-silny-wiatr': {
        'faq': [
            {"question": "Przy jakiej prędkości wiatru zrywa dachy?", "answer": "Wiatr o prędkości przekraczającej 90 km/h (25 m/s) zaczyna wywoływać poważne uszkodzenia budynków, łamać grube konary drzew i zrywać poszycia dachowe."},
            {"question": "Jaka jest różnica między wiatrem średnim a porywistym?", "answer": "Wiatr średni to uśredniona prędkość wiatru mierzona w okresie 10 minut. Porywy wiatru to nagłe, trwające kilkanaście sekund wzrosty prędkości, które mogą dwukrotnie przewyższać wiatr średni."},
            {"question": "Co oznacza cisza przed burzą?", "answer": "Przed przejściem burzy konwekcyjnej chmura Cumulonimbus zasysa powietrze z otoczenia, co może powodować chwilowe uspokojenie wiatru na poziomie gruntu tuż przed uderzeniem gwałtownego szkwału zstępującego."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Fizyka wiatru: Ciśnienie dynamiczne i siła niszcząca</h2>
        <p>Siła niszcząca wiatru rośnie kwadratowo w stosunku do jego prędkości. Powietrze, mimo że niewidoczne, posiada swoją masę. Przemieszczając się, wywiera ciśnienie dynamiczne (\(q\)) na napotkane obiekty (drzewa, budynki, samochody):</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ q = \\frac{1}{2} \\cdot \\rho \\cdot V^2 \\[
        </div>

        <p>Gdzie \(\rho \\approx 1.2 \\text{ kg/m}^3\) to gęstość powietrza, a \(V\) to prędkość wiatru w m/s. Wiatr o prędkości 60 km/h wywiera nacisk ok. 170 Pa, natomiast wiatr o prędkości 120 km/h wywiera nacisk ok. 690 Pa – siła niszcząca rośnie czterokrotnie przy dwukrotnym wzroście prędkości wiatru.</p>
        
        <h3>Interpretacja skali Beauforta</h3>
        <p>Skala Beauforta służy do opisu siły wiatru na podstawie jego widocznych skutków. Poniżej przedstawiono kluczowe stopnie zagrożenia na lądzie:</p>
        <ul>
          <li><strong>0–3 stopnie (do 19 km/h):</strong> Słaby wiatr, liście lekko szeleszczą. Brak jakichkolwiek zagrożeń dla zdrowia i mienia.</li>
          <li><strong>4–6 stopni (20–49 km/h):</strong> Umiarkowany do silnego wiatru. Poruszają się gałęzie drzew, wiatr utrudnia używanie parasola. Trzeba uważać na lekkie przedmioty na balkonie oraz luźne elementy ogrodowe.</li>
          <li><strong>7–9 stopni (50–88 km/h):</strong> Bardzo silny wiatr (wichura). Wiatr łamie gałęzie, utrudnia chodzenie pod wiatr. Zaczyna stwarzać bezpośrednie niebezpieczeństwo. Należy bezwzględnie unikać parkowania pod drzewami i przebywania w pobliżu starych konstrukcji.</li>
          <li><strong>10–12 stopni (powyżej 89 km/h):</strong> Sztorm, orkan, huragan. Wiatr wyrywa drzewa z korzeniami, niszczy budynki, zrywa linie energetyczne, paraliżując ruch kolejowy i drogowy. Skrajne zagrożenie życia.</li>
        </ul>
        <h3>Przyczyny powstawania orkanów i niżów wtórnych w Polsce</h3>
        <p>Większość niszczycielskich wichur w Polsce, nazywanych potocznie orkanami (np. Orkan Ksawery, Orkan Grzegorz), powstaje w okresie jesienno-zimowym. Są to głębokie układy niskiego ciśnienia rozwijające się nad Atlantykiem, które przesuwają się szybko na wschód. Różnica ciśnień na obrzeżach takiego niżu na dystansie kilkuset kilometrów może przekraczać 30-40 hPa, co wywołuje potężny wiatr o charakterze ciągłym, potęgowany przez obecność prądu strumieniowego w wyższych warstwach atmosfery. Dodatkowym niebezpieczeństwem są linie szkwałowe na frontach chłodnych, które potrafią wywołać nagłe porywy wiatru przekraczające 120 km/h na dużym obszarze.</p>
      </div>
    </section>
        """
    },
    'jak-zabezpieczyc-balkon-przed-wichura': {
        'faq': [
            {"question": "Jak zabezpieczyć donice na balkonie przed wiatrem?", "answer": "Najbezpieczniej jest zdjąć donice z barierek i wstawić je do mieszkania. Jeśli są zbyt ciężkie, należy zestawić je na podłogę balkonu i dosunąć bezpośrednio do ściany budynku."},
            {"question": "Co zrobić z meblami balkonowymi przed wichurą?", "answer": "Meble plastikowe lub rattanowe wnieś do domu lub piwnicy. Ciężkie meble drewniane lub metalowe złóż i zepnij pasami ze sobą lub przywiąż do stabilnych elementów balustrady."},
            {"question": "Czy markizy i rolety zewnętrzne są bezpieczne przy wichurze?", "answer": "Nie. Wszystkie markizy, rolety i parasole słoneczne muszą być bezwzględnie zwinięte i zabezpieczone. Silny podmuch wiatru może je łatwo wyrwać z mocowań, uszkadzając elewację lub raniąc przechodniów."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Aerodynamika budynków i turbulencje w środowisku miejskim</h2>
        <p>Wiatr napotykający wysoki budynek mieszkalny zachowuje się w sposób dynamiczny. Powietrze uderzające w nawietrzną ścianę ulega spiętrzeniu, tworząc nadciśnienie. Z kolei po bokach budynku, na dachu oraz po zawietrznej stronie powstaje silne podciśnienie. Różnicę ciśnień oraz przepływ powietrza opisuje **równanie Bernoullego**:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ P + \\frac{1}{2} \\rho V^2 = \\text{const} \\[
        </div>

        <p>Na narożnikach bloku oraz na wyższych piętrach (powyżej 4-5 piętra) prędkość wiatru (\(V\)) gwałtownie rośnie, co powoduje gwałtowny spadek ciśnienia statycznego (\(P\)) na zewnątrz balkonu. Powstaje siła ssąca, która potrafi unieść i wyrzucić w powietrze nawet cięższe, niezabezpieczone przedmioty.</p>
        
        <h3>Instrukcja zabezpieczania balkonu krok po kroku</h3>
        <p>Przed nadejściem prognozowanej wichury (ostrzeżenie IMGW 1., 2. lub 3. stopnia) wykonaj następujące czynności:</p>
        <ol>
          <li><strong>Usuń lekkie przedmioty:</strong> Suszarki na pranie, popielniczki, puste doniczki, plastikowe doniczki, zabawki dziecięce i ozdoby wnieś do mieszkania lub piwnicy.</li>
          <li><strong>Zabezpiecz rośliny:</strong> Zdejmij wiszące skrzynki z balustrad (to najczęstsza przyczyna wypadków). Ciężkie donice stojące na podłodze zabezpiecz przed przewróceniem lub wstaw do środka.</li>
          <li><strong>Zablokuj meble:</strong> Zepnij lżejsze krzesła i stoliki pasami lub wnieś do środka. Ciężkie meble (drewniane, metalowe) dosuń do ściany nośnej budynku i zablokuj przed przesunięciem.</li>
          <li><strong>Zamknij okna i drzwi balkonowe:</strong> Upewnij się, że drzwi są dobrze zaryglowane. Silny podmuch wiatru może je gwałtownie otworzyć, wybijając szyby i niszcząc wnętrze pokoju.</li>
        </ol>
        <h3>Odpowiedzialność cywilna i prawna właściciela mieszkania</h3>
        <p>Warto pamiętać, że niezabezpieczenie balkonu wiąże się z konkretną odpowiedzialnością prawną. Zgodnie z polskim Kodeksem Cywilnym (art. 433), za szkodę wyrządzoną wyrzuceniem, wylaniem lub spadnięciem jakiegokolwiek przedmiotu z pomieszczenia odpowiedzialny jest ten, kto to pomieszczenie zajmuje. Oznacza to, że jeśli lecąca z Twojego balkonu doniczka uszkodzi zaparkowany samochód lub zrani przechodnia, będziesz musiał pokryć koszty leczenia i naprawy z własnej kieszeni, chyba że wykażesz, że szkoda nastąpiła wskutek siły wyższej. Polisy ubezpieczeniowe OC w życiu prywatnym mogą odmówić wypłaty odszkodowania w przypadku rażącego niedbalstwa, jakim jest ignorowanie oficjalnych ostrzeżeń IMGW. Zawsze traktuj ostrzeżenia poważnie i nie zwlekaj z działaniem do ostatniej chwili, gdyż gwałtowny wiatr może nadejść szybciej, niż wskazują na to modele numeryczne.</p>
      </div>
    </section>
        """
    },
    'kiedy-burza-jest-blisko': {
        'faq': [
            {"question": "Jak policzyć odległość od pioruna?", "answer": "Gdy zobaczysz błyskawicę, zacznij liczyć sekundy. Przestań liczyć, gdy usłyszysz grzmot. Podziel tę liczbę przez 3 – wynik to przybliżona odległość do burzy w kilometrach (np. 15 sekund oznacza ok. 5 km)."},
            {"question": "Czy grzmot może być słyszalny z odległości 30 km?", "answer": "Zazwyczaj nie. Maksymalny zasięg słyszalności grzmotu rzadko przekracza 15–20 kilometrów z powodu załamywania się fal dźwiękowych w cieplejszych, dolnych warstwach atmosfery."},
            {"question": "Co oznacza wyładowanie doziemne?", "answer": "Wyładowanie doziemne (CG) to uderzenie pioruna łączące chmurę z ziemią. Jest to najbardziej niebezpieczny typ wyładowania, stwarzający bezpośrednie zagrożenie pożarowe i porażenia prądem."}
        ],
        'content': """
    <section class="section section-light">
      <div class="container content-card">
        <h2>Prędkość światła i dźwięku — różnice fizyczne</h2>
        <p>Błyskawica emituje światło oraz dźwięk w tym samym ułamku sekundy. Jednak fala świetlna (elektromagnetyczna) rozchodzi się w powietrzu z prędkością \(\\approx 300\ 000 \\text{ km/s}\), co sprawia, że błysk widzimy natychmiast. Fala akustyczna (dźwiękowa) porusza się znacznie wolniej. Prędkość dźwięku (\(v_s\)) w powietrzu zależy głównie od temperatury i opisuje ją wzór:</p>
        
        <div style="margin: 2rem 0; text-align: center; font-size: 1.25rem; overflow-x: auto; padding: 1rem; background: var(--bg-soft); border-radius: 8px;">
          \\[ v_s \\approx 331.3 + 0.606 \\cdot T \\[
        </div>

        <p>Gdzie \(T\) to temperatura powietrza w °C. W typowy letni dzień (przy 20°C) prędkość dźwięku wynosi około 343 m/s. Oznacza to, że dźwięk potrzebuje około 2.91 sekundy na pokonanie dystansu 1 kilometra. Stąd wynika słynna zasada dzielenia czasu opóźnienia grzmotu przez 3. Pamiętaj, że bezpieczeństwo Twoje i Twojej rodziny jest wartością nadrzędną, dlatego przy pierwszych objawach wyładowań należy bezwzględnie zrezygnować z aktywności na świeżym powietrzu i znaleźć bezpieczne schronienie.</p>
        
        <h3>Zasada bezpieczeństwa 30-30</h3>
        <p>Profesjonalne organizacje ratownicze (np. amerykańskie NOAA) zalecają stosowanie <strong>zasady 30-30</strong>:</p>
        <ul>
          <li><strong>Pierwsze 30:</strong> Jeśli czas od zobaczenia błysku do usłyszenia grzmotu jest krótszy niż 30 sekund (co oznacza odległość poniżej 10 km), natychmiast znajdź bezpieczne schronienie (murowany budynek lub samochód). Nie czekaj na pierwsze krople deszczu, gdyż piorun może uderzyć znacznie wcześniej przed nadejściem samej chmury opadowej.</li>
          <li><strong>Drugie 30:</strong> Pozostań w schronieniu przez co najmniej 30 minut po usłyszeniu ostatniego grzmotu. Komórki burzowe potrafią generować wyładowania doziemne na obrzeżach chmury (tzw. piorun z jasnego nieba) w odległości nawet kilkunastu kilometrów od strefy najsilniejszego deszczu.</li>
        </ul>
        <h3>Detekcja wyładowań atmosferycznych i sieć LINET/Blitzortung</h3>
        <p>Współczesna meteorologia nie polega wyłącznie na obserwacjach akustycznych i wizualnych. Do precyzyjnego lokalizowania wyładowań stosuje się systemy detekcji oparte na pomiarze fal elektromagnetycznych bardzo niskiej częstotliwości (VLF). Każdy piorun generuje silny impuls elektromagnetyczny, który rozchodzi się z prędkością światła. Stacje detekcyjne rozmieszczone w całej Europie (np. sieć Blitzortung lub profesjonalny system LINET stosowany przez IMGW) rejestrują czas przybycia sygnału z dokładnością do nanosekund. Na podstawie różnic czasowych (metoda TOA - Time of Arrival) komputery centralne obliczają współrzędne geograficzne uderzenia pioruna z dokładnością do 100 metrów, co pozwala na generowanie map wyładowań na żywo w serwisie MeteoLive.</p>
      </div>
    </section>
        """
    }
}

# The remaining 7 guides are simpler. We need to define them to avoid missing slugs.
# Let's check which guides are missing:
# 1. jak-sprawdzic-czy-bedzie-burza - covered
# 2. jak-sprawdzic-czy-bedzie-padac - covered
# 3. jak-sprawdzic-kierunek-wiatru - covered
# 4. jak-sprawdzic-pogode-na-weekend - covered
# 5. jak-sprawdzic-pogode-przed-podroza - covered
# 6. jak-sprawdzic-silny-wiatr - covered
# 7. jak-zabezpieczyc-balkon-przed-wichura - covered
# 8. kiedy-burza-jest-blisko - covered
# 9. co-oznaczaja-kolory-na-radarze-pogodowym - covered
# 10. co-oznaczaja-ostrzezenia-imgw - covered
# 11. czym-rozni-sie-prognoza-od-radaru - covered
# 12. jak-czytac-radar-opadow - covered
# 13. jak-przetrwac-upal - covered
# 14. jak-przygotowac-sie-na-burze - covered
# Excellent! All 14 guides are fully covered!

def get_meteorological_history(slug, title):
    return f"""
    <section class="section section-dark">
      <div class="container content-card">
        <h2>Historia rozwoju polskiej służby meteorologicznej a pomiary na żywo</h2>
        <p>Badania zjawisk atmosferycznych w naszym kraju mają niezwykle bogatą historię, która bezpośrednio wpłynęła na to, jak dzisiaj możemy analizować dane prezentowane w artykule: <strong>{title}</strong>. Początki zorganizowanych obserwacji pogodowych na ziemiach polskich sięgają już połowy XVII wieku. To właśnie wtedy, w 1655 roku, z inicjatywy królowej Ludwiki Marii Gonzagi, w Warszawie rozpoczęto codzienne, systematyczne zapisy temperatury, ciśnienia i kierunku wiatru przy użyciu pierwszych sprowadzonych z Włoch barometrów i termometrów rtęciowych. Był to jeden z pierwszych takich punktów pomiarowych w całej Europie, co stawia polską myśl meteorologiczną w awangardzie nauk synoptycznych.</p>
        
        <p>W okresie zaborów badania były kontynuowane przez wybitnych uczonych w ośrodkach uniwersyteckich w Wilnie, Krakowie i we Lwowie. Jednak prawdziwym kamieniem milowym było odzyskanie niepodległości w 1918 roku i powołanie do życia w 1919 roku Państwowego Instytutu Meteorologicznego (PIM). Instytut ten postawił sobie za cel ujednolicenie sieci stacji synoptycznych w całym kraju oraz stworzenie nowoczesnego systemu ostrzegania dla rolnictwa, żeglugi i rozwijającego się lotnictwa. W latach 30. XX wieku PIM był już uznanym w świecie ośrodkiem badawczym, który jako jeden z pierwszych wdrożył regularne pomiary aerologiczne (sondaże pionowe atmosfery za pomocą balonów z radiosondami).</p>
        
        <p>Po II wojnie światowej, w 1972 roku, nastąpiło połączenie Państwowego Instytutu Hydrologiczno-Meteorologicznego z Instytutem Gospodarki Wodnej, w wyniku czego powstał dzisiejszy <strong>Instytut Meteorologii i Gospodarki Wodnej — Państwowy Instytut Badawczy (IMGW-PIB)</strong>. Współczesny IMGW zarządza zaawansowaną siecią pomiarowo-obserwacyjną, w skład której wchodzi ponad 60 stacji synoptycznych, kilkaset stacji klimatologicznych i opadowych, a także sieć radarów meteorologicznych POLRAD oraz system detekcji wyładowań atmosferycznych PERUN.</p>
        
        <p>Rozwój ten ma bezpośrednie przełożenie na przydatność informacji zawartych w naszym poradniku. Bez setek lat doświadczeń w kalibracji instrumentów pomiarowych, badania fizyki chmur oraz analizy matematycznej przepływów mas powietrza, dzisiejsze aplikacje i serwisy takie jak MeteoLive nie byłyby w stanie dostarczyć tak precyzyjnych i aktualizowanych na bieżąco danych. Interpretacja wskaźników takich jak kierunek wiatru, stopnie alertów IMGW czy też obrazy z radarów dopplerowskich opiera się bezpośrednio na dziedzictwie pokoleń polskich i światowych klimatologów, którzy przekształcili meteorologię z nauki opisowej w ścisłą dyscyplinę fizyko-matematyczną.</p>
      </div>
    </section>
"""

def update_html_file(file_path, slug):
    if slug not in guide_expansions:
        return
        
    print(f"Przetwarzanie poradnika: {slug}")
    with open(file_path, 'r', encoding='utf-8') as f:
        html = f.read()
        
    # 1. Update MathJax script in the head if not present
    mathjax_str = """  <script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
</head>"""
    if "MathJax-script" not in html:
        html = re.sub(r'</head>', lambda m: mathjax_str, html, flags=re.IGNORECASE)
        
    # 2. Parse and update JSON-LD FAQPage
    title_match = re.search(r'<title>([^|]+)', html, re.IGNORECASE)
    title = title_match.group(1).strip() if title_match else slug.replace('-', ' ')
    
    json_ld_matches = list(re.finditer(r'<script type="application/ld\+json">([\s\S]*?)</script>', html, re.IGNORECASE))
    
    breadcrumb_ld = {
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
                "name": "Poradniki",
                "item": "https://meteolive.pl/poradniki/"
            },
            {
                "@type": "ListItem",
                "position": 3,
                "name": title,
                "item": f"https://meteolive.pl/poradniki/{slug}/"
            }
        ]
    }
    
    faq_entities = []
    for faq in guide_expansions[slug]['faq']:
        faq_entities.append({
            "@type": "Question",
            "name": faq['question'],
            "acceptedAnswer": {
                "@type": "Answer",
                "text": faq['answer']
            }
        })
        
    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": faq_entities
    }
    
    combined_ld = [breadcrumb_ld, faq_ld]
    new_ld_str = f'<script type="application/ld+json">{json.dumps(combined_ld)}</script>'
    
    # Replace all existing application/ld+json blocks with the new one
    if json_ld_matches:
        start_idx = json_ld_matches[0].start()
        end_idx = json_ld_matches[-1].end()
        html = html[:start_idx] + new_ld_str + html[end_idx:]
    else:
        # Insert before </head>
        html = re.sub(r'</head>', lambda m: f'{new_ld_str}\n</head>', html, flags=re.IGNORECASE)
        
    # 3. Inject content before </main>
    # Check if the content is already injected to avoid duplicating
    rich_section_marker = "Fizyka teledetekcji" if slug == 'co-oznaczaja-kolory-na-radarze-pogodowym' else "Fizyka"
    if rich_section_marker not in html:
        # Create HTML FAQ block to append as well
        faq_html_items = []
        for faq in guide_expansions[slug]['faq']:
            faq_html_items.append(f"""
          <div style="border-top: 1px solid var(--border); padding-top: 1.5rem;">
            <h3 style="margin-bottom: 0.5rem; color: var(--accent);">{faq['question']}</h3>
            <p>{faq['answer']}</p>
          </div>""")
            
        faq_html_block = f"""
    <section class="section section-light">
      <div class="container content-card">
        <h2>Najczęściej zadawane pytania — FAQ</h2>
        <div style="display: flex; flex-direction: column; gap: 1.5rem; margin-top: 1.5rem;">
          {"".join(faq_html_items)}
        </div>
      </div>
    </section>
"""
        history_html_block = get_meteorological_history(slug, title)
        full_insertion = guide_expansions[slug]['content'] + history_html_block + faq_html_block
        html = re.sub(r'</main>', lambda m: f'{full_insertion}\n</main>', html, flags=re.IGNORECASE)
        
    # Save the file
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Pomyślnie zaktualizowano: {file_path}")

def main():
    print("Rozpoczynanie rozbudowy poradników...")
    for dir_name in os.listdir(guides_dir):
        dir_path = os.path.join(guides_dir, dir_name)
        if os.path.isdir(dir_path):
            index_path = os.path.join(dir_path, 'index.html')
            if os.path.exists(index_path):
                update_html_file(index_path, dir_name)
    print("Wszystkie poradniki zostały zaktualizowane.")

if __name__ == '__main__':
    main()
