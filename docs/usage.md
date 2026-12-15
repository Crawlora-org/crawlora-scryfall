# Scryfall API endpoint reference and client usage

This reference lists all 22 public Scryfall API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/scryfall`, `crawlora-scryfall`, and `crawlora-scryfall` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Scryfall locally; Crawlora is independent from and not endorsed by Scryfall or its owners.

The package tracks the public API contract revision `sha256:4e04ace3c2bbe15d3894ac39a6de1f6b2cf13adb7c1f8a0f64c90722d1820f71` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `scryfall`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `advancedFilters` | `advanced_filters` | `scryfall.advanced_filters` | `GET /scryfall/cards/search/filters` | — | Discover Scryfall Advanced Search controls |
| `autocomplete` | `autocomplete` | `scryfall.autocomplete` | `GET /scryfall/cards/autocomplete` | `q` (query, required), `include_extras` (query, optional), `format` (query, optional; values: `json`), `pretty` (query, optional) | Suggest Scryfall card names |
| `bulk` | `bulk` | `scryfall.bulk` | `GET /scryfall/bulk-data/lookup` | `type` (query, optional; values: `oracle_cards`, `unique_artwork`, `default_cards`, `all_cards`, `rulings`, `art_tags`, `oracle_tags`), `id` (query, optional), `format` (query, optional; values: `json`, `file`), `pretty` (query, optional) | Get Scryfall bulk metadata or a file URL |
| `bulkIndex` | `bulk_index` | `scryfall.bulk_index` | `GET /scryfall/bulk-data` | `pretty` (query, optional) | List Scryfall bulk file metadata |
| `card` | `card` | `scryfall.card` | `GET /scryfall/cards/lookup` | `kind` (query, required; values: `id`, `collector`, `multiverse`, `mtgo`, `arena`, `tcgplayer`, `cardmarket`), `id` (query, optional), `set` (query, optional), `collector_number` (query, optional), `lang` (query, optional; values: `en`, `es`, `fr`, `de`, `it`, `pt`, `ja`, `ko`, `ru`, `zhs`, `zht`, `he`, `la`, `grc`, `ar`, `sa`, `ph`, `qya`, `dw`, `tlh`), `format` (query, optional; values: `json`, `text`, `image`), `face` (query, optional; values: `back`), `version` (query, optional; values: `png`, `small`, `normal`, `large`, `border_crop`, `art_crop`, `thumb`, `grid`, `display`, `crop`, `art`), `pretty` (query, optional) | Get a Scryfall card printing by identifier |
| `catalog` | `catalog` | `scryfall.catalog` | `GET /scryfall/catalog` | `name` (query, required; values: `card-names`, `artist-names`, `word-bank`, `supertypes`, `card-types`, `artifact-types`, `battle-types`, `creature-types`, `enchantment-types`, `land-types`, `planeswalker-types`, `spell-types`, `powers`, `toughnesses`, `loyalties`, `keyword-abilities`, `keyword-actions`, `ability-words`, `flavor-words`, `watermarks`), `pretty` (query, optional) | Get a Scryfall terms catalog |
| `collection` | `collection` | `scryfall.collection` | `POST /scryfall/cards/collection` | `request` (body, required), `pretty` (query, optional) | Resolve a collection of Scryfall card identifiers |
| `filters` | `filters` | `scryfall.filters` | `GET /scryfall/filters` | — | List Scryfall parameter values |
| `manifest` | `manifest` | `scryfall.manifest` | `GET /scryfall/cards/manifest` | `lang` (query, optional; values: `en`, `es`, `fr`, `de`, `it`, `pt`, `ja`, `ko`, `ru`, `zhs`, `zht`, `he`, `la`, `grc`, `ar`, `sa`, `ph`, `qya`, `dw`, `tlh`), `order` (query, optional; values: `released`, `imageupdated`), `page` (query, optional) | Get a Scryfall card manifest page |
| `migration` | `migration` | `scryfall.migration` | `GET /scryfall/migrations/lookup` | `id` (query, required), `pretty` (query, optional) | Get a Scryfall ID migration |
| `migrations` | `migrations` | `scryfall.migrations` | `GET /scryfall/migrations` | `page` (query, optional), `pretty` (query, optional) | List Scryfall ID migrations |
| `named` | `named` | `scryfall.named` | `GET /scryfall/cards/named` | `exact` (query, optional), `fuzzy` (query, optional), `set` (query, optional), `format` (query, optional; values: `json`, `text`, `image`), `face` (query, optional; values: `back`), `version` (query, optional; values: `png`, `small`, `normal`, `large`, `border_crop`, `art_crop`, `thumb`, `grid`, `display`, `crop`, `art`), `pretty` (query, optional) | Find a Scryfall card by name |
| `parseMana` | `parse_mana` | `scryfall.parse_mana` | `GET /scryfall/symbology/parse-mana` | `cost` (query, required), `pretty` (query, optional) | Parse a Magic mana cost |
| `printingTag` | `printing_tag` | `scryfall.printing_tag` | `GET /scryfall/tagger/printing/lookup` | `slug` (query, required) | Get Scryfall Printing tag metadata |
| `random` | `random` | `scryfall.random` | `GET /scryfall/cards/random` | `q` (query, optional), `format` (query, optional; values: `json`, `text`, `image`), `face` (query, optional; values: `back`), `version` (query, optional; values: `png`, `small`, `normal`, `large`, `border_crop`, `art_crop`, `thumb`, `grid`, `display`, `crop`, `art`), `pretty` (query, optional) | Get a random Scryfall card |
| `rulings` | `rulings` | `scryfall.rulings` | `GET /scryfall/cards/rulings` | `kind` (query, required; values: `id`, `collector`, `multiverse`, `mtgo`, `arena`), `id` (query, optional), `set` (query, optional), `collector_number` (query, optional), `pretty` (query, optional) | Get official rulings for a Scryfall card |
| `search` | `search` | `scryfall.search` | `GET /scryfall/cards/search` | `q` (query, required), `unique` (query, optional; values: `cards`, `art`, `prints`), `order` (query, optional; values: `name`, `set`, `released`, `rarity`, `color`, `usd`, `tix`, `eur`, `cmc`, `power`, `toughness`, `edhrec`, `penny`, `artist`, `review`), `dir` (query, optional; values: `auto`, `asc`, `desc`), `include_extras` (query, optional), `include_multilingual` (query, optional), `include_variations` (query, optional), `page` (query, optional), `format` (query, optional; values: `json`, `csv`), `pretty` (query, optional) | Search Scryfall cards |
| `set` | `set` | `scryfall.set` | `GET /scryfall/sets/lookup` | `kind` (query, required; values: `code`, `id`, `tcgplayer`), `id` (query, required), `pretty` (query, optional) | Get a Scryfall set |
| `sets` | `sets` | `scryfall.sets` | `GET /scryfall/sets` | `pretty` (query, optional) | List Scryfall sets |
| `symbology` | `symbology` | `scryfall.symbology` | `GET /scryfall/symbology` | `pretty` (query, optional) | List Scryfall mana and game symbols |
| `taggerFilters` | `tagger_filters` | `scryfall.tagger_filters` | `GET /scryfall/tagger/filters` | — | Discover public Scryfall Tagger kinds and relationship filters |
| `tags` | `tags` | `scryfall.tags` | `GET /scryfall/tags` | `type` (query, required; values: `art_tags`, `oracle_tags`), `id` (query, optional), `slug` (query, optional), `alias` (query, optional), `page` (query, optional), `per_page` (query, optional) | List Scryfall art and Oracle tags |

## Client forms

- JavaScript: import `ScryfallClient` (also exported as `Client`) from `@crawlora-org/scryfall`; use `new ScryfallClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `ScryfallClient` (also exported as `Client`) from `crawlora_scryfall`; use `with ScryfallClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncScryfallClient`, used with `async with` and `await`.
- Rust: add `crawlora-scryfall` with Cargo; import `Client` and the generated operation parameter struct, then call `client.scryfall.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-scryfall/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
