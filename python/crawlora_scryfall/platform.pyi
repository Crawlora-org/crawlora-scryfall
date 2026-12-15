from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelScryfallTagPage = TypedDict('ModelScryfallTagPage', {
    'next_page': NotRequired[int],
    'page': NotRequired[int],
    'tags': NotRequired[list[dict[str, Any]]],
    'total': NotRequired[int],
    'type': NotRequired[str],
    'updated_at': NotRequired[str],
}, total=False)

ModelScryfallPrintingTag = TypedDict('ModelScryfallPrintingTag', {
    'card_name_previews': NotRequired[list[str]],
    'description': NotRequired[str],
    'slug': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelScryfallTaggerFilterValues = TypedDict('ModelScryfallTaggerFilterValues', {
    'groups': NotRequired[list[ModelScryfallTaggerRelationshipGroup]],
    'relationships': NotRequired[list[ModelScryfallTaggerRelationship]],
    'tag_kinds': NotRequired[list[ModelScryfallTaggerKind]],
}, total=False)

ModelScryfallTaggerKind = TypedDict('ModelScryfallTaggerKind', {
    'classifier': NotRequired[str],
    'foreign_key': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelScryfallTaggerRelationship = TypedDict('ModelScryfallTaggerRelationship', {
    'classifier': NotRequired[str],
    'foreign_key': NotRequired[str],
    'inverse_classifier': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelScryfallTaggerRelationshipGroup = TypedDict('ModelScryfallTaggerRelationshipGroup', {
    'classifiers': NotRequired[list[str]],
    'foreign_key': NotRequired[str],
    'hidden': NotRequired[bool],
    'label': NotRequired[str],
}, total=False)

ModelScryfallResponse = TypedDict('ModelScryfallResponse', {
    'content_type': NotRequired[str],
    'data': NotRequired[dict[str, Any]],
    'file_url': NotRequired[str],
    'image_url': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelScryfallFilterValues = TypedDict('ModelScryfallFilterValues', {
    'autocomplete_formats': NotRequired[list[str]],
    'bulk_formats': NotRequired[list[str]],
    'bulk_types': NotRequired[list[str]],
    'card_formats': NotRequired[list[str]],
    'card_id_kinds': NotRequired[list[str]],
    'catalog_names': NotRequired[list[str]],
    'image_faces': NotRequired[list[str]],
    'image_versions': NotRequired[list[str]],
    'languages': NotRequired[list[str]],
    'manifest_orders': NotRequired[list[str]],
    'ruling_id_kinds': NotRequired[list[str]],
    'search_formats': NotRequired[list[str]],
    'search_orders': NotRequired[list[str]],
    'search_unique': NotRequired[list[str]],
    'set_id_kinds': NotRequired[list[str]],
    'sort_directions': NotRequired[list[str]],
    'tag_types': NotRequired[list[str]],
}, total=False)

ModelScryfallAdvancedFilters = TypedDict('ModelScryfallAdvancedFilters', {
    'fields': NotRequired[list[ModelScryfallAdvancedFilterField]],
    'sections': NotRequired[list[ModelScryfallAdvancedFilterSection]],
}, total=False)

ModelScryfallAdvancedFilterSection = TypedDict('ModelScryfallAdvancedFilterSection', {
    'fields': NotRequired[list[str]],
    'help': NotRequired[str],
    'label': NotRequired[str],
    'repeatable': NotRequired[bool],
}, total=False)

ModelScryfallAdvancedFilterField = TypedDict('ModelScryfallAdvancedFilterField', {
    'allows_entry': NotRequired[bool],
    'allows_exclusion': NotRequired[bool],
    'kind': NotRequired[str],
    'labels': NotRequired[list[str]],
    'multiple': NotRequired[bool],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelScryfallAdvancedFilterOption]],
    'placeholder': NotRequired[str],
    'section': NotRequired[str],
    'suggestions': NotRequired[list[ModelScryfallAdvancedFilterOption]],
}, total=False)

ModelScryfallAdvancedFilterOption = TypedDict('ModelScryfallAdvancedFilterOption', {
    'description': NotRequired[str],
    'disabled': NotRequired[bool],
    'group': NotRequired[str],
    'item': NotRequired[str],
    'label': NotRequired[str],
    'polarity': NotRequired[str],
    'selected': NotRequired[bool],
    'value': NotRequired[str],
}, total=False)

ModelScryfallCollectionRequest = TypedDict('ModelScryfallCollectionRequest', {
    'identifiers': Required[list[ModelScryfallCollectionIdentifier]],
}, total=False)

ModelScryfallCollectionIdentifier = TypedDict('ModelScryfallCollectionIdentifier', {
    'collector_number': NotRequired[str],
    'id': NotRequired[str],
    'illustration_id': NotRequired[str],
    'mtgo_id': NotRequired[int],
    'multiverse_id': NotRequired[int],
    'name': NotRequired[str],
    'oracle_id': NotRequired[str],
    'set': NotRequired[str],
}, total=False)

ScryfallBulkIndexResponse = Any
ScryfallBulkIndexParams = TypedDict('ScryfallBulkIndexParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallBulkResponse = Any
ScryfallBulkParams = TypedDict('ScryfallBulkParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': NotRequired[Literal['oracle_cards', 'unique_artwork', 'default_cards', 'all_cards', 'rulings', 'art_tags', 'oracle_tags']],
    'id': NotRequired[str],
    'format': NotRequired[Literal['json', 'file']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallAutocompleteResponse = Any
ScryfallAutocompleteParams = TypedDict('ScryfallAutocompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'include_extras': NotRequired[bool],
    'format': NotRequired[Literal['json']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCollectionBody = ModelScryfallCollectionRequest
ScryfallCollectionResponse = Any
ScryfallCollectionParams = TypedDict('ScryfallCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'request': Required[ScryfallCollectionBody],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCardResponse = Any
ScryfallCardParams = TypedDict('ScryfallCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': Required[Literal['id', 'collector', 'multiverse', 'mtgo', 'arena', 'tcgplayer', 'cardmarket']],
    'id': NotRequired[str],
    'set': NotRequired[str],
    'collector_number': NotRequired[str],
    'lang': NotRequired[Literal['en', 'es', 'fr', 'de', 'it', 'pt', 'ja', 'ko', 'ru', 'zhs', 'zht', 'he', 'la', 'grc', 'ar', 'sa', 'ph', 'qya', 'dw', 'tlh']],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallManifestResponse = Any
ScryfallManifestParams = TypedDict('ScryfallManifestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lang': NotRequired[Literal['en', 'es', 'fr', 'de', 'it', 'pt', 'ja', 'ko', 'ru', 'zhs', 'zht', 'he', 'la', 'grc', 'ar', 'sa', 'ph', 'qya', 'dw', 'tlh']],
    'order': NotRequired[Literal['released', 'imageupdated']],
    'page': NotRequired[int],
}, total=False)

ScryfallNamedResponse = Any
ScryfallNamedParams = TypedDict('ScryfallNamedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'exact': NotRequired[str],
    'fuzzy': NotRequired[str],
    'set': NotRequired[str],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallRandomResponse = Any
ScryfallRandomParams = TypedDict('ScryfallRandomParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallRulingsResponse = Any
ScryfallRulingsParams = TypedDict('ScryfallRulingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': Required[Literal['id', 'collector', 'multiverse', 'mtgo', 'arena']],
    'id': NotRequired[str],
    'set': NotRequired[str],
    'collector_number': NotRequired[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSearchResponse = Any
ScryfallSearchParams = TypedDict('ScryfallSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'unique': NotRequired[Literal['cards', 'art', 'prints']],
    'order': NotRequired[Literal['name', 'set', 'released', 'rarity', 'color', 'usd', 'tix', 'eur', 'cmc', 'power', 'toughness', 'edhrec', 'penny', 'artist', 'review']],
    'dir': NotRequired[Literal['auto', 'asc', 'desc']],
    'include_extras': NotRequired[bool],
    'include_multilingual': NotRequired[bool],
    'include_variations': NotRequired[bool],
    'page': NotRequired[int],
    'format': NotRequired[Literal['json', 'csv']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallAdvancedFiltersResponse = Any
ScryfallAdvancedFiltersParams = TypedDict('ScryfallAdvancedFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ScryfallCatalogResponse = Any
ScryfallCatalogParams = TypedDict('ScryfallCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'name': Required[Literal['card-names', 'artist-names', 'word-bank', 'supertypes', 'card-types', 'artifact-types', 'battle-types', 'creature-types', 'enchantment-types', 'land-types', 'planeswalker-types', 'spell-types', 'powers', 'toughnesses', 'loyalties', 'keyword-abilities', 'keyword-actions', 'ability-words', 'flavor-words', 'watermarks']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallFiltersResponse = Any
ScryfallFiltersParams = TypedDict('ScryfallFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ScryfallMigrationsResponse = Any
ScryfallMigrationsParams = TypedDict('ScryfallMigrationsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallMigrationResponse = Any
ScryfallMigrationParams = TypedDict('ScryfallMigrationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSetsResponse = Any
ScryfallSetsParams = TypedDict('ScryfallSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSetResponse = Any
ScryfallSetParams = TypedDict('ScryfallSetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': Required[Literal['code', 'id', 'tcgplayer']],
    'id': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSymbologyResponse = Any
ScryfallSymbologyParams = TypedDict('ScryfallSymbologyParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallParseManaResponse = Any
ScryfallParseManaParams = TypedDict('ScryfallParseManaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cost': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallTaggerFiltersResponse = Any
ScryfallTaggerFiltersParams = TypedDict('ScryfallTaggerFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

ScryfallPrintingTagResponse = Any
ScryfallPrintingTagParams = TypedDict('ScryfallPrintingTagParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

ScryfallTagsResponse = Any
ScryfallTagsParams = TypedDict('ScryfallTagsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['art_tags', 'oracle_tags']],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'alias': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

class ScryfallGroup:
    @overload
    def bulk_index(self, **params: Unpack[ScryfallBulkIndexStreamParams]) -> BinaryIO: ...
    @overload
    def bulk_index(self, **params: Unpack[ScryfallBulkIndexTextResponseParams]) -> str: ...
    @overload
    def bulk_index(self, **params: Unpack[ScryfallBulkIndexDefaultParams]) -> ScryfallBulkIndexResponse: ...
    @overload
    def bulk(self, **params: Unpack[ScryfallBulkStreamParams]) -> BinaryIO: ...
    @overload
    def bulk(self, **params: Unpack[ScryfallBulkTextResponseParams]) -> str: ...
    @overload
    def bulk(self, **params: Unpack[ScryfallBulkDefaultParams]) -> ScryfallBulkResponse: ...
    @overload
    def autocomplete(self, **params: Unpack[ScryfallAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[ScryfallAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[ScryfallAutocompleteDefaultParams]) -> ScryfallAutocompleteResponse: ...
    @overload
    def collection(self, **params: Unpack[ScryfallCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[ScryfallCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[ScryfallCollectionDefaultParams]) -> ScryfallCollectionResponse: ...
    @overload
    def card(self, **params: Unpack[ScryfallCardStreamParams]) -> BinaryIO: ...
    @overload
    def card(self, **params: Unpack[ScryfallCardTextResponseParams]) -> str: ...
    @overload
    def card(self, **params: Unpack[ScryfallCardDefaultParams]) -> ScryfallCardResponse: ...
    @overload
    def manifest(self, **params: Unpack[ScryfallManifestStreamParams]) -> BinaryIO: ...
    @overload
    def manifest(self, **params: Unpack[ScryfallManifestTextResponseParams]) -> str: ...
    @overload
    def manifest(self, **params: Unpack[ScryfallManifestDefaultParams]) -> ScryfallManifestResponse: ...
    @overload
    def named(self, **params: Unpack[ScryfallNamedStreamParams]) -> BinaryIO: ...
    @overload
    def named(self, **params: Unpack[ScryfallNamedTextResponseParams]) -> str: ...
    @overload
    def named(self, **params: Unpack[ScryfallNamedDefaultParams]) -> ScryfallNamedResponse: ...
    @overload
    def random(self, **params: Unpack[ScryfallRandomStreamParams]) -> BinaryIO: ...
    @overload
    def random(self, **params: Unpack[ScryfallRandomTextResponseParams]) -> str: ...
    @overload
    def random(self, **params: Unpack[ScryfallRandomDefaultParams]) -> ScryfallRandomResponse: ...
    @overload
    def rulings(self, **params: Unpack[ScryfallRulingsStreamParams]) -> BinaryIO: ...
    @overload
    def rulings(self, **params: Unpack[ScryfallRulingsTextResponseParams]) -> str: ...
    @overload
    def rulings(self, **params: Unpack[ScryfallRulingsDefaultParams]) -> ScryfallRulingsResponse: ...
    @overload
    def search(self, **params: Unpack[ScryfallSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ScryfallSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ScryfallSearchDefaultParams]) -> ScryfallSearchResponse: ...
    @overload
    def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersTextResponseParams]) -> str: ...
    @overload
    def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersDefaultParams]) -> ScryfallAdvancedFiltersResponse: ...
    @overload
    def catalog(self, **params: Unpack[ScryfallCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def catalog(self, **params: Unpack[ScryfallCatalogTextResponseParams]) -> str: ...
    @overload
    def catalog(self, **params: Unpack[ScryfallCatalogDefaultParams]) -> ScryfallCatalogResponse: ...
    @overload
    def filters(self, **params: Unpack[ScryfallFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[ScryfallFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[ScryfallFiltersDefaultParams]) -> ScryfallFiltersResponse: ...
    @overload
    def migrations(self, **params: Unpack[ScryfallMigrationsStreamParams]) -> BinaryIO: ...
    @overload
    def migrations(self, **params: Unpack[ScryfallMigrationsTextResponseParams]) -> str: ...
    @overload
    def migrations(self, **params: Unpack[ScryfallMigrationsDefaultParams]) -> ScryfallMigrationsResponse: ...
    @overload
    def migration(self, **params: Unpack[ScryfallMigrationStreamParams]) -> BinaryIO: ...
    @overload
    def migration(self, **params: Unpack[ScryfallMigrationTextResponseParams]) -> str: ...
    @overload
    def migration(self, **params: Unpack[ScryfallMigrationDefaultParams]) -> ScryfallMigrationResponse: ...
    @overload
    def sets(self, **params: Unpack[ScryfallSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[ScryfallSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[ScryfallSetsDefaultParams]) -> ScryfallSetsResponse: ...
    @overload
    def set(self, **params: Unpack[ScryfallSetStreamParams]) -> BinaryIO: ...
    @overload
    def set(self, **params: Unpack[ScryfallSetTextResponseParams]) -> str: ...
    @overload
    def set(self, **params: Unpack[ScryfallSetDefaultParams]) -> ScryfallSetResponse: ...
    @overload
    def symbology(self, **params: Unpack[ScryfallSymbologyStreamParams]) -> BinaryIO: ...
    @overload
    def symbology(self, **params: Unpack[ScryfallSymbologyTextResponseParams]) -> str: ...
    @overload
    def symbology(self, **params: Unpack[ScryfallSymbologyDefaultParams]) -> ScryfallSymbologyResponse: ...
    @overload
    def parse_mana(self, **params: Unpack[ScryfallParseManaStreamParams]) -> BinaryIO: ...
    @overload
    def parse_mana(self, **params: Unpack[ScryfallParseManaTextResponseParams]) -> str: ...
    @overload
    def parse_mana(self, **params: Unpack[ScryfallParseManaDefaultParams]) -> ScryfallParseManaResponse: ...
    @overload
    def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersTextResponseParams]) -> str: ...
    @overload
    def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersDefaultParams]) -> ScryfallTaggerFiltersResponse: ...
    @overload
    def printing_tag(self, **params: Unpack[ScryfallPrintingTagStreamParams]) -> BinaryIO: ...
    @overload
    def printing_tag(self, **params: Unpack[ScryfallPrintingTagTextResponseParams]) -> str: ...
    @overload
    def printing_tag(self, **params: Unpack[ScryfallPrintingTagDefaultParams]) -> ScryfallPrintingTagResponse: ...
    @overload
    def tags(self, **params: Unpack[ScryfallTagsStreamParams]) -> BinaryIO: ...
    @overload
    def tags(self, **params: Unpack[ScryfallTagsTextResponseParams]) -> str: ...
    @overload
    def tags(self, **params: Unpack[ScryfallTagsDefaultParams]) -> ScryfallTagsResponse: ...

OperationId = Literal[
    'scryfall-bulk-index',
    'scryfall-bulk',
    'scryfall-autocomplete',
    'scryfall-collection',
    'scryfall-card',
    'scryfall-manifest',
    'scryfall-named',
    'scryfall-random',
    'scryfall-rulings',
    'scryfall-search',
    'scryfall-advanced-filters',
    'scryfall-catalog',
    'scryfall-filters',
    'scryfall-migrations',
    'scryfall-migration',
    'scryfall-sets',
    'scryfall-set',
    'scryfall-symbology',
    'scryfall-parse-mana',
    'scryfall-tagger-filters',
    'scryfall-printing-tag',
    'scryfall-tags',
]

class CrawloraClient:
    scryfall: ScryfallGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-bulk-index'],
        params: ScryfallBulkIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallBulkIndexResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-bulk'],
        params: ScryfallBulkParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallBulkResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-autocomplete'],
        params: ScryfallAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallAutocompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-collection'],
        params: ScryfallCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-card'],
        params: ScryfallCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-manifest'],
        params: ScryfallManifestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallManifestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-named'],
        params: ScryfallNamedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallNamedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-random'],
        params: ScryfallRandomParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallRandomResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-rulings'],
        params: ScryfallRulingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallRulingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-search'],
        params: ScryfallSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-advanced-filters'],
        params: ScryfallAdvancedFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallAdvancedFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-catalog'],
        params: ScryfallCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-filters'],
        params: ScryfallFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-migrations'],
        params: ScryfallMigrationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallMigrationsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-migration'],
        params: ScryfallMigrationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallMigrationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-sets'],
        params: ScryfallSetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-set'],
        params: ScryfallSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallSetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-symbology'],
        params: ScryfallSymbologyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallSymbologyResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-parse-mana'],
        params: ScryfallParseManaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallParseManaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-tagger-filters'],
        params: ScryfallTaggerFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallTaggerFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-printing-tag'],
        params: ScryfallPrintingTagParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallPrintingTagResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['scryfall-tags'],
        params: ScryfallTagsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallTagsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-bulk-index'],
        params: ScryfallBulkIndexParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallBulkIndexResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-bulk'],
        params: ScryfallBulkParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallBulkResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-autocomplete'],
        params: ScryfallAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallAutocompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-collection'],
        params: ScryfallCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-card'],
        params: ScryfallCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-manifest'],
        params: ScryfallManifestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallManifestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-named'],
        params: ScryfallNamedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallNamedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-random'],
        params: ScryfallRandomParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallRandomResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-rulings'],
        params: ScryfallRulingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallRulingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-search'],
        params: ScryfallSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-advanced-filters'],
        params: ScryfallAdvancedFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallAdvancedFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-catalog'],
        params: ScryfallCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-filters'],
        params: ScryfallFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-migrations'],
        params: ScryfallMigrationsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallMigrationsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-migration'],
        params: ScryfallMigrationParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallMigrationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-sets'],
        params: ScryfallSetsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-set'],
        params: ScryfallSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallSetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-symbology'],
        params: ScryfallSymbologyParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallSymbologyResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-parse-mana'],
        params: ScryfallParseManaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallParseManaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-tagger-filters'],
        params: ScryfallTaggerFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallTaggerFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-printing-tag'],
        params: ScryfallPrintingTagParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallPrintingTagResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['scryfall-tags'],
        params: ScryfallTagsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> ScryfallTagsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class ScryfallClient(CrawloraClient):
    def __enter__(self) -> ScryfallClient: ...
    @overload
    def bulk_index(self, **params: Unpack[ScryfallBulkIndexStreamParams]) -> BinaryIO: ...
    @overload
    def bulk_index(self, **params: Unpack[ScryfallBulkIndexTextResponseParams]) -> str: ...
    @overload
    def bulk_index(self, **params: Unpack[ScryfallBulkIndexDefaultParams]) -> ScryfallBulkIndexResponse: ...
    @overload
    def bulk(self, **params: Unpack[ScryfallBulkStreamParams]) -> BinaryIO: ...
    @overload
    def bulk(self, **params: Unpack[ScryfallBulkTextResponseParams]) -> str: ...
    @overload
    def bulk(self, **params: Unpack[ScryfallBulkDefaultParams]) -> ScryfallBulkResponse: ...
    @overload
    def autocomplete(self, **params: Unpack[ScryfallAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def autocomplete(self, **params: Unpack[ScryfallAutocompleteTextResponseParams]) -> str: ...
    @overload
    def autocomplete(self, **params: Unpack[ScryfallAutocompleteDefaultParams]) -> ScryfallAutocompleteResponse: ...
    @overload
    def collection(self, **params: Unpack[ScryfallCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[ScryfallCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[ScryfallCollectionDefaultParams]) -> ScryfallCollectionResponse: ...
    @overload
    def card(self, **params: Unpack[ScryfallCardStreamParams]) -> BinaryIO: ...
    @overload
    def card(self, **params: Unpack[ScryfallCardTextResponseParams]) -> str: ...
    @overload
    def card(self, **params: Unpack[ScryfallCardDefaultParams]) -> ScryfallCardResponse: ...
    @overload
    def manifest(self, **params: Unpack[ScryfallManifestStreamParams]) -> BinaryIO: ...
    @overload
    def manifest(self, **params: Unpack[ScryfallManifestTextResponseParams]) -> str: ...
    @overload
    def manifest(self, **params: Unpack[ScryfallManifestDefaultParams]) -> ScryfallManifestResponse: ...
    @overload
    def named(self, **params: Unpack[ScryfallNamedStreamParams]) -> BinaryIO: ...
    @overload
    def named(self, **params: Unpack[ScryfallNamedTextResponseParams]) -> str: ...
    @overload
    def named(self, **params: Unpack[ScryfallNamedDefaultParams]) -> ScryfallNamedResponse: ...
    @overload
    def random(self, **params: Unpack[ScryfallRandomStreamParams]) -> BinaryIO: ...
    @overload
    def random(self, **params: Unpack[ScryfallRandomTextResponseParams]) -> str: ...
    @overload
    def random(self, **params: Unpack[ScryfallRandomDefaultParams]) -> ScryfallRandomResponse: ...
    @overload
    def rulings(self, **params: Unpack[ScryfallRulingsStreamParams]) -> BinaryIO: ...
    @overload
    def rulings(self, **params: Unpack[ScryfallRulingsTextResponseParams]) -> str: ...
    @overload
    def rulings(self, **params: Unpack[ScryfallRulingsDefaultParams]) -> ScryfallRulingsResponse: ...
    @overload
    def search(self, **params: Unpack[ScryfallSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[ScryfallSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[ScryfallSearchDefaultParams]) -> ScryfallSearchResponse: ...
    @overload
    def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersTextResponseParams]) -> str: ...
    @overload
    def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersDefaultParams]) -> ScryfallAdvancedFiltersResponse: ...
    @overload
    def catalog(self, **params: Unpack[ScryfallCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def catalog(self, **params: Unpack[ScryfallCatalogTextResponseParams]) -> str: ...
    @overload
    def catalog(self, **params: Unpack[ScryfallCatalogDefaultParams]) -> ScryfallCatalogResponse: ...
    @overload
    def filters(self, **params: Unpack[ScryfallFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[ScryfallFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[ScryfallFiltersDefaultParams]) -> ScryfallFiltersResponse: ...
    @overload
    def migrations(self, **params: Unpack[ScryfallMigrationsStreamParams]) -> BinaryIO: ...
    @overload
    def migrations(self, **params: Unpack[ScryfallMigrationsTextResponseParams]) -> str: ...
    @overload
    def migrations(self, **params: Unpack[ScryfallMigrationsDefaultParams]) -> ScryfallMigrationsResponse: ...
    @overload
    def migration(self, **params: Unpack[ScryfallMigrationStreamParams]) -> BinaryIO: ...
    @overload
    def migration(self, **params: Unpack[ScryfallMigrationTextResponseParams]) -> str: ...
    @overload
    def migration(self, **params: Unpack[ScryfallMigrationDefaultParams]) -> ScryfallMigrationResponse: ...
    @overload
    def sets(self, **params: Unpack[ScryfallSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[ScryfallSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[ScryfallSetsDefaultParams]) -> ScryfallSetsResponse: ...
    @overload
    def set(self, **params: Unpack[ScryfallSetStreamParams]) -> BinaryIO: ...
    @overload
    def set(self, **params: Unpack[ScryfallSetTextResponseParams]) -> str: ...
    @overload
    def set(self, **params: Unpack[ScryfallSetDefaultParams]) -> ScryfallSetResponse: ...
    @overload
    def symbology(self, **params: Unpack[ScryfallSymbologyStreamParams]) -> BinaryIO: ...
    @overload
    def symbology(self, **params: Unpack[ScryfallSymbologyTextResponseParams]) -> str: ...
    @overload
    def symbology(self, **params: Unpack[ScryfallSymbologyDefaultParams]) -> ScryfallSymbologyResponse: ...
    @overload
    def parse_mana(self, **params: Unpack[ScryfallParseManaStreamParams]) -> BinaryIO: ...
    @overload
    def parse_mana(self, **params: Unpack[ScryfallParseManaTextResponseParams]) -> str: ...
    @overload
    def parse_mana(self, **params: Unpack[ScryfallParseManaDefaultParams]) -> ScryfallParseManaResponse: ...
    @overload
    def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersTextResponseParams]) -> str: ...
    @overload
    def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersDefaultParams]) -> ScryfallTaggerFiltersResponse: ...
    @overload
    def printing_tag(self, **params: Unpack[ScryfallPrintingTagStreamParams]) -> BinaryIO: ...
    @overload
    def printing_tag(self, **params: Unpack[ScryfallPrintingTagTextResponseParams]) -> str: ...
    @overload
    def printing_tag(self, **params: Unpack[ScryfallPrintingTagDefaultParams]) -> ScryfallPrintingTagResponse: ...
    @overload
    def tags(self, **params: Unpack[ScryfallTagsStreamParams]) -> BinaryIO: ...
    @overload
    def tags(self, **params: Unpack[ScryfallTagsTextResponseParams]) -> str: ...
    @overload
    def tags(self, **params: Unpack[ScryfallTagsDefaultParams]) -> ScryfallTagsResponse: ...

class AsyncScryfallClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncScryfallClient: ...
    scryfall: _AsyncScryfallGroup
    @overload
    async def bulk_index(self, **params: Unpack[ScryfallBulkIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def bulk_index(self, **params: Unpack[ScryfallBulkIndexTextResponseParams]) -> str: ...
    @overload
    async def bulk_index(self, **params: Unpack[ScryfallBulkIndexDefaultParams]) -> ScryfallBulkIndexResponse: ...
    @overload
    async def bulk(self, **params: Unpack[ScryfallBulkStreamParams]) -> BinaryIO: ...
    @overload
    async def bulk(self, **params: Unpack[ScryfallBulkTextResponseParams]) -> str: ...
    @overload
    async def bulk(self, **params: Unpack[ScryfallBulkDefaultParams]) -> ScryfallBulkResponse: ...
    @overload
    async def autocomplete(self, **params: Unpack[ScryfallAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[ScryfallAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[ScryfallAutocompleteDefaultParams]) -> ScryfallAutocompleteResponse: ...
    @overload
    async def collection(self, **params: Unpack[ScryfallCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[ScryfallCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[ScryfallCollectionDefaultParams]) -> ScryfallCollectionResponse: ...
    @overload
    async def card(self, **params: Unpack[ScryfallCardStreamParams]) -> BinaryIO: ...
    @overload
    async def card(self, **params: Unpack[ScryfallCardTextResponseParams]) -> str: ...
    @overload
    async def card(self, **params: Unpack[ScryfallCardDefaultParams]) -> ScryfallCardResponse: ...
    @overload
    async def manifest(self, **params: Unpack[ScryfallManifestStreamParams]) -> BinaryIO: ...
    @overload
    async def manifest(self, **params: Unpack[ScryfallManifestTextResponseParams]) -> str: ...
    @overload
    async def manifest(self, **params: Unpack[ScryfallManifestDefaultParams]) -> ScryfallManifestResponse: ...
    @overload
    async def named(self, **params: Unpack[ScryfallNamedStreamParams]) -> BinaryIO: ...
    @overload
    async def named(self, **params: Unpack[ScryfallNamedTextResponseParams]) -> str: ...
    @overload
    async def named(self, **params: Unpack[ScryfallNamedDefaultParams]) -> ScryfallNamedResponse: ...
    @overload
    async def random(self, **params: Unpack[ScryfallRandomStreamParams]) -> BinaryIO: ...
    @overload
    async def random(self, **params: Unpack[ScryfallRandomTextResponseParams]) -> str: ...
    @overload
    async def random(self, **params: Unpack[ScryfallRandomDefaultParams]) -> ScryfallRandomResponse: ...
    @overload
    async def rulings(self, **params: Unpack[ScryfallRulingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rulings(self, **params: Unpack[ScryfallRulingsTextResponseParams]) -> str: ...
    @overload
    async def rulings(self, **params: Unpack[ScryfallRulingsDefaultParams]) -> ScryfallRulingsResponse: ...
    @overload
    async def search(self, **params: Unpack[ScryfallSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ScryfallSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ScryfallSearchDefaultParams]) -> ScryfallSearchResponse: ...
    @overload
    async def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersTextResponseParams]) -> str: ...
    @overload
    async def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersDefaultParams]) -> ScryfallAdvancedFiltersResponse: ...
    @overload
    async def catalog(self, **params: Unpack[ScryfallCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog(self, **params: Unpack[ScryfallCatalogTextResponseParams]) -> str: ...
    @overload
    async def catalog(self, **params: Unpack[ScryfallCatalogDefaultParams]) -> ScryfallCatalogResponse: ...
    @overload
    async def filters(self, **params: Unpack[ScryfallFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[ScryfallFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[ScryfallFiltersDefaultParams]) -> ScryfallFiltersResponse: ...
    @overload
    async def migrations(self, **params: Unpack[ScryfallMigrationsStreamParams]) -> BinaryIO: ...
    @overload
    async def migrations(self, **params: Unpack[ScryfallMigrationsTextResponseParams]) -> str: ...
    @overload
    async def migrations(self, **params: Unpack[ScryfallMigrationsDefaultParams]) -> ScryfallMigrationsResponse: ...
    @overload
    async def migration(self, **params: Unpack[ScryfallMigrationStreamParams]) -> BinaryIO: ...
    @overload
    async def migration(self, **params: Unpack[ScryfallMigrationTextResponseParams]) -> str: ...
    @overload
    async def migration(self, **params: Unpack[ScryfallMigrationDefaultParams]) -> ScryfallMigrationResponse: ...
    @overload
    async def sets(self, **params: Unpack[ScryfallSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[ScryfallSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[ScryfallSetsDefaultParams]) -> ScryfallSetsResponse: ...
    @overload
    async def set(self, **params: Unpack[ScryfallSetStreamParams]) -> BinaryIO: ...
    @overload
    async def set(self, **params: Unpack[ScryfallSetTextResponseParams]) -> str: ...
    @overload
    async def set(self, **params: Unpack[ScryfallSetDefaultParams]) -> ScryfallSetResponse: ...
    @overload
    async def symbology(self, **params: Unpack[ScryfallSymbologyStreamParams]) -> BinaryIO: ...
    @overload
    async def symbology(self, **params: Unpack[ScryfallSymbologyTextResponseParams]) -> str: ...
    @overload
    async def symbology(self, **params: Unpack[ScryfallSymbologyDefaultParams]) -> ScryfallSymbologyResponse: ...
    @overload
    async def parse_mana(self, **params: Unpack[ScryfallParseManaStreamParams]) -> BinaryIO: ...
    @overload
    async def parse_mana(self, **params: Unpack[ScryfallParseManaTextResponseParams]) -> str: ...
    @overload
    async def parse_mana(self, **params: Unpack[ScryfallParseManaDefaultParams]) -> ScryfallParseManaResponse: ...
    @overload
    async def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersTextResponseParams]) -> str: ...
    @overload
    async def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersDefaultParams]) -> ScryfallTaggerFiltersResponse: ...
    @overload
    async def printing_tag(self, **params: Unpack[ScryfallPrintingTagStreamParams]) -> BinaryIO: ...
    @overload
    async def printing_tag(self, **params: Unpack[ScryfallPrintingTagTextResponseParams]) -> str: ...
    @overload
    async def printing_tag(self, **params: Unpack[ScryfallPrintingTagDefaultParams]) -> ScryfallPrintingTagResponse: ...
    @overload
    async def tags(self, **params: Unpack[ScryfallTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def tags(self, **params: Unpack[ScryfallTagsTextResponseParams]) -> str: ...
    @overload
    async def tags(self, **params: Unpack[ScryfallTagsDefaultParams]) -> ScryfallTagsResponse: ...

class _AsyncScryfallGroup:
    @overload
    async def bulk_index(self, **params: Unpack[ScryfallBulkIndexStreamParams]) -> BinaryIO: ...
    @overload
    async def bulk_index(self, **params: Unpack[ScryfallBulkIndexTextResponseParams]) -> str: ...
    @overload
    async def bulk_index(self, **params: Unpack[ScryfallBulkIndexDefaultParams]) -> ScryfallBulkIndexResponse: ...
    @overload
    async def bulk(self, **params: Unpack[ScryfallBulkStreamParams]) -> BinaryIO: ...
    @overload
    async def bulk(self, **params: Unpack[ScryfallBulkTextResponseParams]) -> str: ...
    @overload
    async def bulk(self, **params: Unpack[ScryfallBulkDefaultParams]) -> ScryfallBulkResponse: ...
    @overload
    async def autocomplete(self, **params: Unpack[ScryfallAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def autocomplete(self, **params: Unpack[ScryfallAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def autocomplete(self, **params: Unpack[ScryfallAutocompleteDefaultParams]) -> ScryfallAutocompleteResponse: ...
    @overload
    async def collection(self, **params: Unpack[ScryfallCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[ScryfallCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[ScryfallCollectionDefaultParams]) -> ScryfallCollectionResponse: ...
    @overload
    async def card(self, **params: Unpack[ScryfallCardStreamParams]) -> BinaryIO: ...
    @overload
    async def card(self, **params: Unpack[ScryfallCardTextResponseParams]) -> str: ...
    @overload
    async def card(self, **params: Unpack[ScryfallCardDefaultParams]) -> ScryfallCardResponse: ...
    @overload
    async def manifest(self, **params: Unpack[ScryfallManifestStreamParams]) -> BinaryIO: ...
    @overload
    async def manifest(self, **params: Unpack[ScryfallManifestTextResponseParams]) -> str: ...
    @overload
    async def manifest(self, **params: Unpack[ScryfallManifestDefaultParams]) -> ScryfallManifestResponse: ...
    @overload
    async def named(self, **params: Unpack[ScryfallNamedStreamParams]) -> BinaryIO: ...
    @overload
    async def named(self, **params: Unpack[ScryfallNamedTextResponseParams]) -> str: ...
    @overload
    async def named(self, **params: Unpack[ScryfallNamedDefaultParams]) -> ScryfallNamedResponse: ...
    @overload
    async def random(self, **params: Unpack[ScryfallRandomStreamParams]) -> BinaryIO: ...
    @overload
    async def random(self, **params: Unpack[ScryfallRandomTextResponseParams]) -> str: ...
    @overload
    async def random(self, **params: Unpack[ScryfallRandomDefaultParams]) -> ScryfallRandomResponse: ...
    @overload
    async def rulings(self, **params: Unpack[ScryfallRulingsStreamParams]) -> BinaryIO: ...
    @overload
    async def rulings(self, **params: Unpack[ScryfallRulingsTextResponseParams]) -> str: ...
    @overload
    async def rulings(self, **params: Unpack[ScryfallRulingsDefaultParams]) -> ScryfallRulingsResponse: ...
    @overload
    async def search(self, **params: Unpack[ScryfallSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[ScryfallSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[ScryfallSearchDefaultParams]) -> ScryfallSearchResponse: ...
    @overload
    async def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersTextResponseParams]) -> str: ...
    @overload
    async def advanced_filters(self, **params: Unpack[ScryfallAdvancedFiltersDefaultParams]) -> ScryfallAdvancedFiltersResponse: ...
    @overload
    async def catalog(self, **params: Unpack[ScryfallCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def catalog(self, **params: Unpack[ScryfallCatalogTextResponseParams]) -> str: ...
    @overload
    async def catalog(self, **params: Unpack[ScryfallCatalogDefaultParams]) -> ScryfallCatalogResponse: ...
    @overload
    async def filters(self, **params: Unpack[ScryfallFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[ScryfallFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[ScryfallFiltersDefaultParams]) -> ScryfallFiltersResponse: ...
    @overload
    async def migrations(self, **params: Unpack[ScryfallMigrationsStreamParams]) -> BinaryIO: ...
    @overload
    async def migrations(self, **params: Unpack[ScryfallMigrationsTextResponseParams]) -> str: ...
    @overload
    async def migrations(self, **params: Unpack[ScryfallMigrationsDefaultParams]) -> ScryfallMigrationsResponse: ...
    @overload
    async def migration(self, **params: Unpack[ScryfallMigrationStreamParams]) -> BinaryIO: ...
    @overload
    async def migration(self, **params: Unpack[ScryfallMigrationTextResponseParams]) -> str: ...
    @overload
    async def migration(self, **params: Unpack[ScryfallMigrationDefaultParams]) -> ScryfallMigrationResponse: ...
    @overload
    async def sets(self, **params: Unpack[ScryfallSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[ScryfallSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[ScryfallSetsDefaultParams]) -> ScryfallSetsResponse: ...
    @overload
    async def set(self, **params: Unpack[ScryfallSetStreamParams]) -> BinaryIO: ...
    @overload
    async def set(self, **params: Unpack[ScryfallSetTextResponseParams]) -> str: ...
    @overload
    async def set(self, **params: Unpack[ScryfallSetDefaultParams]) -> ScryfallSetResponse: ...
    @overload
    async def symbology(self, **params: Unpack[ScryfallSymbologyStreamParams]) -> BinaryIO: ...
    @overload
    async def symbology(self, **params: Unpack[ScryfallSymbologyTextResponseParams]) -> str: ...
    @overload
    async def symbology(self, **params: Unpack[ScryfallSymbologyDefaultParams]) -> ScryfallSymbologyResponse: ...
    @overload
    async def parse_mana(self, **params: Unpack[ScryfallParseManaStreamParams]) -> BinaryIO: ...
    @overload
    async def parse_mana(self, **params: Unpack[ScryfallParseManaTextResponseParams]) -> str: ...
    @overload
    async def parse_mana(self, **params: Unpack[ScryfallParseManaDefaultParams]) -> ScryfallParseManaResponse: ...
    @overload
    async def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersTextResponseParams]) -> str: ...
    @overload
    async def tagger_filters(self, **params: Unpack[ScryfallTaggerFiltersDefaultParams]) -> ScryfallTaggerFiltersResponse: ...
    @overload
    async def printing_tag(self, **params: Unpack[ScryfallPrintingTagStreamParams]) -> BinaryIO: ...
    @overload
    async def printing_tag(self, **params: Unpack[ScryfallPrintingTagTextResponseParams]) -> str: ...
    @overload
    async def printing_tag(self, **params: Unpack[ScryfallPrintingTagDefaultParams]) -> ScryfallPrintingTagResponse: ...
    @overload
    async def tags(self, **params: Unpack[ScryfallTagsStreamParams]) -> BinaryIO: ...
    @overload
    async def tags(self, **params: Unpack[ScryfallTagsTextResponseParams]) -> str: ...
    @overload
    async def tags(self, **params: Unpack[ScryfallTagsDefaultParams]) -> ScryfallTagsResponse: ...

ScryfallBulkIndexDefaultParams = TypedDict('ScryfallBulkIndexDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallBulkIndexTextResponseParams = TypedDict('ScryfallBulkIndexTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallBulkIndexStreamParams = TypedDict('ScryfallBulkIndexStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallBulkDefaultParams = TypedDict('ScryfallBulkDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': NotRequired[Literal['oracle_cards', 'unique_artwork', 'default_cards', 'all_cards', 'rulings', 'art_tags', 'oracle_tags']],
    'id': NotRequired[str],
    'format': NotRequired[Literal['json', 'file']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallBulkTextResponseParams = TypedDict('ScryfallBulkTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': NotRequired[Literal['oracle_cards', 'unique_artwork', 'default_cards', 'all_cards', 'rulings', 'art_tags', 'oracle_tags']],
    'id': NotRequired[str],
    'format': NotRequired[Literal['json', 'file']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallBulkStreamParams = TypedDict('ScryfallBulkStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': NotRequired[Literal['oracle_cards', 'unique_artwork', 'default_cards', 'all_cards', 'rulings', 'art_tags', 'oracle_tags']],
    'id': NotRequired[str],
    'format': NotRequired[Literal['json', 'file']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallAutocompleteDefaultParams = TypedDict('ScryfallAutocompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'include_extras': NotRequired[bool],
    'format': NotRequired[Literal['json']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallAutocompleteTextResponseParams = TypedDict('ScryfallAutocompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'include_extras': NotRequired[bool],
    'format': NotRequired[Literal['json']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallAutocompleteStreamParams = TypedDict('ScryfallAutocompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'include_extras': NotRequired[bool],
    'format': NotRequired[Literal['json']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCollectionDefaultParams = TypedDict('ScryfallCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'request': Required[ScryfallCollectionBody],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCollectionTextResponseParams = TypedDict('ScryfallCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'request': Required[ScryfallCollectionBody],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCollectionStreamParams = TypedDict('ScryfallCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'request': Required[ScryfallCollectionBody],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCardDefaultParams = TypedDict('ScryfallCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': Required[Literal['id', 'collector', 'multiverse', 'mtgo', 'arena', 'tcgplayer', 'cardmarket']],
    'id': NotRequired[str],
    'set': NotRequired[str],
    'collector_number': NotRequired[str],
    'lang': NotRequired[Literal['en', 'es', 'fr', 'de', 'it', 'pt', 'ja', 'ko', 'ru', 'zhs', 'zht', 'he', 'la', 'grc', 'ar', 'sa', 'ph', 'qya', 'dw', 'tlh']],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCardTextResponseParams = TypedDict('ScryfallCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': Required[Literal['id', 'collector', 'multiverse', 'mtgo', 'arena', 'tcgplayer', 'cardmarket']],
    'id': NotRequired[str],
    'set': NotRequired[str],
    'collector_number': NotRequired[str],
    'lang': NotRequired[Literal['en', 'es', 'fr', 'de', 'it', 'pt', 'ja', 'ko', 'ru', 'zhs', 'zht', 'he', 'la', 'grc', 'ar', 'sa', 'ph', 'qya', 'dw', 'tlh']],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCardStreamParams = TypedDict('ScryfallCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': Required[Literal['id', 'collector', 'multiverse', 'mtgo', 'arena', 'tcgplayer', 'cardmarket']],
    'id': NotRequired[str],
    'set': NotRequired[str],
    'collector_number': NotRequired[str],
    'lang': NotRequired[Literal['en', 'es', 'fr', 'de', 'it', 'pt', 'ja', 'ko', 'ru', 'zhs', 'zht', 'he', 'la', 'grc', 'ar', 'sa', 'ph', 'qya', 'dw', 'tlh']],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallManifestDefaultParams = TypedDict('ScryfallManifestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lang': NotRequired[Literal['en', 'es', 'fr', 'de', 'it', 'pt', 'ja', 'ko', 'ru', 'zhs', 'zht', 'he', 'la', 'grc', 'ar', 'sa', 'ph', 'qya', 'dw', 'tlh']],
    'order': NotRequired[Literal['released', 'imageupdated']],
    'page': NotRequired[int],
}, total=False)

ScryfallManifestTextResponseParams = TypedDict('ScryfallManifestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lang': NotRequired[Literal['en', 'es', 'fr', 'de', 'it', 'pt', 'ja', 'ko', 'ru', 'zhs', 'zht', 'he', 'la', 'grc', 'ar', 'sa', 'ph', 'qya', 'dw', 'tlh']],
    'order': NotRequired[Literal['released', 'imageupdated']],
    'page': NotRequired[int],
}, total=False)

ScryfallManifestStreamParams = TypedDict('ScryfallManifestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lang': NotRequired[Literal['en', 'es', 'fr', 'de', 'it', 'pt', 'ja', 'ko', 'ru', 'zhs', 'zht', 'he', 'la', 'grc', 'ar', 'sa', 'ph', 'qya', 'dw', 'tlh']],
    'order': NotRequired[Literal['released', 'imageupdated']],
    'page': NotRequired[int],
}, total=False)

ScryfallNamedDefaultParams = TypedDict('ScryfallNamedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'exact': NotRequired[str],
    'fuzzy': NotRequired[str],
    'set': NotRequired[str],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallNamedTextResponseParams = TypedDict('ScryfallNamedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'exact': NotRequired[str],
    'fuzzy': NotRequired[str],
    'set': NotRequired[str],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallNamedStreamParams = TypedDict('ScryfallNamedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'exact': NotRequired[str],
    'fuzzy': NotRequired[str],
    'set': NotRequired[str],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallRandomDefaultParams = TypedDict('ScryfallRandomDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallRandomTextResponseParams = TypedDict('ScryfallRandomTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallRandomStreamParams = TypedDict('ScryfallRandomStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'format': NotRequired[Literal['json', 'text', 'image']],
    'face': NotRequired[Literal['back']],
    'version': NotRequired[Literal['png', 'small', 'normal', 'large', 'border_crop', 'art_crop', 'thumb', 'grid', 'display', 'crop', 'art']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallRulingsDefaultParams = TypedDict('ScryfallRulingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': Required[Literal['id', 'collector', 'multiverse', 'mtgo', 'arena']],
    'id': NotRequired[str],
    'set': NotRequired[str],
    'collector_number': NotRequired[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallRulingsTextResponseParams = TypedDict('ScryfallRulingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': Required[Literal['id', 'collector', 'multiverse', 'mtgo', 'arena']],
    'id': NotRequired[str],
    'set': NotRequired[str],
    'collector_number': NotRequired[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallRulingsStreamParams = TypedDict('ScryfallRulingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': Required[Literal['id', 'collector', 'multiverse', 'mtgo', 'arena']],
    'id': NotRequired[str],
    'set': NotRequired[str],
    'collector_number': NotRequired[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSearchDefaultParams = TypedDict('ScryfallSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'unique': NotRequired[Literal['cards', 'art', 'prints']],
    'order': NotRequired[Literal['name', 'set', 'released', 'rarity', 'color', 'usd', 'tix', 'eur', 'cmc', 'power', 'toughness', 'edhrec', 'penny', 'artist', 'review']],
    'dir': NotRequired[Literal['auto', 'asc', 'desc']],
    'include_extras': NotRequired[bool],
    'include_multilingual': NotRequired[bool],
    'include_variations': NotRequired[bool],
    'page': NotRequired[int],
    'format': NotRequired[Literal['json', 'csv']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSearchTextResponseParams = TypedDict('ScryfallSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'unique': NotRequired[Literal['cards', 'art', 'prints']],
    'order': NotRequired[Literal['name', 'set', 'released', 'rarity', 'color', 'usd', 'tix', 'eur', 'cmc', 'power', 'toughness', 'edhrec', 'penny', 'artist', 'review']],
    'dir': NotRequired[Literal['auto', 'asc', 'desc']],
    'include_extras': NotRequired[bool],
    'include_multilingual': NotRequired[bool],
    'include_variations': NotRequired[bool],
    'page': NotRequired[int],
    'format': NotRequired[Literal['json', 'csv']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSearchStreamParams = TypedDict('ScryfallSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'unique': NotRequired[Literal['cards', 'art', 'prints']],
    'order': NotRequired[Literal['name', 'set', 'released', 'rarity', 'color', 'usd', 'tix', 'eur', 'cmc', 'power', 'toughness', 'edhrec', 'penny', 'artist', 'review']],
    'dir': NotRequired[Literal['auto', 'asc', 'desc']],
    'include_extras': NotRequired[bool],
    'include_multilingual': NotRequired[bool],
    'include_variations': NotRequired[bool],
    'page': NotRequired[int],
    'format': NotRequired[Literal['json', 'csv']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallAdvancedFiltersDefaultParams = TypedDict('ScryfallAdvancedFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ScryfallAdvancedFiltersTextResponseParams = TypedDict('ScryfallAdvancedFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ScryfallAdvancedFiltersStreamParams = TypedDict('ScryfallAdvancedFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ScryfallCatalogDefaultParams = TypedDict('ScryfallCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'name': Required[Literal['card-names', 'artist-names', 'word-bank', 'supertypes', 'card-types', 'artifact-types', 'battle-types', 'creature-types', 'enchantment-types', 'land-types', 'planeswalker-types', 'spell-types', 'powers', 'toughnesses', 'loyalties', 'keyword-abilities', 'keyword-actions', 'ability-words', 'flavor-words', 'watermarks']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCatalogTextResponseParams = TypedDict('ScryfallCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'name': Required[Literal['card-names', 'artist-names', 'word-bank', 'supertypes', 'card-types', 'artifact-types', 'battle-types', 'creature-types', 'enchantment-types', 'land-types', 'planeswalker-types', 'spell-types', 'powers', 'toughnesses', 'loyalties', 'keyword-abilities', 'keyword-actions', 'ability-words', 'flavor-words', 'watermarks']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallCatalogStreamParams = TypedDict('ScryfallCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'name': Required[Literal['card-names', 'artist-names', 'word-bank', 'supertypes', 'card-types', 'artifact-types', 'battle-types', 'creature-types', 'enchantment-types', 'land-types', 'planeswalker-types', 'spell-types', 'powers', 'toughnesses', 'loyalties', 'keyword-abilities', 'keyword-actions', 'ability-words', 'flavor-words', 'watermarks']],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallFiltersDefaultParams = TypedDict('ScryfallFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ScryfallFiltersTextResponseParams = TypedDict('ScryfallFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ScryfallFiltersStreamParams = TypedDict('ScryfallFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ScryfallMigrationsDefaultParams = TypedDict('ScryfallMigrationsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallMigrationsTextResponseParams = TypedDict('ScryfallMigrationsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallMigrationsStreamParams = TypedDict('ScryfallMigrationsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallMigrationDefaultParams = TypedDict('ScryfallMigrationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallMigrationTextResponseParams = TypedDict('ScryfallMigrationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallMigrationStreamParams = TypedDict('ScryfallMigrationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSetsDefaultParams = TypedDict('ScryfallSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSetsTextResponseParams = TypedDict('ScryfallSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSetsStreamParams = TypedDict('ScryfallSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSetDefaultParams = TypedDict('ScryfallSetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': Required[Literal['code', 'id', 'tcgplayer']],
    'id': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSetTextResponseParams = TypedDict('ScryfallSetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': Required[Literal['code', 'id', 'tcgplayer']],
    'id': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSetStreamParams = TypedDict('ScryfallSetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': Required[Literal['code', 'id', 'tcgplayer']],
    'id': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSymbologyDefaultParams = TypedDict('ScryfallSymbologyDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSymbologyTextResponseParams = TypedDict('ScryfallSymbologyTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallSymbologyStreamParams = TypedDict('ScryfallSymbologyStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallParseManaDefaultParams = TypedDict('ScryfallParseManaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cost': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallParseManaTextResponseParams = TypedDict('ScryfallParseManaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cost': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallParseManaStreamParams = TypedDict('ScryfallParseManaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cost': Required[str],
    'pretty': NotRequired[bool],
}, total=False)

ScryfallTaggerFiltersDefaultParams = TypedDict('ScryfallTaggerFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

ScryfallTaggerFiltersTextResponseParams = TypedDict('ScryfallTaggerFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

ScryfallTaggerFiltersStreamParams = TypedDict('ScryfallTaggerFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

ScryfallPrintingTagDefaultParams = TypedDict('ScryfallPrintingTagDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

ScryfallPrintingTagTextResponseParams = TypedDict('ScryfallPrintingTagTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

ScryfallPrintingTagStreamParams = TypedDict('ScryfallPrintingTagStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

ScryfallTagsDefaultParams = TypedDict('ScryfallTagsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['art_tags', 'oracle_tags']],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'alias': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

ScryfallTagsTextResponseParams = TypedDict('ScryfallTagsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['art_tags', 'oracle_tags']],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'alias': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)

ScryfallTagsStreamParams = TypedDict('ScryfallTagsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['art_tags', 'oracle_tags']],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'alias': NotRequired[str],
    'page': NotRequired[int],
    'per_page': NotRequired[int],
}, total=False)
