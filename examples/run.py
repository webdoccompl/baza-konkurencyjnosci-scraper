"""Uruchamia monitor Bazy Konkurencyjności na Apify i wypisuje nowe zapytania ofertowe.

Użycie:
    pip install apify-client
    export APIFY_TOKEN=twoj_token
    python examples/run.py
"""
import json
import os
from pathlib import Path

from apify_client import ApifyClient

ACTOR_ID = "webdoc/poland-eu-funds-rfq-monitor"


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Ustaw najpierw zmienną środowiskową APIFY_TOKEN.")

    run_input = json.loads((Path(__file__).parent / "input.json").read_text(encoding="utf-8"))
    client = ApifyClient(token)

    run = client.actor(ACTOR_ID).call(run_input=run_input)
    if run is None:
        raise SystemExit("Uruchomienie się nie rozpoczęło.")

    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    print(f"Ogłoszeń: {len(items)}")
    for item in items:
        print(
            item.get("deadlineAt"),
            item.get("buyerName"),
            item.get("title"),
            item.get("url"),
            sep=" | ",
        )


if __name__ == "__main__":
    main()
