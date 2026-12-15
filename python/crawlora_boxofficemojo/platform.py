"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class BoxOfficeMojoClient(CrawloraClient):
    """Synchronous Box Office Mojo API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-boxofficemojo-python/0.1.0')
        super().__init__(*args, **kwargs)

    def brand(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-brand', params, response_type=response_type, timeout=timeout, headers=headers)

    def brands(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-brands', params, response_type=response_type, timeout=timeout, headers=headers)

    def calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    def calendar_changes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-calendar-changes', params, response_type=response_type, timeout=timeout, headers=headers)

    def calendar_date(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-calendar-date', params, response_type=response_type, timeout=timeout, headers=headers)

    def date_domestic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-date-domestic', params, response_type=response_type, timeout=timeout, headers=headers)

    def franchise(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-franchise', params, response_type=response_type, timeout=timeout, headers=headers)

    def franchises(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-franchises', params, response_type=response_type, timeout=timeout, headers=headers)

    def genre(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-genre', params, response_type=response_type, timeout=timeout, headers=headers)

    def genres(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-genres', params, response_type=response_type, timeout=timeout, headers=headers)

    def lifetime_grosses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-lifetime-grosses', params, response_type=response_type, timeout=timeout, headers=headers)

    def release(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-release', params, response_type=response_type, timeout=timeout, headers=headers)

    def release_group(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-release-group', params, response_type=response_type, timeout=timeout, headers=headers)

    def showdown(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-showdown', params, response_type=response_type, timeout=timeout, headers=headers)

    def showdowns(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-showdowns', params, response_type=response_type, timeout=timeout, headers=headers)

    def title(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-title', params, response_type=response_type, timeout=timeout, headers=headers)

    def weekend_domestic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-weekend-domestic', params, response_type=response_type, timeout=timeout, headers=headers)

    def weekend_domestic_by_distributor(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-weekend-domestic-by-distributor', params, response_type=response_type, timeout=timeout, headers=headers)

    def weekend_domestic_estimates(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-weekend-domestic-estimates', params, response_type=response_type, timeout=timeout, headers=headers)

    def year_domestic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-year-domestic', params, response_type=response_type, timeout=timeout, headers=headers)

    def year_worldwide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('boxofficemojo-year-worldwide', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncBoxOfficeMojoClient(AsyncCrawloraClient):
    """Asynchronous Box Office Mojo API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-boxofficemojo-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def brand(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-brand', params, response_type=response_type, timeout=timeout, headers=headers)

    async def brands(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-brands', params, response_type=response_type, timeout=timeout, headers=headers)

    async def calendar(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-calendar', params, response_type=response_type, timeout=timeout, headers=headers)

    async def calendar_changes(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-calendar-changes', params, response_type=response_type, timeout=timeout, headers=headers)

    async def calendar_date(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-calendar-date', params, response_type=response_type, timeout=timeout, headers=headers)

    async def date_domestic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-date-domestic', params, response_type=response_type, timeout=timeout, headers=headers)

    async def franchise(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-franchise', params, response_type=response_type, timeout=timeout, headers=headers)

    async def franchises(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-franchises', params, response_type=response_type, timeout=timeout, headers=headers)

    async def genre(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-genre', params, response_type=response_type, timeout=timeout, headers=headers)

    async def genres(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-genres', params, response_type=response_type, timeout=timeout, headers=headers)

    async def lifetime_grosses(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-lifetime-grosses', params, response_type=response_type, timeout=timeout, headers=headers)

    async def release(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-release', params, response_type=response_type, timeout=timeout, headers=headers)

    async def release_group(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-release-group', params, response_type=response_type, timeout=timeout, headers=headers)

    async def showdown(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-showdown', params, response_type=response_type, timeout=timeout, headers=headers)

    async def showdowns(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-showdowns', params, response_type=response_type, timeout=timeout, headers=headers)

    async def title(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-title', params, response_type=response_type, timeout=timeout, headers=headers)

    async def weekend_domestic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-weekend-domestic', params, response_type=response_type, timeout=timeout, headers=headers)

    async def weekend_domestic_by_distributor(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-weekend-domestic-by-distributor', params, response_type=response_type, timeout=timeout, headers=headers)

    async def weekend_domestic_estimates(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-weekend-domestic-estimates', params, response_type=response_type, timeout=timeout, headers=headers)

    async def year_domestic(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-year-domestic', params, response_type=response_type, timeout=timeout, headers=headers)

    async def year_worldwide(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('boxofficemojo-year-worldwide', params, response_type=response_type, timeout=timeout, headers=headers)
