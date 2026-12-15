# Crawlora Scryfall API client for Ruby (`crawlora-scryfall`)

This Ruby gem calls Crawlora's hosted Scryfall API at `https://api.crawlora.net/api/v1`. It exposes 22 endpoints covering Magic: The Gathering cards, sets, rulings, bulk data, and batch card lookup; it does not call or scrape Scryfall directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-pricing)

## Install

```ruby
gem "crawlora-scryfall"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/scryfall"

client = Crawlora::Scryfall::Client.new
result = client.request("scryfall-named", JSON.parse("{\"exact\": \"Lightning Bolt\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 22 API operations.

```ruby
client = Crawlora::Scryfall::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Scryfall API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-scryfall/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-scryfall) for account setup, the API operation reference, and release history.
