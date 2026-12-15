"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class ScryfallClient(CrawloraClient):
    """Synchronous Scryfall API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-scryfall-python/0.1.0')
        super().__init__(*args, **kwargs)

    def bulk_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-bulk-index', params, response_type=response_type, timeout=timeout, headers=headers)

    def bulk(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-bulk', params, response_type=response_type, timeout=timeout, headers=headers)

    def autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    def card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-card', params, response_type=response_type, timeout=timeout, headers=headers)

    def manifest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-manifest', params, response_type=response_type, timeout=timeout, headers=headers)

    def named(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-named', params, response_type=response_type, timeout=timeout, headers=headers)

    def random(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-random', params, response_type=response_type, timeout=timeout, headers=headers)

    def rulings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-rulings', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def advanced_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-advanced-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def migrations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-migrations', params, response_type=response_type, timeout=timeout, headers=headers)

    def migration(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-migration', params, response_type=response_type, timeout=timeout, headers=headers)

    def sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    def set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-set', params, response_type=response_type, timeout=timeout, headers=headers)

    def symbology(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-symbology', params, response_type=response_type, timeout=timeout, headers=headers)

    def parse_mana(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-parse-mana', params, response_type=response_type, timeout=timeout, headers=headers)

    def tagger_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-tagger-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def printing_tag(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-printing-tag', params, response_type=response_type, timeout=timeout, headers=headers)

    def tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('scryfall-tags', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncScryfallClient(AsyncCrawloraClient):
    """Asynchronous Scryfall API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-scryfall-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def bulk_index(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-bulk-index', params, response_type=response_type, timeout=timeout, headers=headers)

    async def bulk(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-bulk', params, response_type=response_type, timeout=timeout, headers=headers)

    async def autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    async def collection(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-collection', params, response_type=response_type, timeout=timeout, headers=headers)

    async def card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-card', params, response_type=response_type, timeout=timeout, headers=headers)

    async def manifest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-manifest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def named(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-named', params, response_type=response_type, timeout=timeout, headers=headers)

    async def random(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-random', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rulings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-rulings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def advanced_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-advanced-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def migrations(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-migrations', params, response_type=response_type, timeout=timeout, headers=headers)

    async def migration(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-migration', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-sets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def set(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-set', params, response_type=response_type, timeout=timeout, headers=headers)

    async def symbology(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-symbology', params, response_type=response_type, timeout=timeout, headers=headers)

    async def parse_mana(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-parse-mana', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tagger_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-tagger-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def printing_tag(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-printing-tag', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tags(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('scryfall-tags', params, response_type=response_type, timeout=timeout, headers=headers)
