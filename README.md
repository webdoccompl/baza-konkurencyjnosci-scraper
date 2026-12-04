# Baza Konkurencyjności Scraper – zapytania ofertowe z projektów UE (Poland EU-funds RFQs)

Codzienne powiadomienia o **nowych zapytaniach ofertowych z Bazy Konkurencyjności** dopasowanych do Twojej branży: słowa kluczowe, kody CPV, województwo, minimalna wartość. Wynik w Excelu, CSV, Google Sheets, na Slacku albo mailem.

**▶ Uruchom w chmurze, bez instalacji: [Baza Konkurencyjności – monitor zapytań ofertowych na Apify](https://apify.com/webdoc/poland-eu-funds-rfq-monitor)**

W tym repozytorium są gotowe przykłady (Python, Node.js, cURL) do wywołania narzędzia z własnego kodu, arkusza albo crona.

> 🇬🇧 **In English:** scraper and daily monitor for requests for quotation (RFQs) published by EU-funded projects in Poland in Baza Konkurencyjności. English description below.

## Dla kogo

Baza Konkurencyjności nie wysyła powiadomień o nowych ogłoszeniach z Twojej branży. Jeśli sprzedajesz firmom realizującym projekty unijne (szkolenia, budowa, maszyny, IT, marketing, doradztwo), ktoś musi codziennie przeglądać portal albo zlecenia przechodzą obok. To narzędzie robi ten przegląd za Ciebie i zwraca tylko nowe, otwarte ogłoszenia.

## Co dostajesz

| Pole | Przykład |
|---|---|
| `title`, `url` | tytuł i link do ogłoszenia |
| `publishedAt`, `deadlineAt` | data publikacji i **termin składania ofert** |
| `buyerName`, `buyerNip`, `buyerCity` | zamawiający: nazwa, NIP, miasto |
| `voivodeships`, `cpvCodes`, `category` | miejsce realizacji, kody CPV, rodzaj zamówienia |
| `estimatedValuePln` | wartość szacunkowa (gdy zamawiający ją podał) |
| `euProject`, `attachmentUrls` | projekt UE i załączniki (opcja *Include full details*) |

Bez danych osobowych: osoby kontaktowe, telefony i e-maile są pomijane.

## Jak zacząć

1. Otwórz [monitor Bazy Konkurencyjności](https://apify.com/webdoc/poland-eu-funds-rfq-monitor).
2. Wpisz słowa kluczowe (wielkość liter i polskie znaki nie mają znaczenia), ewentualnie prefiksy CPV i województwa.
3. Włącz **Only new since last run** i dodaj harmonogram (**Schedule**) codziennie rano. Każde kolejne uruchomienie zwróci tylko nowe ogłoszenia.

Gotowe ustawienia dla branż: [szkolenia](https://apify.com/webdoc/poland-eu-funds-rfq-monitor/examples/zapytania-ofertowe-szkolenia-baza-konkurencyjnosci), [roboty budowlane](https://apify.com/webdoc/poland-eu-funds-rfq-monitor/examples/zapytania-ofertowe-budowlane-baza-konkurencyjnosci), [marketing](https://apify.com/webdoc/poland-eu-funds-rfq-monitor/examples/zapytania-ofertowe-marketing-baza-konkurencyjnosci), [maszyny i urządzenia](https://apify.com/webdoc/poland-eu-funds-rfq-monitor/examples/zapytania-ofertowe-maszyny-baza-konkurencyjnosci), [IT i oprogramowanie](https://apify.com/webdoc/poland-eu-funds-rfq-monitor/examples/it-software-rfqs-from-eu-funded-projects).

### Z kodu (token API: [Apify Console → Integrations](https://console.apify.com/settings/integrations))

Python:

```bash
pip install apify-client
export APIFY_TOKEN=twoj_token
python examples/run.py
```

Node.js:

```bash
npm install apify-client
export APIFY_TOKEN=twoj_token
node examples/run.mjs
```

cURL:

```bash
curl -X POST "https://api.apify.com/v2/acts/webdoc~poland-eu-funds-rfq-monitor/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d @examples/input.json
```

## Parametry

| Pole | Typ | Opis |
|---|---|---|
| `keywords` | array | Słowa kluczowe w tytule i opisie |
| `cpvPrefixes` | array | Prefiksy kodów CPV, np. `45` (budowa), `72` (IT), `80` (szkolenia) |
| `voivodeships` | array | Województwa miejsca realizacji, np. `mazowieckie`; puste = cała Polska |
| `publishedWithinDays` | integer | Ogłoszenia z ostatnich N dni (domyślnie 7) |
| `onlyOpen` | boolean | Tylko ogłoszenia z otwartym terminem składania ofert |
| `onlyNew` | boolean | Tylko nowe od poprzedniego uruchomienia (monitoring) |
| `minEstimatedValuePln` | integer | Minimalna wartość szacunkowa w PLN |
| `includeDetails` | boolean | Pełne szczegóły: opis, projekt UE, załączniki |
| `maxItems` | integer | Maksymalna liczba wyników (domyślnie 100) |

Filtry działają łącznie (AND): słowa kluczowe i CPV naraz zawężają wynik. Przykład: [`examples/input.json`](examples/input.json).

## Cena

**5 USD za 1000 ogłoszeń** na darmowym planie Apify, taniej na płatnych planach (do 3,50 USD). Codzienny monitoring jednej branży to zwykle kilka nowych ogłoszeń dziennie, czyli 1–2 USD miesięcznie. Darmowy plan Apify (5 USD kredytu miesięcznie) pokrywa ok. 1000 ogłoszeń.

## 🇬🇧 English

**Poland Tenders & RFQ Scraper for Baza Konkurencyjności.** Every Polish company that spends EU funds above the competitiveness threshold must publish its purchase in Baza Konkurencyjności. This tool returns new, open requests for quotation that match your keywords, CPV codes, voivodeships and minimum value, with buyer name, NIP, deadline, CPV codes and estimated value. Schedule it daily with *Only new since last run* and get only fresh notices. Use it for B2B lead generation, bid monitoring and market research.

**[Run the Baza Konkurencyjności scraper →](https://apify.com/webdoc/poland-eu-funds-rfq-monitor)**

## Inne narzędzia WebDoc

- [Otodom scraper](https://github.com/webdoccompl/otodom-scraper): nowe ogłoszenia i spadki cen mieszkań na Otodom z ceną za m² na tle mediany.

## Zastrzeżenie

Projekt nie jest powiązany z Ministerstwem Funduszy i Polityki Regionalnej ani operatorem Bazy Konkurencyjności. Korzystaj z danych zgodnie z prawem, w tym z RODO.

## Licencja

Przykłady w tym repozytorium: MIT.
