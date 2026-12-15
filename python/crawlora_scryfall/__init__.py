"""Typed Scryfall client for the Crawlora hosted API."""

from .platform import ScryfallClient, AsyncScryfallClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ScryfallClient
AsyncClient = AsyncScryfallClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Scryfall'
PLATFORM = 'scryfall'
CONTRACT_REVISION = 'sha256:4e04ace3c2bbe15d3894ac39a6de1f6b2cf13adb7c1f8a0f64c90722d1820f71'

__all__ = [
    "ScryfallClient", "AsyncScryfallClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
