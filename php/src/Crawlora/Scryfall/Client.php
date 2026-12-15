<?php

declare(strict_types=1);

namespace Crawlora\Scryfall;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'scryfall';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 22;
    public const OPERATION_IDS = ["scryfall-advanced-filters", "scryfall-autocomplete", "scryfall-bulk", "scryfall-bulk-index", "scryfall-card", "scryfall-catalog", "scryfall-collection", "scryfall-filters", "scryfall-manifest", "scryfall-migration", "scryfall-migrations", "scryfall-named", "scryfall-parse-mana", "scryfall-printing-tag", "scryfall-random", "scryfall-rulings", "scryfall-search", "scryfall-set", "scryfall-sets", "scryfall-symbology", "scryfall-tagger-filters", "scryfall-tags"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"scryfall-advanced-filters": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-advanced-filters", "method": "GET", "params": [], "path": "/scryfall/cards/search/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "scryfall-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-autocomplete", "method": "GET", "params": [{"description": "Partial card name up to 1,000 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "thal"}, {"description": "Include extra card types such as tokens and emblems", "in": "query", "name": "include_extras", "type": "boolean"}, {"description": "Return JSON", "enum": ["json"], "in": "query", "name": "format", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "include_extras", "type": "boolean"}, {"enum": ["json"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-bulk": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-bulk", "method": "GET", "params": [{"description": "Bulk file type. Supply type or id", "enum": ["oracle_cards", "unique_artwork", "default_cards", "all_cards", "rulings", "art_tags", "oracle_tags"], "in": "query", "name": "type", "type": "string"}, {"description": "Scryfall bulk record UUID. Supply id or type", "in": "query", "name": "id", "type": "string"}, {"description": "Return JSON metadata or the bulk file URL", "enum": ["json", "file"], "in": "query", "name": "format", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/bulk-data/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["oracle_cards", "unique_artwork", "default_cards", "all_cards", "rulings", "art_tags", "oracle_tags"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "id", "type": "string"}, {"enum": ["json", "file"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-bulk-index": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-bulk-index", "method": "GET", "params": [{"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/bulk-data", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-card": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-card", "method": "GET", "params": [{"description": "Card identifier namespace", "enum": ["id", "collector", "multiverse", "mtgo", "arena", "tcgplayer", "cardmarket"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "collector"}, {"description": "ID in the namespace selected by kind", "in": "query", "name": "id", "type": "string"}, {"description": "Set code from the sets index", "in": "query", "name": "set", "type": "string", "x-example": "trc"}, {"description": "Printing collector number as text, including any suffix", "in": "query", "name": "collector_number", "type": "string", "x-example": "499"}, {"description": "Printing language code", "enum": ["en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"], "in": "query", "name": "lang", "type": "string"}, {"description": "Choose JSON, plain text, or a card image URL", "enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"description": "Select the back of a double-faced card for image output. Omission selects the front", "enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"description": "Select an image variant. The default is display", "enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["id", "collector", "multiverse", "mtgo", "arena", "tcgplayer", "cardmarket"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"in": "query", "name": "collector_number", "type": "string"}, {"enum": ["en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-catalog": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-catalog", "method": "GET", "params": [{"description": "Scryfall catalog name", "enum": ["card-names", "artist-names", "word-bank", "supertypes", "card-types", "artifact-types", "battle-types", "creature-types", "enchantment-types", "land-types", "planeswalker-types", "spell-types", "powers", "toughnesses", "loyalties", "keyword-abilities", "keyword-actions", "ability-words", "flavor-words", "watermarks"], "in": "query", "name": "name", "required": true, "type": "string", "x-example": "creature-types"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["card-names", "artist-names", "word-bank", "supertypes", "card-types", "artifact-types", "battle-types", "creature-types", "enchantment-types", "land-types", "planeswalker-types", "spell-types", "powers", "toughnesses", "loyalties", "keyword-abilities", "keyword-actions", "ability-words", "flavor-words", "watermarks"], "in": "query", "name": "name", "required": true, "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-collection": {"bodyParam": "request", "bodyRequired": true, "id": "scryfall-collection", "method": "POST", "params": [{"description": "One to 75 card identifiers", "in": "body", "name": "request", "required": true, "schema": {"$ref": "#/definitions/scryfall.CollectionRequest"}}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-filters": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-filters", "method": "GET", "params": [], "path": "/scryfall/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "scryfall-manifest": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-manifest", "method": "GET", "params": [{"description": "Printing language code", "enum": ["en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"], "in": "query", "name": "lang", "type": "string"}, {"description": "Descending ordering by release or image update", "enum": ["released", "imageupdated"], "in": "query", "name": "order", "type": "string"}, {"description": "Page number starting at 1", "in": "query", "name": "page", "type": "integer"}], "path": "/scryfall/cards/manifest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["released", "imageupdated"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "scryfall-migration": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-migration", "method": "GET", "params": [{"description": "Migration UUID from the migrations list", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "c0793a29-fc56-4af9-b334-ec9b012a9433"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/migrations/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-migrations": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-migrations", "method": "GET", "params": [{"description": "Page number starting at 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/migrations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-named": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-named", "method": "GET", "params": [{"description": "Exact card name", "in": "query", "name": "exact", "type": "string"}, {"description": "Partial or approximate card name", "in": "query", "name": "fuzzy", "type": "string"}, {"description": "Set code from the sets index", "in": "query", "name": "set", "type": "string"}, {"description": "Choose JSON, plain text, or a card image URL", "enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"description": "Select the back of a double-faced card for image output. Omission selects the front", "enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"description": "Select an image variant. The default is display", "enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/named", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "exact", "type": "string"}, {"in": "query", "name": "fuzzy", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-parse-mana": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-parse-mana", "method": "GET", "params": [{"description": "Mana cost in Scryfall notation, such as RUx", "in": "query", "name": "cost", "required": true, "type": "string", "x-example": "{2}{W}{U}"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/symbology/parse-mana", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cost", "required": true, "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-printing-tag": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-printing-tag", "method": "GET", "params": [{"description": "Exact Printing tag slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "frame-eld-adventure"}], "path": "/scryfall/tagger/printing/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "scryfall-random": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-random", "method": "GET", "params": [{"description": "Optional Scryfall search expression up to 1,000 characters", "in": "query", "name": "q", "type": "string"}, {"description": "Choose JSON, plain text, or a card image URL", "enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"description": "Select the back of a double-faced card for image output. Omission selects the front", "enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"description": "Select an image variant. The default is display", "enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/random", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-rulings": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-rulings", "method": "GET", "params": [{"description": "Card identifier namespace for rulings", "enum": ["id", "collector", "multiverse", "mtgo", "arena"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "collector"}, {"description": "ID in the namespace selected by kind", "in": "query", "name": "id", "type": "string"}, {"description": "Set code from the sets index", "in": "query", "name": "set", "type": "string", "x-example": "trc"}, {"description": "Printing collector number as text, including any suffix", "in": "query", "name": "collector_number", "type": "string", "x-example": "499"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/rulings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["id", "collector", "multiverse", "mtgo", "arena"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"in": "query", "name": "collector_number", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-search": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-search", "method": "GET", "params": [{"description": "Scryfall search expression up to 1,000 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "t:dragon r:mythic year>=2025"}, {"description": "Result deduplication mode", "enum": ["cards", "art", "prints"], "in": "query", "name": "unique", "type": "string"}, {"description": "Sort field", "enum": ["name", "set", "released", "rarity", "color", "usd", "tix", "eur", "cmc", "power", "toughness", "edhrec", "penny", "artist", "review"], "in": "query", "name": "order", "type": "string", "x-example": "usd"}, {"description": "Sort direction", "enum": ["auto", "asc", "desc"], "in": "query", "name": "dir", "type": "string"}, {"description": "Include extra card types such as tokens and emblems", "in": "query", "name": "include_extras", "type": "boolean"}, {"description": "Include cards printed in all languages", "in": "query", "name": "include_multilingual", "type": "boolean"}, {"description": "Include rare print variations", "in": "query", "name": "include_variations", "type": "boolean"}, {"description": "Page number starting at 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Return card list JSON or CSV text", "enum": ["json", "csv"], "in": "query", "name": "format", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["cards", "art", "prints"], "in": "query", "name": "unique", "type": "string"}, {"enum": ["name", "set", "released", "rarity", "color", "usd", "tix", "eur", "cmc", "power", "toughness", "edhrec", "penny", "artist", "review"], "in": "query", "name": "order", "type": "string"}, {"enum": ["auto", "asc", "desc"], "in": "query", "name": "dir", "type": "string"}, {"in": "query", "name": "include_extras", "type": "boolean"}, {"in": "query", "name": "include_multilingual", "type": "boolean"}, {"in": "query", "name": "include_variations", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["json", "csv"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-set": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-set", "method": "GET", "params": [{"description": "Set identifier namespace", "enum": ["code", "id", "tcgplayer"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "code"}, {"description": "ID in the selected set namespace", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "trk"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/sets/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["code", "id", "tcgplayer"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-sets": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-sets", "method": "GET", "params": [{"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-symbology": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-symbology", "method": "GET", "params": [{"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/symbology", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-tagger-filters": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-tagger-filters", "method": "GET", "params": [], "path": "/scryfall/tagger/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "scryfall-tags": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-tags", "method": "GET", "params": [{"description": "Tag dataset", "enum": ["art_tags", "oracle_tags"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "oracle_tags"}, {"description": "Exact tag UUID", "in": "query", "name": "id", "type": "string"}, {"description": "Exact tag slug", "in": "query", "name": "slug", "type": "string"}, {"description": "Exact published tag alias", "in": "query", "name": "alias", "type": "string"}, {"description": "One-based page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Tags per page. Defaults to 20", "in": "query", "maximum": 50, "minimum": 1, "name": "per_page", "type": "integer", "x-example": 3}], "path": "/scryfall/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["art_tags", "oracle_tags"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "alias", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-scryfall-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function bulk_index(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-bulk-index", $params, $responseType);
    }
    public function bulk(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-bulk", $params, $responseType);
    }
    public function autocomplete(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-autocomplete", $params, $responseType);
    }
    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-collection", $params, $responseType);
    }
    public function card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-card", $params, $responseType);
    }
    public function manifest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-manifest", $params, $responseType);
    }
    public function named(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-named", $params, $responseType);
    }
    public function random(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-random", $params, $responseType);
    }
    public function rulings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-rulings", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-search", $params, $responseType);
    }
    public function advanced_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-advanced-filters", $params, $responseType);
    }
    public function catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-catalog", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-filters", $params, $responseType);
    }
    public function migrations(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-migrations", $params, $responseType);
    }
    public function migration(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-migration", $params, $responseType);
    }
    public function sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-sets", $params, $responseType);
    }
    public function set(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-set", $params, $responseType);
    }
    public function symbology(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-symbology", $params, $responseType);
    }
    public function parse_mana(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-parse-mana", $params, $responseType);
    }
    public function tagger_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-tagger-filters", $params, $responseType);
    }
    public function printing_tag(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-printing-tag", $params, $responseType);
    }
    public function tags(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("scryfall-tags", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
