# Scryfall clients for Crawlora

Official Crawlora client packages for the hosted Scryfall API. Access 22 API endpoints covering Magic: The Gathering cards, sets, rulings, bulk data, and batch card lookup from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Scryfall locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Scryfall or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/scryfall`](javascript/README.md)
- Python: [`crawlora-scryfall`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-scryfall`](go.mod)
- Ruby: [`crawlora-scryfall`](ruby/README.md)
- Java: [`net.crawlora:crawlora-scryfall:0.1.0`](java/README.md)
- PHP: [`crawlora/scryfall`](php/README.md)
- Rust: [`crawlora-scryfall`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 22 selected public Scryfall API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
