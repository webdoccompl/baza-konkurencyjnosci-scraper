// Uruchamia monitor Bazy Konkurencyjności na Apify i wypisuje nowe zapytania ofertowe.
// Użycie:
//   npm install apify-client
//   export APIFY_TOKEN=twoj_token
//   node examples/run.mjs
import { readFile } from 'node:fs/promises';
import { ApifyClient } from 'apify-client';

const ACTOR_ID = 'webdoc/poland-eu-funds-rfq-monitor';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Ustaw najpierw zmienną środowiskową APIFY_TOKEN.');
    process.exit(1);
}

const input = JSON.parse(await readFile(new URL('./input.json', import.meta.url), 'utf8'));
const client = new ApifyClient({ token });

const run = await client.actor(ACTOR_ID).call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

console.log(`Ogłoszeń: ${items.length}`);
for (const item of items) {
    console.log([item.deadlineAt, item.buyerName, item.title, item.url].join(' | '));
}
