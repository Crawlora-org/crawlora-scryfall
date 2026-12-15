require "json"
require "net/http"
require "uri"

module Crawlora
  module Scryfall
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"scryfall-advanced-filters": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-advanced-filters", "method": "GET", "params": [], "path": "/scryfall/cards/search/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "scryfall-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-autocomplete", "method": "GET", "params": [{"description": "Partial card name up to 1,000 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "thal"}, {"description": "Include extra card types such as tokens and emblems", "in": "query", "name": "include_extras", "type": "boolean"}, {"description": "Return JSON", "enum": ["json"], "in": "query", "name": "format", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "include_extras", "type": "boolean"}, {"enum": ["json"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-bulk": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-bulk", "method": "GET", "params": [{"description": "Bulk file type. Supply type or id", "enum": ["oracle_cards", "unique_artwork", "default_cards", "all_cards", "rulings", "art_tags", "oracle_tags"], "in": "query", "name": "type", "type": "string"}, {"description": "Scryfall bulk record UUID. Supply id or type", "in": "query", "name": "id", "type": "string"}, {"description": "Return JSON metadata or the bulk file URL", "enum": ["json", "file"], "in": "query", "name": "format", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/bulk-data/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["oracle_cards", "unique_artwork", "default_cards", "all_cards", "rulings", "art_tags", "oracle_tags"], "in": "query", "name": "type", "type": "string"}, {"in": "query", "name": "id", "type": "string"}, {"enum": ["json", "file"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-bulk-index": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-bulk-index", "method": "GET", "params": [{"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/bulk-data", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-card": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-card", "method": "GET", "params": [{"description": "Card identifier namespace", "enum": ["id", "collector", "multiverse", "mtgo", "arena", "tcgplayer", "cardmarket"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "collector"}, {"description": "ID in the namespace selected by kind", "in": "query", "name": "id", "type": "string"}, {"description": "Set code from the sets index", "in": "query", "name": "set", "type": "string", "x-example": "trc"}, {"description": "Printing collector number as text, including any suffix", "in": "query", "name": "collector_number", "type": "string", "x-example": "499"}, {"description": "Printing language code", "enum": ["en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"], "in": "query", "name": "lang", "type": "string"}, {"description": "Choose JSON, plain text, or a card image URL", "enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"description": "Select the back of a double-faced card for image output. Omission selects the front", "enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"description": "Select an image variant. The default is display", "enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["id", "collector", "multiverse", "mtgo", "arena", "tcgplayer", "cardmarket"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"in": "query", "name": "collector_number", "type": "string"}, {"enum": ["en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-catalog": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-catalog", "method": "GET", "params": [{"description": "Scryfall catalog name", "enum": ["card-names", "artist-names", "word-bank", "supertypes", "card-types", "artifact-types", "battle-types", "creature-types", "enchantment-types", "land-types", "planeswalker-types", "spell-types", "powers", "toughnesses", "loyalties", "keyword-abilities", "keyword-actions", "ability-words", "flavor-words", "watermarks"], "in": "query", "name": "name", "required": true, "type": "string", "x-example": "creature-types"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["card-names", "artist-names", "word-bank", "supertypes", "card-types", "artifact-types", "battle-types", "creature-types", "enchantment-types", "land-types", "planeswalker-types", "spell-types", "powers", "toughnesses", "loyalties", "keyword-abilities", "keyword-actions", "ability-words", "flavor-words", "watermarks"], "in": "query", "name": "name", "required": true, "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-collection": {"bodyParam": "request", "bodyRequired": true, "id": "scryfall-collection", "method": "POST", "params": [{"description": "One to 75 card identifiers", "in": "body", "name": "request", "required": true, "schema": {"$ref": "#/definitions/scryfall.CollectionRequest"}}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-filters": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-filters", "method": "GET", "params": [], "path": "/scryfall/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "scryfall-manifest": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-manifest", "method": "GET", "params": [{"description": "Printing language code", "enum": ["en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"], "in": "query", "name": "lang", "type": "string"}, {"description": "Descending ordering by release or image update", "enum": ["released", "imageupdated"], "in": "query", "name": "order", "type": "string"}, {"description": "Page number starting at 1", "in": "query", "name": "page", "type": "integer"}], "path": "/scryfall/cards/manifest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["en", "es", "fr", "de", "it", "pt", "ja", "ko", "ru", "zhs", "zht", "he", "la", "grc", "ar", "sa", "ph", "qya", "dw", "tlh"], "in": "query", "name": "lang", "type": "string"}, {"enum": ["released", "imageupdated"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "scryfall-migration": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-migration", "method": "GET", "params": [{"description": "Migration UUID from the migrations list", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "c0793a29-fc56-4af9-b334-ec9b012a9433"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/migrations/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-migrations": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-migrations", "method": "GET", "params": [{"description": "Page number starting at 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/migrations", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-named": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-named", "method": "GET", "params": [{"description": "Exact card name", "in": "query", "name": "exact", "type": "string"}, {"description": "Partial or approximate card name", "in": "query", "name": "fuzzy", "type": "string"}, {"description": "Set code from the sets index", "in": "query", "name": "set", "type": "string"}, {"description": "Choose JSON, plain text, or a card image URL", "enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"description": "Select the back of a double-faced card for image output. Omission selects the front", "enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"description": "Select an image variant. The default is display", "enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/named", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "exact", "type": "string"}, {"in": "query", "name": "fuzzy", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-parse-mana": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-parse-mana", "method": "GET", "params": [{"description": "Mana cost in Scryfall notation, such as RUx", "in": "query", "name": "cost", "required": true, "type": "string", "x-example": "{2}{W}{U}"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/symbology/parse-mana", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cost", "required": true, "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-printing-tag": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-printing-tag", "method": "GET", "params": [{"description": "Exact Printing tag slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "frame-eld-adventure"}], "path": "/scryfall/tagger/printing/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "scryfall-random": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-random", "method": "GET", "params": [{"description": "Optional Scryfall search expression up to 1,000 characters", "in": "query", "name": "q", "type": "string"}, {"description": "Choose JSON, plain text, or a card image URL", "enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"description": "Select the back of a double-faced card for image output. Omission selects the front", "enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"description": "Select an image variant. The default is display", "enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/random", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"enum": ["json", "text", "image"], "in": "query", "name": "format", "type": "string"}, {"enum": ["back"], "in": "query", "name": "face", "type": "string"}, {"enum": ["png", "small", "normal", "large", "border_crop", "art_crop", "thumb", "grid", "display", "crop", "art"], "in": "query", "name": "version", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-rulings": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-rulings", "method": "GET", "params": [{"description": "Card identifier namespace for rulings", "enum": ["id", "collector", "multiverse", "mtgo", "arena"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "collector"}, {"description": "ID in the namespace selected by kind", "in": "query", "name": "id", "type": "string"}, {"description": "Set code from the sets index", "in": "query", "name": "set", "type": "string", "x-example": "trc"}, {"description": "Printing collector number as text, including any suffix", "in": "query", "name": "collector_number", "type": "string", "x-example": "499"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/rulings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["id", "collector", "multiverse", "mtgo", "arena"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "set", "type": "string"}, {"in": "query", "name": "collector_number", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-search": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-search", "method": "GET", "params": [{"description": "Scryfall search expression up to 1,000 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "t:dragon r:mythic year>=2025"}, {"description": "Result deduplication mode", "enum": ["cards", "art", "prints"], "in": "query", "name": "unique", "type": "string"}, {"description": "Sort field", "enum": ["name", "set", "released", "rarity", "color", "usd", "tix", "eur", "cmc", "power", "toughness", "edhrec", "penny", "artist", "review"], "in": "query", "name": "order", "type": "string", "x-example": "usd"}, {"description": "Sort direction", "enum": ["auto", "asc", "desc"], "in": "query", "name": "dir", "type": "string"}, {"description": "Include extra card types such as tokens and emblems", "in": "query", "name": "include_extras", "type": "boolean"}, {"description": "Include cards printed in all languages", "in": "query", "name": "include_multilingual", "type": "boolean"}, {"description": "Include rare print variations", "in": "query", "name": "include_variations", "type": "boolean"}, {"description": "Page number starting at 1", "in": "query", "name": "page", "type": "integer"}, {"description": "Return card list JSON or CSV text", "enum": ["json", "csv"], "in": "query", "name": "format", "type": "string"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/cards/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"enum": ["cards", "art", "prints"], "in": "query", "name": "unique", "type": "string"}, {"enum": ["name", "set", "released", "rarity", "color", "usd", "tix", "eur", "cmc", "power", "toughness", "edhrec", "penny", "artist", "review"], "in": "query", "name": "order", "type": "string"}, {"enum": ["auto", "asc", "desc"], "in": "query", "name": "dir", "type": "string"}, {"in": "query", "name": "include_extras", "type": "boolean"}, {"in": "query", "name": "include_multilingual", "type": "boolean"}, {"in": "query", "name": "include_variations", "type": "boolean"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["json", "csv"], "in": "query", "name": "format", "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-set": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-set", "method": "GET", "params": [{"description": "Set identifier namespace", "enum": ["code", "id", "tcgplayer"], "in": "query", "name": "kind", "required": true, "type": "string", "x-example": "code"}, {"description": "ID in the selected set namespace", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "trk"}, {"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/sets/lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["code", "id", "tcgplayer"], "in": "query", "name": "kind", "required": true, "type": "string"}, {"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-sets": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-sets", "method": "GET", "params": [{"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-symbology": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-symbology", "method": "GET", "params": [{"description": "Indent the JSON response", "in": "query", "name": "pretty", "type": "boolean"}], "path": "/scryfall/symbology", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "pretty", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "scryfall-tagger-filters": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-tagger-filters", "method": "GET", "params": [], "path": "/scryfall/tagger/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "scryfall-tags": {"bodyParam": null, "bodyRequired": false, "id": "scryfall-tags", "method": "GET", "params": [{"description": "Tag dataset", "enum": ["art_tags", "oracle_tags"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "oracle_tags"}, {"description": "Exact tag UUID", "in": "query", "name": "id", "type": "string"}, {"description": "Exact tag slug", "in": "query", "name": "slug", "type": "string"}, {"description": "Exact published tag alias", "in": "query", "name": "alias", "type": "string"}, {"description": "One-based page number", "in": "query", "minimum": 1, "name": "page", "type": "integer"}, {"description": "Tags per page. Defaults to 20", "in": "query", "maximum": 50, "minimum": 1, "name": "per_page", "type": "integer", "x-example": 3}], "path": "/scryfall/tags", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["art_tags", "oracle_tags"], "in": "query", "name": "type", "required": true, "type": "string"}, {"in": "query", "name": "id", "type": "string"}, {"in": "query", "name": "slug", "type": "string"}, {"in": "query", "name": "alias", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "per_page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["scryfall-advanced-filters", "scryfall-autocomplete", "scryfall-bulk", "scryfall-bulk-index", "scryfall-card", "scryfall-catalog", "scryfall-collection", "scryfall-filters", "scryfall-manifest", "scryfall-migration", "scryfall-migrations", "scryfall-named", "scryfall-parse-mana", "scryfall-printing-tag", "scryfall-random", "scryfall-rulings", "scryfall-search", "scryfall-set", "scryfall-sets", "scryfall-symbology", "scryfall-tagger-filters", "scryfall-tags"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-scryfall-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('bulk_index') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-bulk-index', params, response_type: response_type)
      end
      define_method('bulk') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-bulk', params, response_type: response_type)
      end
      define_method('autocomplete') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-autocomplete', params, response_type: response_type)
      end
      define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-collection', params, response_type: response_type)
      end
      define_method('card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-card', params, response_type: response_type)
      end
      define_method('manifest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-manifest', params, response_type: response_type)
      end
      define_method('named') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-named', params, response_type: response_type)
      end
      define_method('random') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-random', params, response_type: response_type)
      end
      define_method('rulings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-rulings', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-search', params, response_type: response_type)
      end
      define_method('advanced_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-advanced-filters', params, response_type: response_type)
      end
      define_method('catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-catalog', params, response_type: response_type)
      end
      define_method('filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-filters', params, response_type: response_type)
      end
      define_method('migrations') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-migrations', params, response_type: response_type)
      end
      define_method('migration') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-migration', params, response_type: response_type)
      end
      define_method('sets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-sets', params, response_type: response_type)
      end
      define_method('set') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-set', params, response_type: response_type)
      end
      define_method('symbology') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-symbology', params, response_type: response_type)
      end
      define_method('parse_mana') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-parse-mana', params, response_type: response_type)
      end
      define_method('tagger_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-tagger-filters', params, response_type: response_type)
      end
      define_method('printing_tag') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-printing-tag', params, response_type: response_type)
      end
      define_method('tags') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('scryfall-tags', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
