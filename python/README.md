# crawlora-scryfall — Scryfall API client for Python

Python client for Crawlora's hosted Scryfall API. It exposes 22 API endpoints covering Magic: The Gathering cards, sets, rulings, bulk data, and batch card lookup. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-python-homepage); the package does not run a browser or scrape
Scryfall locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Scryfall or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-python-pricing)

## Install

```sh
python -m pip install crawlora-scryfall
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_scryfall import ScryfallClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with ScryfallClient(api_key=api_key) as client:
    result_1 = client.named(exact='Lightning Bolt')
    print(result_1)
    result_2 = client.collection(request={'identifiers': [{'name': 'Lightning Bolt'}, {'name': 'Sol Ring'}]})
    print(result_2)
```

The package also exports `Client` as an alias for `ScryfallClient`. Operation
methods are available directly in snake_case and through the `scryfall`
group. The async package client is `AsyncScryfallClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-scryfall/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-scryfall/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_scryfall import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.named(exact='Lightning Bolt')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-scryfall/blob/main/examples/python.py) for a complete usage example.

## Supported Scryfall API endpoints

This package exposes every route below through direct snake_case methods and the `scryfall` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-scryfall/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/scryfall/bulk-data` | `scryfall-bulk-index` | List Scryfall bulk file metadata |
| `GET` | `/scryfall/bulk-data/lookup` | `scryfall-bulk` | Get Scryfall bulk metadata or a file URL |
| `GET` | `/scryfall/cards/autocomplete` | `scryfall-autocomplete` | Suggest Scryfall card names |
| `POST` | `/scryfall/cards/collection` | `scryfall-collection` | Resolve a collection of Scryfall card identifiers |
| `GET` | `/scryfall/cards/lookup` | `scryfall-card` | Get a Scryfall card printing by identifier |
| `GET` | `/scryfall/cards/manifest` | `scryfall-manifest` | Get a Scryfall card manifest page |
| `GET` | `/scryfall/cards/named` | `scryfall-named` | Find a Scryfall card by name |
| `GET` | `/scryfall/cards/random` | `scryfall-random` | Get a random Scryfall card |
| `GET` | `/scryfall/cards/rulings` | `scryfall-rulings` | Get official rulings for a Scryfall card |
| `GET` | `/scryfall/cards/search` | `scryfall-search` | Search Scryfall cards |
| `GET` | `/scryfall/cards/search/filters` | `scryfall-advanced-filters` | Discover Scryfall Advanced Search controls |
| `GET` | `/scryfall/catalog` | `scryfall-catalog` | Get a Scryfall terms catalog |
| `GET` | `/scryfall/filters` | `scryfall-filters` | List Scryfall parameter values |
| `GET` | `/scryfall/migrations` | `scryfall-migrations` | List Scryfall ID migrations |
| `GET` | `/scryfall/migrations/lookup` | `scryfall-migration` | Get a Scryfall ID migration |
| `GET` | `/scryfall/sets` | `scryfall-sets` | List Scryfall sets |
| `GET` | `/scryfall/sets/lookup` | `scryfall-set` | Get a Scryfall set |
| `GET` | `/scryfall/symbology` | `scryfall-symbology` | List Scryfall mana and game symbols |
| `GET` | `/scryfall/symbology/parse-mana` | `scryfall-parse-mana` | Parse a Magic mana cost |
| `GET` | `/scryfall/tagger/filters` | `scryfall-tagger-filters` | Discover public Scryfall Tagger kinds and relationship filters |
| `GET` | `/scryfall/tagger/printing/lookup` | `scryfall-printing-tag` | Get Scryfall Printing tag metadata |
| `GET` | `/scryfall/tags` | `scryfall-tags` | List Scryfall art and Oracle tags |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
