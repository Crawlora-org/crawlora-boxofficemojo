"""Typed Box Office Mojo client for the Crawlora hosted API."""

from .platform import BoxOfficeMojoClient, AsyncBoxOfficeMojoClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = BoxOfficeMojoClient
AsyncClient = AsyncBoxOfficeMojoClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Box Office Mojo'
PLATFORM = 'boxofficemojo'
CONTRACT_REVISION = 'sha256:901808a44bb2741385c0da3fa0003ee1f2228786b126860f8f9bfa8416a35701'

__all__ = [
    "BoxOfficeMojoClient", "AsyncBoxOfficeMojoClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
