package net.crawlora.scryfall;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Scryfall endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 22;
    public static final List<String> OPERATION_IDS = List.of(
            "scryfall-advanced-filters",
            "scryfall-autocomplete",
            "scryfall-bulk",
            "scryfall-bulk-index",
            "scryfall-card",
            "scryfall-catalog",
            "scryfall-collection",
            "scryfall-filters",
            "scryfall-manifest",
            "scryfall-migration",
            "scryfall-migrations",
            "scryfall-named",
            "scryfall-parse-mana",
            "scryfall-printing-tag",
            "scryfall-random",
            "scryfall-rulings",
            "scryfall-search",
            "scryfall-set",
            "scryfall-sets",
            "scryfall-symbology",
            "scryfall-tagger-filters",
            "scryfall-tags"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("scryfall-bulk-index", new Operation("scryfall-bulk-index", "GET", "/scryfall/bulk-data", Map.ofEntries(Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-bulk", new Operation("scryfall-bulk", "GET", "/scryfall/bulk-data/lookup", Map.ofEntries(Map.entry("type", new Param("type", "query", false, "string", List.of("oracle_cards", "unique_artwork", "default_cards", "all_cards", "rulings", "art_tags", "oracle_tags"), "csv")), Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of("json", "file"), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-autocomplete", new Operation("scryfall-autocomplete", "GET", "/scryfall/cards/autocomplete", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("include_extras", new Param("include_extras", "query", false, "boolean", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of("json"), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-collection", new Operation("scryfall-collection", "POST", "/scryfall/cards/collection", Map.ofEntries(Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json"), "request"));
        operations.put("scryfall-card", new Operation("scryfall-card", "GET", "/scryfall/cards/lookup", Map.ofEntries(Map.entry("kind", new Param("kind", "query", true, "string", List.of("id", "collector", "multiverse", "mtgo", "arena", "tcgplayer", "cardmarket"), "csv")), Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("set", new Param("set", "query", false, "string", List.of(), "csv")), Map.entry("collector_number", new Param("collector_number", "query", false, "string", List.of(), "csv")), Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of("json", "text", "image"), "csv")), Map.entry("face", new Param("face", "query", false, "string", List.of("back"), "csv")), Map.entry("version", new Param("version", "query", false, "string", List.of("png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-manifest", new Operation("scryfall-manifest", "GET", "/scryfall/cards/manifest", Map.ofEntries(Map.entry("lang", new Param("lang", "query", false, "string", List.of("en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("released", "imageupdated"), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-named", new Operation("scryfall-named", "GET", "/scryfall/cards/named", Map.ofEntries(Map.entry("exact", new Param("exact", "query", false, "string", List.of(), "csv")), Map.entry("fuzzy", new Param("fuzzy", "query", false, "string", List.of(), "csv")), Map.entry("set", new Param("set", "query", false, "string", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of("json", "text", "image"), "csv")), Map.entry("face", new Param("face", "query", false, "string", List.of("back"), "csv")), Map.entry("version", new Param("version", "query", false, "string", List.of("png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-random", new Operation("scryfall-random", "GET", "/scryfall/cards/random", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of("json", "text", "image"), "csv")), Map.entry("face", new Param("face", "query", false, "string", List.of("back"), "csv")), Map.entry("version", new Param("version", "query", false, "string", List.of("png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-rulings", new Operation("scryfall-rulings", "GET", "/scryfall/cards/rulings", Map.ofEntries(Map.entry("kind", new Param("kind", "query", true, "string", List.of("id", "collector", "multiverse", "mtgo", "arena"), "csv")), Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("set", new Param("set", "query", false, "string", List.of(), "csv")), Map.entry("collector_number", new Param("collector_number", "query", false, "string", List.of(), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-search", new Operation("scryfall-search", "GET", "/scryfall/cards/search", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("unique", new Param("unique", "query", false, "string", List.of("cards", "art", "prints"), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("name", "set", "released", "rarity", "color", "usd", "tix", "eur", "cmc", "power", "toughness", "edhrec", "penny", "artist", "review"), "csv")), Map.entry("dir", new Param("dir", "query", false, "string", List.of("auto", "asc", "desc"), "csv")), Map.entry("include_extras", new Param("include_extras", "query", false, "boolean", List.of(), "csv")), Map.entry("include_multilingual", new Param("include_multilingual", "query", false, "boolean", List.of(), "csv")), Map.entry("include_variations", new Param("include_variations", "query", false, "boolean", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("format", new Param("format", "query", false, "string", List.of("json", "csv"), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-advanced-filters", new Operation("scryfall-advanced-filters", "GET", "/scryfall/cards/search/filters", Map.of(), List.of("application/json")));
        operations.put("scryfall-catalog", new Operation("scryfall-catalog", "GET", "/scryfall/catalog", Map.ofEntries(Map.entry("name", new Param("name", "query", true, "string", List.of("card-names", "artist-names", "word-bank", "supertypes", "card-types", "artifact-types", "battle-types", "creature-types", "enchantment-types", "land-types", "planeswalker-types", "spell-types", "powers", "toughnesses", "loyalties", "keyword-abilities", "keyword-actions", "ability-words", "flavor-words", "watermarks"), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-filters", new Operation("scryfall-filters", "GET", "/scryfall/filters", Map.of(), List.of("application/json")));
        operations.put("scryfall-migrations", new Operation("scryfall-migrations", "GET", "/scryfall/migrations", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-migration", new Operation("scryfall-migration", "GET", "/scryfall/migrations/lookup", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-sets", new Operation("scryfall-sets", "GET", "/scryfall/sets", Map.ofEntries(Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-set", new Operation("scryfall-set", "GET", "/scryfall/sets/lookup", Map.ofEntries(Map.entry("kind", new Param("kind", "query", true, "string", List.of("code", "id", "tcgplayer"), "csv")), Map.entry("id", new Param("id", "query", true, "string", List.of(), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-symbology", new Operation("scryfall-symbology", "GET", "/scryfall/symbology", Map.ofEntries(Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-parse-mana", new Operation("scryfall-parse-mana", "GET", "/scryfall/symbology/parse-mana", Map.ofEntries(Map.entry("cost", new Param("cost", "query", true, "string", List.of(), "csv")), Map.entry("pretty", new Param("pretty", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-tagger-filters", new Operation("scryfall-tagger-filters", "GET", "/scryfall/tagger/filters", Map.of(), List.of("application/json")));
        operations.put("scryfall-printing-tag", new Operation("scryfall-printing-tag", "GET", "/scryfall/tagger/printing/lookup", Map.ofEntries(Map.entry("slug", new Param("slug", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("scryfall-tags", new Operation("scryfall-tags", "GET", "/scryfall/tags", Map.ofEntries(Map.entry("type", new Param("type", "query", true, "string", List.of("art_tags", "oracle_tags"), "csv")), Map.entry("id", new Param("id", "query", false, "string", List.of(), "csv")), Map.entry("slug", new Param("slug", "query", false, "string", List.of(), "csv")), Map.entry("alias", new Param("alias", "query", false, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("per_page", new Param("per_page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Scryfall operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object bulkIndex(Map<String, ?> params) { return request("scryfall-bulk-index", params); }
    public Object bulk(Map<String, ?> params) { return request("scryfall-bulk", params); }
    public Object autocomplete(Map<String, ?> params) { return request("scryfall-autocomplete", params); }
    public Object collection(Map<String, ?> params) { return request("scryfall-collection", params); }
    public Object card(Map<String, ?> params) { return request("scryfall-card", params); }
    public Object manifest(Map<String, ?> params) { return request("scryfall-manifest", params); }
    public Object named(Map<String, ?> params) { return request("scryfall-named", params); }
    public Object random(Map<String, ?> params) { return request("scryfall-random", params); }
    public Object rulings(Map<String, ?> params) { return request("scryfall-rulings", params); }
    public Object search(Map<String, ?> params) { return request("scryfall-search", params); }
    public Object advancedFilters(Map<String, ?> params) { return request("scryfall-advanced-filters", params); }
    public Object catalog(Map<String, ?> params) { return request("scryfall-catalog", params); }
    public Object filters(Map<String, ?> params) { return request("scryfall-filters", params); }
    public Object migrations(Map<String, ?> params) { return request("scryfall-migrations", params); }
    public Object migration(Map<String, ?> params) { return request("scryfall-migration", params); }
    public Object sets(Map<String, ?> params) { return request("scryfall-sets", params); }
    public Object set(Map<String, ?> params) { return request("scryfall-set", params); }
    public Object symbology(Map<String, ?> params) { return request("scryfall-symbology", params); }
    public Object parseMana(Map<String, ?> params) { return request("scryfall-parse-mana", params); }
    public Object taggerFilters(Map<String, ?> params) { return request("scryfall-tagger-filters", params); }
    public Object printingTag(Map<String, ?> params) { return request("scryfall-printing-tag", params); }
    public Object tags(Map<String, ?> params) { return request("scryfall-tags", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
