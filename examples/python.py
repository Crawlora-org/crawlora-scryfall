import os

from crawlora_scryfall import ScryfallClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ScryfallClient(api_key=api_key) as client:
    named = client.named(exact='Lightning Bolt')
    print('named', named)
    collection = client.collection(request={'identifiers': [{'name': 'Lightning Bolt'}, {'name': 'Sol Ring'}]})
    print('collection', collection)
