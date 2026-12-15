# Crawlora Scryfall API client for Java

The official Java client for Crawlora's hosted Scryfall API. It exposes 22 endpoints covering Magic: The Gathering cards, sets, rulings, bulk data, and batch card lookup. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-scryfall</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-java-console) to get an API key.

```java
import net.crawlora.scryfall.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.named(Map.ofEntries(Map.entry("exact", "Lightning Bolt")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Scryfall API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-scryfall/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-scryfall)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=scryfall-java-api-docs)
