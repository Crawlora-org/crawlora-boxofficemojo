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

ModelBoxofficemojoWorldwideYearResponseDoc = TypedDict('ModelBoxofficemojoWorldwideYearResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoWorldwideYearResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoWorldwideYearResponse = TypedDict('ModelBoxofficemojoWorldwideYearResponse', {
    'fetched_at': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoWorldwideYearRow]],
    'source_url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelBoxofficemojoWorldwideYearRow = TypedDict('ModelBoxofficemojoWorldwideYearRow', {
    'domestic': NotRequired[int],
    'domestic_raw': NotRequired[str],
    'domestic_share': NotRequired[float],
    'foreign': NotRequired[int],
    'foreign_raw': NotRequired[str],
    'foreign_share': NotRequired[float],
    'rank': NotRequired[int],
    'release_group': NotRequired[str],
    'release_group_id': NotRequired[str],
    'release_group_path': NotRequired[str],
    'release_group_url': NotRequired[str],
    'title_id': NotRequired[str],
    'title_path': NotRequired[str],
    'title_url': NotRequired[str],
    'worldwide': NotRequired[int],
    'worldwide_raw': NotRequired[str],
}, total=False)

ModelBoxofficemojoDomesticYearResponseDoc = TypedDict('ModelBoxofficemojoDomesticYearResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoDomesticYearResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoDomesticYearResponse = TypedDict('ModelBoxofficemojoDomesticYearResponse', {
    'fetched_at': NotRequired[str],
    'grosses_option': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoDomesticYearRow]],
    'source_url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelBoxofficemojoDomesticYearRow = TypedDict('ModelBoxofficemojoDomesticYearRow', {
    'budget': NotRequired[int],
    'budget_raw': NotRequired[str],
    'distributor': NotRequired[str],
    'estimated': NotRequired[bool],
    'genre': NotRequired[str],
    'gross': NotRequired[int],
    'gross_raw': NotRequired[str],
    'new_this_year': NotRequired[bool],
    'rank': NotRequired[int],
    'release': NotRequired[str],
    'release_date': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
    'running_time': NotRequired[str],
    'theaters': NotRequired[int],
    'total_gross': NotRequired[int],
    'total_gross_raw': NotRequired[str],
}, total=False)

ModelBoxofficemojoWeekendEstimatesResponseDoc = TypedDict('ModelBoxofficemojoWeekendEstimatesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoWeekendEstimatesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoWeekendEstimatesResponse = TypedDict('ModelBoxofficemojoWeekendEstimatesResponse', {
    'date_range': NotRequired[str],
    'fetched_at': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoWeekendEstimateRow]],
    'source_url': NotRequired[str],
    'week': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelBoxofficemojoWeekendEstimateRow = TypedDict('ModelBoxofficemojoWeekendEstimateRow', {
    'actual_gross': NotRequired[int],
    'actual_gross_raw': NotRequired[str],
    'actual_rank': NotRequired[int],
    'actual_total': NotRequired[int],
    'actual_total_raw': NotRequired[str],
    'distributor': NotRequired[str],
    'estimated_gross': NotRequired[int],
    'estimated_gross_raw': NotRequired[str],
    'estimated_rank': NotRequired[int],
    'estimated_total': NotRequired[int],
    'estimated_total_raw': NotRequired[str],
    'gross_diff': NotRequired[int],
    'gross_diff_percent': NotRequired[float],
    'gross_diff_raw': NotRequired[str],
    'rank_diff': NotRequired[int],
    'release': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
    'theaters': NotRequired[int],
    'weekend_in_release': NotRequired[int],
}, total=False)

ModelBoxofficemojoWeekendDistributorResponseDoc = TypedDict('ModelBoxofficemojoWeekendDistributorResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoWeekendDistributorResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoWeekendDistributorResponse = TypedDict('ModelBoxofficemojoWeekendDistributorResponse', {
    'date_range': NotRequired[str],
    'fetched_at': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoWeekendDistributorRow]],
    'source_url': NotRequired[str],
    'week': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelBoxofficemojoWeekendDistributorRow = TypedDict('ModelBoxofficemojoWeekendDistributorRow', {
    'change_percent': NotRequired[float],
    'distributor': NotRequired[str],
    'gross_share': NotRequired[float],
    'last_week_rank': NotRequired[int],
    'rank': NotRequired[int],
    'releases': NotRequired[int],
    'share': NotRequired[float],
    'top_release': NotRequired[str],
    'top_release_path': NotRequired[str],
    'top_release_url': NotRequired[str],
    'total_gross': NotRequired[int],
    'total_gross_raw': NotRequired[str],
    'week_in_release': NotRequired[int],
    'weekend_gross': NotRequired[int],
    'weekend_gross_raw': NotRequired[str],
}, total=False)

ModelBoxofficemojoDomesticWeekendResponseDoc = TypedDict('ModelBoxofficemojoDomesticWeekendResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoDomesticWeekendResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoDomesticWeekendResponse = TypedDict('ModelBoxofficemojoDomesticWeekendResponse', {
    'date_range': NotRequired[str],
    'fetched_at': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoDomesticWeekendRow]],
    'source_url': NotRequired[str],
    'week': NotRequired[int],
    'year': NotRequired[int],
}, total=False)

ModelBoxofficemojoDomesticWeekendRow = TypedDict('ModelBoxofficemojoDomesticWeekendRow', {
    'average': NotRequired[int],
    'average_raw': NotRequired[str],
    'change_percent': NotRequired[float],
    'distributor': NotRequired[str],
    'estimated': NotRequired[bool],
    'gross': NotRequired[int],
    'gross_raw': NotRequired[str],
    'last_week_rank': NotRequired[int],
    'new_this_week': NotRequired[bool],
    'rank': NotRequired[int],
    'release': NotRequired[str],
    'release_id': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
    'theater_change': NotRequired[int],
    'theaters': NotRequired[int],
    'title_id': NotRequired[str],
    'title_path': NotRequired[str],
    'title_url': NotRequired[str],
    'total_gross': NotRequired[int],
    'total_gross_raw': NotRequired[str],
    'weeks': NotRequired[int],
}, total=False)

ModelBoxofficemojoTitleResponseDoc = TypedDict('ModelBoxofficemojoTitleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoTitleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoTitleResponse = TypedDict('ModelBoxofficemojoTitleResponse', {
    'fetched_at': NotRequired[str],
    'market_grosses': NotRequired[list[ModelBoxofficemojoMarketGrossTable]],
    'path': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'release_groups': NotRequired[list[ModelBoxofficemojoReleaseGroup]],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'title_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseGroup = TypedDict('ModelBoxofficemojoReleaseGroup', {
    'domestic': NotRequired[int],
    'domestic_raw': NotRequired[str],
    'international': NotRequired[int],
    'international_raw': NotRequired[str],
    'markets': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'rollout': NotRequired[str],
    'url': NotRequired[str],
    'worldwide': NotRequired[int],
    'worldwide_raw': NotRequired[str],
}, total=False)

ModelBoxofficemojoMarketGrossTable = TypedDict('ModelBoxofficemojoMarketGrossTable', {
    'markets': NotRequired[list[ModelBoxofficemojoMarketGross]],
    'region': NotRequired[str],
}, total=False)

ModelBoxofficemojoMarketGross = TypedDict('ModelBoxofficemojoMarketGross', {
    'gross_raw': NotRequired[str],
    'lifetime_gross': NotRequired[int],
    'market': NotRequired[str],
    'rank': NotRequired[int],
    'release_count': NotRequired[int],
}, total=False)

ModelBoxofficemojoShowdownsResponseDoc = TypedDict('ModelBoxofficemojoShowdownsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoShowdownsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoShowdownsResponse = TypedDict('ModelBoxofficemojoShowdownsResponse', {
    'fetched_at': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoShowdownRow]],
    'source_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoShowdownRow = TypedDict('ModelBoxofficemojoShowdownRow', {
    'name': NotRequired[str],
    'num_releases': NotRequired[int],
    'path': NotRequired[str],
    'showdown_id': NotRequired[str],
    'top_release': NotRequired[str],
    'top_release_gross': NotRequired[int],
    'top_release_gross_raw': NotRequired[str],
    'top_release_path': NotRequired[str],
    'top_release_url': NotRequired[str],
    'total_gross': NotRequired[int],
    'total_gross_raw': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBoxofficemojoShowdownResponseDoc = TypedDict('ModelBoxofficemojoShowdownResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoShowdownResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoShowdownResponse = TypedDict('ModelBoxofficemojoShowdownResponse', {
    'fetched_at': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'releases': NotRequired[list[ModelBoxofficemojoShowdownRelease]],
    'showdown_id': NotRequired[str],
    'source_url': NotRequired[str],
    'summary': NotRequired[ModelBoxofficemojoShowdownSummary],
    'url': NotRequired[str],
}, total=False)

ModelBoxofficemojoShowdownSummary = TypedDict('ModelBoxofficemojoShowdownSummary', {
    'highest_opening_release': NotRequired[str],
    'highest_opening_weekend': NotRequired[int],
    'release_count': NotRequired[int],
    'top_domestic_gross': NotRequired[int],
    'top_domestic_release': NotRequired[str],
    'top_worldwide_gross': NotRequired[int],
    'top_worldwide_release': NotRequired[str],
    'total_domestic_gross': NotRequired[int],
    'total_worldwide_gross': NotRequired[int],
}, total=False)

ModelBoxofficemojoShowdownRelease = TypedDict('ModelBoxofficemojoShowdownRelease', {
    'close_date': NotRequired[str],
    'distributor': NotRequired[str],
    'domestic_gross': NotRequired[int],
    'domestic_gross_raw': NotRequired[str],
    'domestic_share': NotRequired[float],
    'foreign_gross': NotRequired[int],
    'foreign_gross_raw': NotRequired[str],
    'foreign_share': NotRequired[float],
    'genre': NotRequired[str],
    'gross_to_date': NotRequired[int],
    'gross_to_date_raw': NotRequired[str],
    'mpa_rating': NotRequired[str],
    'opening_share': NotRequired[float],
    'opening_weekend': NotRequired[int],
    'opening_weekend_raw': NotRequired[str],
    'production_budget': NotRequired[int],
    'production_budget_raw': NotRequired[str],
    'release': NotRequired[str],
    'release_date': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
    'running_time': NotRequired[str],
    'weekends_at_number_one': NotRequired[int],
    'weekends_in_top_ten': NotRequired[int],
    'widest_release': NotRequired[int],
    'worldwide_gross': NotRequired[int],
    'worldwide_gross_raw': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseGroupResponseDoc = TypedDict('ModelBoxofficemojoReleaseGroupResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoReleaseGroupResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseGroupResponse = TypedDict('ModelBoxofficemojoReleaseGroupResponse', {
    'fetched_at': NotRequired[str],
    'path': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'regions': NotRequired[list[ModelBoxofficemojoReleaseGroupRegionTable]],
    'release_group_id': NotRequired[str],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
    'title_id': NotRequired[str],
    'title_path': NotRequired[str],
    'title_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseGroupRegionTable = TypedDict('ModelBoxofficemojoReleaseGroupRegionTable', {
    'markets': NotRequired[list[ModelBoxofficemojoReleaseGroupMarketRow]],
    'region': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseGroupMarketRow = TypedDict('ModelBoxofficemojoReleaseGroupMarketRow', {
    'gross': NotRequired[int],
    'gross_raw': NotRequired[str],
    'market': NotRequired[str],
    'opening': NotRequired[int],
    'opening_raw': NotRequired[str],
    'release_date': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseResponseDoc = TypedDict('ModelBoxofficemojoReleaseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoReleaseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseResponse = TypedDict('ModelBoxofficemojoReleaseResponse', {
    'daily_grosses': NotRequired[list[ModelBoxofficemojoReleaseDailyRow]],
    'fetched_at': NotRequired[str],
    'path': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'release_id': NotRequired[str],
    'source_url': NotRequired[str],
    'summary': NotRequired[ModelBoxofficemojoReleaseSummary],
    'title': NotRequired[str],
    'title_id': NotRequired[str],
    'title_path': NotRequired[str],
    'title_url': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseSummary = TypedDict('ModelBoxofficemojoReleaseSummary', {
    'budget': NotRequired[int],
    'budget_raw': NotRequired[str],
    'distributor': NotRequired[str],
    'genres': NotRequired[str],
    'mpaa': NotRequired[str],
    'opening': NotRequired[int],
    'opening_raw': NotRequired[str],
    'opening_theaters': NotRequired[int],
    'release_date': NotRequired[str],
    'running_time': NotRequired[str],
    'widest_release': NotRequired[int],
    'widest_release_raw': NotRequired[str],
}, total=False)

ModelBoxofficemojoReleaseDailyRow = TypedDict('ModelBoxofficemojoReleaseDailyRow', {
    'average': NotRequired[int],
    'average_raw': NotRequired[str],
    'daily_gross': NotRequired[int],
    'daily_gross_raw': NotRequired[str],
    'date': NotRequired[str],
    'day': NotRequired[int],
    'day_change': NotRequired[float],
    'day_of_week': NotRequired[str],
    'estimated': NotRequired[bool],
    'rank': NotRequired[int],
    'theater_change': NotRequired[int],
    'theaters': NotRequired[int],
    'total_gross': NotRequired[int],
    'total_gross_raw': NotRequired[str],
    'week_change': NotRequired[float],
}, total=False)

ModelBoxofficemojoLifetimeGrossesResponseDoc = TypedDict('ModelBoxofficemojoLifetimeGrossesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoLifetimeGrossesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoLifetimeGrossesResponse = TypedDict('ModelBoxofficemojoLifetimeGrossesResponse', {
    'area': NotRequired[str],
    'fetched_at': NotRequired[str],
    'offset': NotRequired[int],
    'public_page_derived': NotRequired[bool],
    'range': NotRequired[str],
    'results': NotRequired[list[ModelBoxofficemojoLifetimeGrossRow]],
    'source_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoLifetimeGrossRow = TypedDict('ModelBoxofficemojoLifetimeGrossRow', {
    'lifetime_gross': NotRequired[int],
    'lifetime_gross_raw': NotRequired[str],
    'rank': NotRequired[int],
    'title': NotRequired[str],
    'title_id': NotRequired[str],
    'title_path': NotRequired[str],
    'title_url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelBoxofficemojoTaxonomyListResponseDoc = TypedDict('ModelBoxofficemojoTaxonomyListResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoTaxonomyListResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoTaxonomyListResponse = TypedDict('ModelBoxofficemojoTaxonomyListResponse', {
    'fetched_at': NotRequired[str],
    'kind': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoTaxonomyListRow]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoTaxonomyListRow = TypedDict('ModelBoxofficemojoTaxonomyListRow', {
    'id': NotRequired[str],
    'lifetime_gross': NotRequired[int],
    'lifetime_gross_raw': NotRequired[str],
    'name': NotRequired[str],
    'path': NotRequired[str],
    'rank': NotRequired[int],
    'releases': NotRequired[int],
    'top_release': NotRequired[str],
    'top_release_gross': NotRequired[int],
    'top_release_gross_raw': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelBoxofficemojoTaxonomyDetailResponseDoc = TypedDict('ModelBoxofficemojoTaxonomyDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoTaxonomyDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoTaxonomyDetailResponse = TypedDict('ModelBoxofficemojoTaxonomyDetailResponse', {
    'fetched_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'id': NotRequired[str],
    'kind': NotRequired[str],
    'name': NotRequired[str],
    'offset': NotRequired[int],
    'path': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoTaxonomyMovieRow]],
    'sort': NotRequired[str],
    'sort_dir': NotRequired[str],
    'source_url': NotRequired[str],
    'summary': NotRequired[ModelBoxofficemojoTaxonomySummary],
    'url': NotRequired[str],
}, total=False)

ModelBoxofficemojoTaxonomySummary = TypedDict('ModelBoxofficemojoTaxonomySummary', {
    'movie_count': NotRequired[int],
    'top_distributor': NotRequired[str],
    'top_release': NotRequired[str],
    'top_release_gross': NotRequired[int],
    'total_gross': NotRequired[int],
}, total=False)

ModelBoxofficemojoTaxonomyMovieRow = TypedDict('ModelBoxofficemojoTaxonomyMovieRow', {
    'distributor': NotRequired[str],
    'lifetime_gross': NotRequired[int],
    'lifetime_gross_raw': NotRequired[str],
    'max_theaters': NotRequired[int],
    'open_theaters': NotRequired[int],
    'opening': NotRequired[int],
    'opening_raw': NotRequired[str],
    'rank': NotRequired[int],
    'release': NotRequired[str],
    'release_date': NotRequired[str],
    'release_id': NotRequired[str],
    'release_note': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
    'title_id': NotRequired[str],
    'title_path': NotRequired[str],
    'title_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoDomesticDateResponseDoc = TypedDict('ModelBoxofficemojoDomesticDateResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoDomesticDateResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoDomesticDateResponse = TypedDict('ModelBoxofficemojoDomesticDateResponse', {
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoDomesticDateRow]],
    'source_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoDomesticDateRow = TypedDict('ModelBoxofficemojoDomesticDateRow', {
    'average': NotRequired[int],
    'average_raw': NotRequired[str],
    'daily_gross': NotRequired[int],
    'daily_gross_raw': NotRequired[str],
    'day_change': NotRequired[float],
    'days': NotRequired[int],
    'distributor': NotRequired[str],
    'rank': NotRequired[int],
    'release': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
    'theaters': NotRequired[int],
    'total_gross': NotRequired[int],
    'total_gross_raw': NotRequired[str],
    'week_change': NotRequired[float],
    'yesterday_rank': NotRequired[int],
}, total=False)

ModelBoxofficemojoCalendarDateResponseDoc = TypedDict('ModelBoxofficemojoCalendarDateResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoCalendarDateResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoCalendarDateResponse = TypedDict('ModelBoxofficemojoCalendarDateResponse', {
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoCalendarReleaseRow]],
    'source_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoCalendarReleaseRow = TypedDict('ModelBoxofficemojoCalendarReleaseRow', {
    'cast': NotRequired[list[str]],
    'distributor': NotRequired[str],
    'genres': NotRequired[list[str]],
    'image_hi_res_url': NotRequired[str],
    'image_url': NotRequired[str],
    'release': NotRequired[str],
    'release_id': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
    'scale': NotRequired[str],
    'title_id': NotRequired[str],
    'title_path': NotRequired[str],
    'title_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoCalendarChangesResponseDoc = TypedDict('ModelBoxofficemojoCalendarChangesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoCalendarChangesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoCalendarChangesResponse = TypedDict('ModelBoxofficemojoCalendarChangesResponse', {
    'fetched_at': NotRequired[str],
    'offset': NotRequired[int],
    'public_page_derived': NotRequired[bool],
    'range': NotRequired[str],
    'results': NotRequired[list[ModelBoxofficemojoCalendarChangeDay]],
    'source_url': NotRequired[str],
}, total=False)

ModelBoxofficemojoCalendarChangeDay = TypedDict('ModelBoxofficemojoCalendarChangeDay', {
    'change_date': NotRequired[str],
    'changes': NotRequired[list[ModelBoxofficemojoCalendarChangeRow]],
}, total=False)

ModelBoxofficemojoCalendarChangeRow = TypedDict('ModelBoxofficemojoCalendarChangeRow', {
    'distributor': NotRequired[str],
    'new_date': NotRequired[str],
    'new_date_path': NotRequired[str],
    'new_date_url': NotRequired[str],
    'old_date': NotRequired[str],
    'old_date_path': NotRequired[str],
    'old_date_url': NotRequired[str],
    'release': NotRequired[str],
    'release_path': NotRequired[str],
    'release_url': NotRequired[str],
    'scale': NotRequired[str],
}, total=False)

ModelBoxofficemojoCalendarResponseDoc = TypedDict('ModelBoxofficemojoCalendarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelBoxofficemojoCalendarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelBoxofficemojoCalendarResponse = TypedDict('ModelBoxofficemojoCalendarResponse', {
    'fetched_at': NotRequired[str],
    'month': NotRequired[int],
    'public_page_derived': NotRequired[bool],
    'results': NotRequired[list[ModelBoxofficemojoCalendarDateRows]],
    'source_url': NotRequired[str],
    'year': NotRequired[int],
}, total=False)

ModelBoxofficemojoCalendarDateRows = TypedDict('ModelBoxofficemojoCalendarDateRows', {
    'date': NotRequired[str],
    'releases': NotRequired[list[ModelBoxofficemojoCalendarReleaseRow]],
}, total=False)

BoxofficemojoBrandResponse = ModelBoxofficemojoTaxonomyDetailResponseDoc
BoxofficemojoBrandParams = TypedDict('BoxofficemojoBrandParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoBrandsResponse = ModelBoxofficemojoTaxonomyListResponseDoc
BoxofficemojoBrandsParams = TypedDict('BoxofficemojoBrandsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['totalGross', 'numReleases', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoCalendarResponse = ModelBoxofficemojoCalendarResponseDoc
BoxofficemojoCalendarParams = TypedDict('BoxofficemojoCalendarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[int],
    'month': Required[int],
}, total=False)

BoxofficemojoCalendarChangesResponse = ModelBoxofficemojoCalendarChangesResponseDoc
BoxofficemojoCalendarChangesParams = TypedDict('BoxofficemojoCalendarChangesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoCalendarDateResponse = ModelBoxofficemojoCalendarDateResponseDoc
BoxofficemojoCalendarDateParams = TypedDict('BoxofficemojoCalendarDateParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': Required[str],
}, total=False)

BoxofficemojoDateDomesticResponse = ModelBoxofficemojoDomesticDateResponseDoc
BoxofficemojoDateDomesticParams = TypedDict('BoxofficemojoDateDomesticParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': Required[str],
}, total=False)

BoxofficemojoFranchiseResponse = ModelBoxofficemojoTaxonomyDetailResponseDoc
BoxofficemojoFranchiseParams = TypedDict('BoxofficemojoFranchiseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoFranchisesResponse = ModelBoxofficemojoTaxonomyListResponseDoc
BoxofficemojoFranchisesParams = TypedDict('BoxofficemojoFranchisesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['totalGross', 'numReleases', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoGenreResponse = ModelBoxofficemojoTaxonomyDetailResponseDoc
BoxofficemojoGenreParams = TypedDict('BoxofficemojoGenreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoGenresResponse = ModelBoxofficemojoTaxonomyListResponseDoc
BoxofficemojoGenresParams = TypedDict('BoxofficemojoGenresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['totalGross', 'numTitles', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoLifetimeGrossesResponse = ModelBoxofficemojoLifetimeGrossesResponseDoc
BoxofficemojoLifetimeGrossesParams = TypedDict('BoxofficemojoLifetimeGrossesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'area': NotRequired[Literal['worldwide', 'domestic']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoReleaseResponse = ModelBoxofficemojoReleaseResponseDoc
BoxofficemojoReleaseParams = TypedDict('BoxofficemojoReleaseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoReleaseGroupResponse = ModelBoxofficemojoReleaseGroupResponseDoc
BoxofficemojoReleaseGroupParams = TypedDict('BoxofficemojoReleaseGroupParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoShowdownResponse = ModelBoxofficemojoShowdownResponseDoc
BoxofficemojoShowdownParams = TypedDict('BoxofficemojoShowdownParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoShowdownsResponse = ModelBoxofficemojoShowdownsResponseDoc
BoxofficemojoShowdownsParams = TypedDict('BoxofficemojoShowdownsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

BoxofficemojoTitleResponse = ModelBoxofficemojoTitleResponseDoc
BoxofficemojoTitleParams = TypedDict('BoxofficemojoTitleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoWeekendDomesticResponse = ModelBoxofficemojoDomesticWeekendResponseDoc
BoxofficemojoWeekendDomesticParams = TypedDict('BoxofficemojoWeekendDomesticParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticByDistributorResponse = ModelBoxofficemojoWeekendDistributorResponseDoc
BoxofficemojoWeekendDomesticByDistributorParams = TypedDict('BoxofficemojoWeekendDomesticByDistributorParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticEstimatesResponse = ModelBoxofficemojoWeekendEstimatesResponseDoc
BoxofficemojoWeekendDomesticEstimatesParams = TypedDict('BoxofficemojoWeekendDomesticEstimatesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoYearDomesticResponse = ModelBoxofficemojoDomesticYearResponseDoc
BoxofficemojoYearDomesticParams = TypedDict('BoxofficemojoYearDomesticParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[int],
}, total=False)

BoxofficemojoYearWorldwideResponse = ModelBoxofficemojoWorldwideYearResponseDoc
BoxofficemojoYearWorldwideParams = TypedDict('BoxofficemojoYearWorldwideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': Required[int],
}, total=False)

class BoxofficemojoGroup:
    @overload
    def brand(self, **params: Unpack[BoxofficemojoBrandStreamParams]) -> BinaryIO: ...
    @overload
    def brand(self, **params: Unpack[BoxofficemojoBrandTextResponseParams]) -> str: ...
    @overload
    def brand(self, **params: Unpack[BoxofficemojoBrandDefaultParams]) -> BoxofficemojoBrandResponse: ...
    @overload
    def brands(self, **params: Unpack[BoxofficemojoBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[BoxofficemojoBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[BoxofficemojoBrandsDefaultParams]) -> BoxofficemojoBrandsResponse: ...
    @overload
    def calendar(self, **params: Unpack[BoxofficemojoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[BoxofficemojoCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[BoxofficemojoCalendarDefaultParams]) -> BoxofficemojoCalendarResponse: ...
    @overload
    def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesStreamParams]) -> BinaryIO: ...
    @overload
    def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesTextResponseParams]) -> str: ...
    @overload
    def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesDefaultParams]) -> BoxofficemojoCalendarChangesResponse: ...
    @overload
    def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateStreamParams]) -> BinaryIO: ...
    @overload
    def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateTextResponseParams]) -> str: ...
    @overload
    def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateDefaultParams]) -> BoxofficemojoCalendarDateResponse: ...
    @overload
    def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticStreamParams]) -> BinaryIO: ...
    @overload
    def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticTextResponseParams]) -> str: ...
    @overload
    def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticDefaultParams]) -> BoxofficemojoDateDomesticResponse: ...
    @overload
    def franchise(self, **params: Unpack[BoxofficemojoFranchiseStreamParams]) -> BinaryIO: ...
    @overload
    def franchise(self, **params: Unpack[BoxofficemojoFranchiseTextResponseParams]) -> str: ...
    @overload
    def franchise(self, **params: Unpack[BoxofficemojoFranchiseDefaultParams]) -> BoxofficemojoFranchiseResponse: ...
    @overload
    def franchises(self, **params: Unpack[BoxofficemojoFranchisesStreamParams]) -> BinaryIO: ...
    @overload
    def franchises(self, **params: Unpack[BoxofficemojoFranchisesTextResponseParams]) -> str: ...
    @overload
    def franchises(self, **params: Unpack[BoxofficemojoFranchisesDefaultParams]) -> BoxofficemojoFranchisesResponse: ...
    @overload
    def genre(self, **params: Unpack[BoxofficemojoGenreStreamParams]) -> BinaryIO: ...
    @overload
    def genre(self, **params: Unpack[BoxofficemojoGenreTextResponseParams]) -> str: ...
    @overload
    def genre(self, **params: Unpack[BoxofficemojoGenreDefaultParams]) -> BoxofficemojoGenreResponse: ...
    @overload
    def genres(self, **params: Unpack[BoxofficemojoGenresStreamParams]) -> BinaryIO: ...
    @overload
    def genres(self, **params: Unpack[BoxofficemojoGenresTextResponseParams]) -> str: ...
    @overload
    def genres(self, **params: Unpack[BoxofficemojoGenresDefaultParams]) -> BoxofficemojoGenresResponse: ...
    @overload
    def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesStreamParams]) -> BinaryIO: ...
    @overload
    def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesTextResponseParams]) -> str: ...
    @overload
    def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesDefaultParams]) -> BoxofficemojoLifetimeGrossesResponse: ...
    @overload
    def release(self, **params: Unpack[BoxofficemojoReleaseStreamParams]) -> BinaryIO: ...
    @overload
    def release(self, **params: Unpack[BoxofficemojoReleaseTextResponseParams]) -> str: ...
    @overload
    def release(self, **params: Unpack[BoxofficemojoReleaseDefaultParams]) -> BoxofficemojoReleaseResponse: ...
    @overload
    def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupStreamParams]) -> BinaryIO: ...
    @overload
    def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupTextResponseParams]) -> str: ...
    @overload
    def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupDefaultParams]) -> BoxofficemojoReleaseGroupResponse: ...
    @overload
    def showdown(self, **params: Unpack[BoxofficemojoShowdownStreamParams]) -> BinaryIO: ...
    @overload
    def showdown(self, **params: Unpack[BoxofficemojoShowdownTextResponseParams]) -> str: ...
    @overload
    def showdown(self, **params: Unpack[BoxofficemojoShowdownDefaultParams]) -> BoxofficemojoShowdownResponse: ...
    @overload
    def showdowns(self, **params: Unpack[BoxofficemojoShowdownsStreamParams]) -> BinaryIO: ...
    @overload
    def showdowns(self, **params: Unpack[BoxofficemojoShowdownsTextResponseParams]) -> str: ...
    @overload
    def showdowns(self, **params: Unpack[BoxofficemojoShowdownsDefaultParams]) -> BoxofficemojoShowdownsResponse: ...
    @overload
    def title(self, **params: Unpack[BoxofficemojoTitleStreamParams]) -> BinaryIO: ...
    @overload
    def title(self, **params: Unpack[BoxofficemojoTitleTextResponseParams]) -> str: ...
    @overload
    def title(self, **params: Unpack[BoxofficemojoTitleDefaultParams]) -> BoxofficemojoTitleResponse: ...
    @overload
    def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticStreamParams]) -> BinaryIO: ...
    @overload
    def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticTextResponseParams]) -> str: ...
    @overload
    def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticDefaultParams]) -> BoxofficemojoWeekendDomesticResponse: ...
    @overload
    def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorStreamParams]) -> BinaryIO: ...
    @overload
    def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorTextResponseParams]) -> str: ...
    @overload
    def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorDefaultParams]) -> BoxofficemojoWeekendDomesticByDistributorResponse: ...
    @overload
    def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesStreamParams]) -> BinaryIO: ...
    @overload
    def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesTextResponseParams]) -> str: ...
    @overload
    def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesDefaultParams]) -> BoxofficemojoWeekendDomesticEstimatesResponse: ...
    @overload
    def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticStreamParams]) -> BinaryIO: ...
    @overload
    def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticTextResponseParams]) -> str: ...
    @overload
    def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticDefaultParams]) -> BoxofficemojoYearDomesticResponse: ...
    @overload
    def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideStreamParams]) -> BinaryIO: ...
    @overload
    def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideTextResponseParams]) -> str: ...
    @overload
    def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideDefaultParams]) -> BoxofficemojoYearWorldwideResponse: ...

OperationId = Literal[
    'boxofficemojo-brand',
    'boxofficemojo-brands',
    'boxofficemojo-calendar',
    'boxofficemojo-calendar-changes',
    'boxofficemojo-calendar-date',
    'boxofficemojo-date-domestic',
    'boxofficemojo-franchise',
    'boxofficemojo-franchises',
    'boxofficemojo-genre',
    'boxofficemojo-genres',
    'boxofficemojo-lifetime-grosses',
    'boxofficemojo-release',
    'boxofficemojo-release-group',
    'boxofficemojo-showdown',
    'boxofficemojo-showdowns',
    'boxofficemojo-title',
    'boxofficemojo-weekend-domestic',
    'boxofficemojo-weekend-domestic-by-distributor',
    'boxofficemojo-weekend-domestic-estimates',
    'boxofficemojo-year-domestic',
    'boxofficemojo-year-worldwide',
]

class CrawloraClient:
    boxofficemojo: BoxofficemojoGroup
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
        operation_id: Literal['boxofficemojo-brand'],
        params: BoxofficemojoBrandParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoBrandResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-brands'],
        params: BoxofficemojoBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoBrandsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-calendar'],
        params: BoxofficemojoCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoCalendarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-calendar-changes'],
        params: BoxofficemojoCalendarChangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoCalendarChangesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-calendar-date'],
        params: BoxofficemojoCalendarDateParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoCalendarDateResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-date-domestic'],
        params: BoxofficemojoDateDomesticParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoDateDomesticResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-franchise'],
        params: BoxofficemojoFranchiseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoFranchiseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-franchises'],
        params: BoxofficemojoFranchisesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoFranchisesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-genre'],
        params: BoxofficemojoGenreParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoGenreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-genres'],
        params: BoxofficemojoGenresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoGenresResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-lifetime-grosses'],
        params: BoxofficemojoLifetimeGrossesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoLifetimeGrossesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-release'],
        params: BoxofficemojoReleaseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoReleaseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-release-group'],
        params: BoxofficemojoReleaseGroupParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoReleaseGroupResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-showdown'],
        params: BoxofficemojoShowdownParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoShowdownResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-showdowns'],
        params: BoxofficemojoShowdownsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoShowdownsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-title'],
        params: BoxofficemojoTitleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoTitleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-weekend-domestic'],
        params: BoxofficemojoWeekendDomesticParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoWeekendDomesticResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-weekend-domestic-by-distributor'],
        params: BoxofficemojoWeekendDomesticByDistributorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoWeekendDomesticByDistributorResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-weekend-domestic-estimates'],
        params: BoxofficemojoWeekendDomesticEstimatesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoWeekendDomesticEstimatesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-year-domestic'],
        params: BoxofficemojoYearDomesticParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoYearDomesticResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['boxofficemojo-year-worldwide'],
        params: BoxofficemojoYearWorldwideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoYearWorldwideResponse: ...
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
        operation_id: Literal['boxofficemojo-brand'],
        params: BoxofficemojoBrandParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoBrandResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-brands'],
        params: BoxofficemojoBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoBrandsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-calendar'],
        params: BoxofficemojoCalendarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoCalendarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-calendar-changes'],
        params: BoxofficemojoCalendarChangesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoCalendarChangesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-calendar-date'],
        params: BoxofficemojoCalendarDateParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoCalendarDateResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-date-domestic'],
        params: BoxofficemojoDateDomesticParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoDateDomesticResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-franchise'],
        params: BoxofficemojoFranchiseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoFranchiseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-franchises'],
        params: BoxofficemojoFranchisesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoFranchisesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-genre'],
        params: BoxofficemojoGenreParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoGenreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-genres'],
        params: BoxofficemojoGenresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoGenresResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-lifetime-grosses'],
        params: BoxofficemojoLifetimeGrossesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoLifetimeGrossesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-release'],
        params: BoxofficemojoReleaseParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoReleaseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-release-group'],
        params: BoxofficemojoReleaseGroupParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoReleaseGroupResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-showdown'],
        params: BoxofficemojoShowdownParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoShowdownResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-showdowns'],
        params: BoxofficemojoShowdownsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoShowdownsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-title'],
        params: BoxofficemojoTitleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoTitleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-weekend-domestic'],
        params: BoxofficemojoWeekendDomesticParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoWeekendDomesticResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-weekend-domestic-by-distributor'],
        params: BoxofficemojoWeekendDomesticByDistributorParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoWeekendDomesticByDistributorResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-weekend-domestic-estimates'],
        params: BoxofficemojoWeekendDomesticEstimatesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoWeekendDomesticEstimatesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-year-domestic'],
        params: BoxofficemojoYearDomesticParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoYearDomesticResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['boxofficemojo-year-worldwide'],
        params: BoxofficemojoYearWorldwideParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> BoxofficemojoYearWorldwideResponse: ...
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

class BoxOfficeMojoClient(CrawloraClient):
    def __enter__(self) -> BoxOfficeMojoClient: ...
    @overload
    def brand(self, **params: Unpack[BoxofficemojoBrandStreamParams]) -> BinaryIO: ...
    @overload
    def brand(self, **params: Unpack[BoxofficemojoBrandTextResponseParams]) -> str: ...
    @overload
    def brand(self, **params: Unpack[BoxofficemojoBrandDefaultParams]) -> BoxofficemojoBrandResponse: ...
    @overload
    def brands(self, **params: Unpack[BoxofficemojoBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[BoxofficemojoBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[BoxofficemojoBrandsDefaultParams]) -> BoxofficemojoBrandsResponse: ...
    @overload
    def calendar(self, **params: Unpack[BoxofficemojoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    def calendar(self, **params: Unpack[BoxofficemojoCalendarTextResponseParams]) -> str: ...
    @overload
    def calendar(self, **params: Unpack[BoxofficemojoCalendarDefaultParams]) -> BoxofficemojoCalendarResponse: ...
    @overload
    def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesStreamParams]) -> BinaryIO: ...
    @overload
    def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesTextResponseParams]) -> str: ...
    @overload
    def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesDefaultParams]) -> BoxofficemojoCalendarChangesResponse: ...
    @overload
    def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateStreamParams]) -> BinaryIO: ...
    @overload
    def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateTextResponseParams]) -> str: ...
    @overload
    def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateDefaultParams]) -> BoxofficemojoCalendarDateResponse: ...
    @overload
    def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticStreamParams]) -> BinaryIO: ...
    @overload
    def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticTextResponseParams]) -> str: ...
    @overload
    def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticDefaultParams]) -> BoxofficemojoDateDomesticResponse: ...
    @overload
    def franchise(self, **params: Unpack[BoxofficemojoFranchiseStreamParams]) -> BinaryIO: ...
    @overload
    def franchise(self, **params: Unpack[BoxofficemojoFranchiseTextResponseParams]) -> str: ...
    @overload
    def franchise(self, **params: Unpack[BoxofficemojoFranchiseDefaultParams]) -> BoxofficemojoFranchiseResponse: ...
    @overload
    def franchises(self, **params: Unpack[BoxofficemojoFranchisesStreamParams]) -> BinaryIO: ...
    @overload
    def franchises(self, **params: Unpack[BoxofficemojoFranchisesTextResponseParams]) -> str: ...
    @overload
    def franchises(self, **params: Unpack[BoxofficemojoFranchisesDefaultParams]) -> BoxofficemojoFranchisesResponse: ...
    @overload
    def genre(self, **params: Unpack[BoxofficemojoGenreStreamParams]) -> BinaryIO: ...
    @overload
    def genre(self, **params: Unpack[BoxofficemojoGenreTextResponseParams]) -> str: ...
    @overload
    def genre(self, **params: Unpack[BoxofficemojoGenreDefaultParams]) -> BoxofficemojoGenreResponse: ...
    @overload
    def genres(self, **params: Unpack[BoxofficemojoGenresStreamParams]) -> BinaryIO: ...
    @overload
    def genres(self, **params: Unpack[BoxofficemojoGenresTextResponseParams]) -> str: ...
    @overload
    def genres(self, **params: Unpack[BoxofficemojoGenresDefaultParams]) -> BoxofficemojoGenresResponse: ...
    @overload
    def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesStreamParams]) -> BinaryIO: ...
    @overload
    def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesTextResponseParams]) -> str: ...
    @overload
    def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesDefaultParams]) -> BoxofficemojoLifetimeGrossesResponse: ...
    @overload
    def release(self, **params: Unpack[BoxofficemojoReleaseStreamParams]) -> BinaryIO: ...
    @overload
    def release(self, **params: Unpack[BoxofficemojoReleaseTextResponseParams]) -> str: ...
    @overload
    def release(self, **params: Unpack[BoxofficemojoReleaseDefaultParams]) -> BoxofficemojoReleaseResponse: ...
    @overload
    def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupStreamParams]) -> BinaryIO: ...
    @overload
    def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupTextResponseParams]) -> str: ...
    @overload
    def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupDefaultParams]) -> BoxofficemojoReleaseGroupResponse: ...
    @overload
    def showdown(self, **params: Unpack[BoxofficemojoShowdownStreamParams]) -> BinaryIO: ...
    @overload
    def showdown(self, **params: Unpack[BoxofficemojoShowdownTextResponseParams]) -> str: ...
    @overload
    def showdown(self, **params: Unpack[BoxofficemojoShowdownDefaultParams]) -> BoxofficemojoShowdownResponse: ...
    @overload
    def showdowns(self, **params: Unpack[BoxofficemojoShowdownsStreamParams]) -> BinaryIO: ...
    @overload
    def showdowns(self, **params: Unpack[BoxofficemojoShowdownsTextResponseParams]) -> str: ...
    @overload
    def showdowns(self, **params: Unpack[BoxofficemojoShowdownsDefaultParams]) -> BoxofficemojoShowdownsResponse: ...
    @overload
    def title(self, **params: Unpack[BoxofficemojoTitleStreamParams]) -> BinaryIO: ...
    @overload
    def title(self, **params: Unpack[BoxofficemojoTitleTextResponseParams]) -> str: ...
    @overload
    def title(self, **params: Unpack[BoxofficemojoTitleDefaultParams]) -> BoxofficemojoTitleResponse: ...
    @overload
    def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticStreamParams]) -> BinaryIO: ...
    @overload
    def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticTextResponseParams]) -> str: ...
    @overload
    def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticDefaultParams]) -> BoxofficemojoWeekendDomesticResponse: ...
    @overload
    def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorStreamParams]) -> BinaryIO: ...
    @overload
    def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorTextResponseParams]) -> str: ...
    @overload
    def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorDefaultParams]) -> BoxofficemojoWeekendDomesticByDistributorResponse: ...
    @overload
    def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesStreamParams]) -> BinaryIO: ...
    @overload
    def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesTextResponseParams]) -> str: ...
    @overload
    def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesDefaultParams]) -> BoxofficemojoWeekendDomesticEstimatesResponse: ...
    @overload
    def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticStreamParams]) -> BinaryIO: ...
    @overload
    def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticTextResponseParams]) -> str: ...
    @overload
    def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticDefaultParams]) -> BoxofficemojoYearDomesticResponse: ...
    @overload
    def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideStreamParams]) -> BinaryIO: ...
    @overload
    def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideTextResponseParams]) -> str: ...
    @overload
    def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideDefaultParams]) -> BoxofficemojoYearWorldwideResponse: ...

class AsyncBoxOfficeMojoClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncBoxOfficeMojoClient: ...
    boxofficemojo: _AsyncBoxofficemojoGroup
    @overload
    async def brand(self, **params: Unpack[BoxofficemojoBrandStreamParams]) -> BinaryIO: ...
    @overload
    async def brand(self, **params: Unpack[BoxofficemojoBrandTextResponseParams]) -> str: ...
    @overload
    async def brand(self, **params: Unpack[BoxofficemojoBrandDefaultParams]) -> BoxofficemojoBrandResponse: ...
    @overload
    async def brands(self, **params: Unpack[BoxofficemojoBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[BoxofficemojoBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[BoxofficemojoBrandsDefaultParams]) -> BoxofficemojoBrandsResponse: ...
    @overload
    async def calendar(self, **params: Unpack[BoxofficemojoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[BoxofficemojoCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[BoxofficemojoCalendarDefaultParams]) -> BoxofficemojoCalendarResponse: ...
    @overload
    async def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesTextResponseParams]) -> str: ...
    @overload
    async def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesDefaultParams]) -> BoxofficemojoCalendarChangesResponse: ...
    @overload
    async def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateTextResponseParams]) -> str: ...
    @overload
    async def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateDefaultParams]) -> BoxofficemojoCalendarDateResponse: ...
    @overload
    async def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticStreamParams]) -> BinaryIO: ...
    @overload
    async def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticTextResponseParams]) -> str: ...
    @overload
    async def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticDefaultParams]) -> BoxofficemojoDateDomesticResponse: ...
    @overload
    async def franchise(self, **params: Unpack[BoxofficemojoFranchiseStreamParams]) -> BinaryIO: ...
    @overload
    async def franchise(self, **params: Unpack[BoxofficemojoFranchiseTextResponseParams]) -> str: ...
    @overload
    async def franchise(self, **params: Unpack[BoxofficemojoFranchiseDefaultParams]) -> BoxofficemojoFranchiseResponse: ...
    @overload
    async def franchises(self, **params: Unpack[BoxofficemojoFranchisesStreamParams]) -> BinaryIO: ...
    @overload
    async def franchises(self, **params: Unpack[BoxofficemojoFranchisesTextResponseParams]) -> str: ...
    @overload
    async def franchises(self, **params: Unpack[BoxofficemojoFranchisesDefaultParams]) -> BoxofficemojoFranchisesResponse: ...
    @overload
    async def genre(self, **params: Unpack[BoxofficemojoGenreStreamParams]) -> BinaryIO: ...
    @overload
    async def genre(self, **params: Unpack[BoxofficemojoGenreTextResponseParams]) -> str: ...
    @overload
    async def genre(self, **params: Unpack[BoxofficemojoGenreDefaultParams]) -> BoxofficemojoGenreResponse: ...
    @overload
    async def genres(self, **params: Unpack[BoxofficemojoGenresStreamParams]) -> BinaryIO: ...
    @overload
    async def genres(self, **params: Unpack[BoxofficemojoGenresTextResponseParams]) -> str: ...
    @overload
    async def genres(self, **params: Unpack[BoxofficemojoGenresDefaultParams]) -> BoxofficemojoGenresResponse: ...
    @overload
    async def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesStreamParams]) -> BinaryIO: ...
    @overload
    async def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesTextResponseParams]) -> str: ...
    @overload
    async def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesDefaultParams]) -> BoxofficemojoLifetimeGrossesResponse: ...
    @overload
    async def release(self, **params: Unpack[BoxofficemojoReleaseStreamParams]) -> BinaryIO: ...
    @overload
    async def release(self, **params: Unpack[BoxofficemojoReleaseTextResponseParams]) -> str: ...
    @overload
    async def release(self, **params: Unpack[BoxofficemojoReleaseDefaultParams]) -> BoxofficemojoReleaseResponse: ...
    @overload
    async def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupStreamParams]) -> BinaryIO: ...
    @overload
    async def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupTextResponseParams]) -> str: ...
    @overload
    async def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupDefaultParams]) -> BoxofficemojoReleaseGroupResponse: ...
    @overload
    async def showdown(self, **params: Unpack[BoxofficemojoShowdownStreamParams]) -> BinaryIO: ...
    @overload
    async def showdown(self, **params: Unpack[BoxofficemojoShowdownTextResponseParams]) -> str: ...
    @overload
    async def showdown(self, **params: Unpack[BoxofficemojoShowdownDefaultParams]) -> BoxofficemojoShowdownResponse: ...
    @overload
    async def showdowns(self, **params: Unpack[BoxofficemojoShowdownsStreamParams]) -> BinaryIO: ...
    @overload
    async def showdowns(self, **params: Unpack[BoxofficemojoShowdownsTextResponseParams]) -> str: ...
    @overload
    async def showdowns(self, **params: Unpack[BoxofficemojoShowdownsDefaultParams]) -> BoxofficemojoShowdownsResponse: ...
    @overload
    async def title(self, **params: Unpack[BoxofficemojoTitleStreamParams]) -> BinaryIO: ...
    @overload
    async def title(self, **params: Unpack[BoxofficemojoTitleTextResponseParams]) -> str: ...
    @overload
    async def title(self, **params: Unpack[BoxofficemojoTitleDefaultParams]) -> BoxofficemojoTitleResponse: ...
    @overload
    async def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticStreamParams]) -> BinaryIO: ...
    @overload
    async def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticTextResponseParams]) -> str: ...
    @overload
    async def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticDefaultParams]) -> BoxofficemojoWeekendDomesticResponse: ...
    @overload
    async def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorStreamParams]) -> BinaryIO: ...
    @overload
    async def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorTextResponseParams]) -> str: ...
    @overload
    async def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorDefaultParams]) -> BoxofficemojoWeekendDomesticByDistributorResponse: ...
    @overload
    async def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesStreamParams]) -> BinaryIO: ...
    @overload
    async def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesTextResponseParams]) -> str: ...
    @overload
    async def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesDefaultParams]) -> BoxofficemojoWeekendDomesticEstimatesResponse: ...
    @overload
    async def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticStreamParams]) -> BinaryIO: ...
    @overload
    async def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticTextResponseParams]) -> str: ...
    @overload
    async def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticDefaultParams]) -> BoxofficemojoYearDomesticResponse: ...
    @overload
    async def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideStreamParams]) -> BinaryIO: ...
    @overload
    async def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideTextResponseParams]) -> str: ...
    @overload
    async def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideDefaultParams]) -> BoxofficemojoYearWorldwideResponse: ...

class _AsyncBoxofficemojoGroup:
    @overload
    async def brand(self, **params: Unpack[BoxofficemojoBrandStreamParams]) -> BinaryIO: ...
    @overload
    async def brand(self, **params: Unpack[BoxofficemojoBrandTextResponseParams]) -> str: ...
    @overload
    async def brand(self, **params: Unpack[BoxofficemojoBrandDefaultParams]) -> BoxofficemojoBrandResponse: ...
    @overload
    async def brands(self, **params: Unpack[BoxofficemojoBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[BoxofficemojoBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[BoxofficemojoBrandsDefaultParams]) -> BoxofficemojoBrandsResponse: ...
    @overload
    async def calendar(self, **params: Unpack[BoxofficemojoCalendarStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar(self, **params: Unpack[BoxofficemojoCalendarTextResponseParams]) -> str: ...
    @overload
    async def calendar(self, **params: Unpack[BoxofficemojoCalendarDefaultParams]) -> BoxofficemojoCalendarResponse: ...
    @overload
    async def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesTextResponseParams]) -> str: ...
    @overload
    async def calendar_changes(self, **params: Unpack[BoxofficemojoCalendarChangesDefaultParams]) -> BoxofficemojoCalendarChangesResponse: ...
    @overload
    async def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateStreamParams]) -> BinaryIO: ...
    @overload
    async def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateTextResponseParams]) -> str: ...
    @overload
    async def calendar_date(self, **params: Unpack[BoxofficemojoCalendarDateDefaultParams]) -> BoxofficemojoCalendarDateResponse: ...
    @overload
    async def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticStreamParams]) -> BinaryIO: ...
    @overload
    async def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticTextResponseParams]) -> str: ...
    @overload
    async def date_domestic(self, **params: Unpack[BoxofficemojoDateDomesticDefaultParams]) -> BoxofficemojoDateDomesticResponse: ...
    @overload
    async def franchise(self, **params: Unpack[BoxofficemojoFranchiseStreamParams]) -> BinaryIO: ...
    @overload
    async def franchise(self, **params: Unpack[BoxofficemojoFranchiseTextResponseParams]) -> str: ...
    @overload
    async def franchise(self, **params: Unpack[BoxofficemojoFranchiseDefaultParams]) -> BoxofficemojoFranchiseResponse: ...
    @overload
    async def franchises(self, **params: Unpack[BoxofficemojoFranchisesStreamParams]) -> BinaryIO: ...
    @overload
    async def franchises(self, **params: Unpack[BoxofficemojoFranchisesTextResponseParams]) -> str: ...
    @overload
    async def franchises(self, **params: Unpack[BoxofficemojoFranchisesDefaultParams]) -> BoxofficemojoFranchisesResponse: ...
    @overload
    async def genre(self, **params: Unpack[BoxofficemojoGenreStreamParams]) -> BinaryIO: ...
    @overload
    async def genre(self, **params: Unpack[BoxofficemojoGenreTextResponseParams]) -> str: ...
    @overload
    async def genre(self, **params: Unpack[BoxofficemojoGenreDefaultParams]) -> BoxofficemojoGenreResponse: ...
    @overload
    async def genres(self, **params: Unpack[BoxofficemojoGenresStreamParams]) -> BinaryIO: ...
    @overload
    async def genres(self, **params: Unpack[BoxofficemojoGenresTextResponseParams]) -> str: ...
    @overload
    async def genres(self, **params: Unpack[BoxofficemojoGenresDefaultParams]) -> BoxofficemojoGenresResponse: ...
    @overload
    async def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesStreamParams]) -> BinaryIO: ...
    @overload
    async def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesTextResponseParams]) -> str: ...
    @overload
    async def lifetime_grosses(self, **params: Unpack[BoxofficemojoLifetimeGrossesDefaultParams]) -> BoxofficemojoLifetimeGrossesResponse: ...
    @overload
    async def release(self, **params: Unpack[BoxofficemojoReleaseStreamParams]) -> BinaryIO: ...
    @overload
    async def release(self, **params: Unpack[BoxofficemojoReleaseTextResponseParams]) -> str: ...
    @overload
    async def release(self, **params: Unpack[BoxofficemojoReleaseDefaultParams]) -> BoxofficemojoReleaseResponse: ...
    @overload
    async def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupStreamParams]) -> BinaryIO: ...
    @overload
    async def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupTextResponseParams]) -> str: ...
    @overload
    async def release_group(self, **params: Unpack[BoxofficemojoReleaseGroupDefaultParams]) -> BoxofficemojoReleaseGroupResponse: ...
    @overload
    async def showdown(self, **params: Unpack[BoxofficemojoShowdownStreamParams]) -> BinaryIO: ...
    @overload
    async def showdown(self, **params: Unpack[BoxofficemojoShowdownTextResponseParams]) -> str: ...
    @overload
    async def showdown(self, **params: Unpack[BoxofficemojoShowdownDefaultParams]) -> BoxofficemojoShowdownResponse: ...
    @overload
    async def showdowns(self, **params: Unpack[BoxofficemojoShowdownsStreamParams]) -> BinaryIO: ...
    @overload
    async def showdowns(self, **params: Unpack[BoxofficemojoShowdownsTextResponseParams]) -> str: ...
    @overload
    async def showdowns(self, **params: Unpack[BoxofficemojoShowdownsDefaultParams]) -> BoxofficemojoShowdownsResponse: ...
    @overload
    async def title(self, **params: Unpack[BoxofficemojoTitleStreamParams]) -> BinaryIO: ...
    @overload
    async def title(self, **params: Unpack[BoxofficemojoTitleTextResponseParams]) -> str: ...
    @overload
    async def title(self, **params: Unpack[BoxofficemojoTitleDefaultParams]) -> BoxofficemojoTitleResponse: ...
    @overload
    async def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticStreamParams]) -> BinaryIO: ...
    @overload
    async def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticTextResponseParams]) -> str: ...
    @overload
    async def weekend_domestic(self, **params: Unpack[BoxofficemojoWeekendDomesticDefaultParams]) -> BoxofficemojoWeekendDomesticResponse: ...
    @overload
    async def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorStreamParams]) -> BinaryIO: ...
    @overload
    async def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorTextResponseParams]) -> str: ...
    @overload
    async def weekend_domestic_by_distributor(self, **params: Unpack[BoxofficemojoWeekendDomesticByDistributorDefaultParams]) -> BoxofficemojoWeekendDomesticByDistributorResponse: ...
    @overload
    async def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesStreamParams]) -> BinaryIO: ...
    @overload
    async def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesTextResponseParams]) -> str: ...
    @overload
    async def weekend_domestic_estimates(self, **params: Unpack[BoxofficemojoWeekendDomesticEstimatesDefaultParams]) -> BoxofficemojoWeekendDomesticEstimatesResponse: ...
    @overload
    async def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticStreamParams]) -> BinaryIO: ...
    @overload
    async def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticTextResponseParams]) -> str: ...
    @overload
    async def year_domestic(self, **params: Unpack[BoxofficemojoYearDomesticDefaultParams]) -> BoxofficemojoYearDomesticResponse: ...
    @overload
    async def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideStreamParams]) -> BinaryIO: ...
    @overload
    async def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideTextResponseParams]) -> str: ...
    @overload
    async def year_worldwide(self, **params: Unpack[BoxofficemojoYearWorldwideDefaultParams]) -> BoxofficemojoYearWorldwideResponse: ...

BoxofficemojoBrandDefaultParams = TypedDict('BoxofficemojoBrandDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoBrandTextResponseParams = TypedDict('BoxofficemojoBrandTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoBrandStreamParams = TypedDict('BoxofficemojoBrandStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoBrandsDefaultParams = TypedDict('BoxofficemojoBrandsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['totalGross', 'numReleases', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoBrandsTextResponseParams = TypedDict('BoxofficemojoBrandsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['totalGross', 'numReleases', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoBrandsStreamParams = TypedDict('BoxofficemojoBrandsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['totalGross', 'numReleases', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoCalendarDefaultParams = TypedDict('BoxofficemojoCalendarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[int],
    'month': Required[int],
}, total=False)

BoxofficemojoCalendarTextResponseParams = TypedDict('BoxofficemojoCalendarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[int],
    'month': Required[int],
}, total=False)

BoxofficemojoCalendarStreamParams = TypedDict('BoxofficemojoCalendarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[int],
    'month': Required[int],
}, total=False)

BoxofficemojoCalendarChangesDefaultParams = TypedDict('BoxofficemojoCalendarChangesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoCalendarChangesTextResponseParams = TypedDict('BoxofficemojoCalendarChangesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoCalendarChangesStreamParams = TypedDict('BoxofficemojoCalendarChangesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoCalendarDateDefaultParams = TypedDict('BoxofficemojoCalendarDateDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': Required[str],
}, total=False)

BoxofficemojoCalendarDateTextResponseParams = TypedDict('BoxofficemojoCalendarDateTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': Required[str],
}, total=False)

BoxofficemojoCalendarDateStreamParams = TypedDict('BoxofficemojoCalendarDateStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': Required[str],
}, total=False)

BoxofficemojoDateDomesticDefaultParams = TypedDict('BoxofficemojoDateDomesticDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': Required[str],
}, total=False)

BoxofficemojoDateDomesticTextResponseParams = TypedDict('BoxofficemojoDateDomesticTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': Required[str],
}, total=False)

BoxofficemojoDateDomesticStreamParams = TypedDict('BoxofficemojoDateDomesticStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': Required[str],
}, total=False)

BoxofficemojoFranchiseDefaultParams = TypedDict('BoxofficemojoFranchiseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoFranchiseTextResponseParams = TypedDict('BoxofficemojoFranchiseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoFranchiseStreamParams = TypedDict('BoxofficemojoFranchiseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoFranchisesDefaultParams = TypedDict('BoxofficemojoFranchisesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['totalGross', 'numReleases', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoFranchisesTextResponseParams = TypedDict('BoxofficemojoFranchisesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['totalGross', 'numReleases', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoFranchisesStreamParams = TypedDict('BoxofficemojoFranchisesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['totalGross', 'numReleases', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoGenreDefaultParams = TypedDict('BoxofficemojoGenreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoGenreTextResponseParams = TypedDict('BoxofficemojoGenreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoGenreStreamParams = TypedDict('BoxofficemojoGenreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
    'sort': NotRequired[Literal['grossToDate', 'maxNumTheaters', 'openingWeekendGross', 'openingNumTheaters', 'releaseDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoGenresDefaultParams = TypedDict('BoxofficemojoGenresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['totalGross', 'numTitles', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoGenresTextResponseParams = TypedDict('BoxofficemojoGenresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['totalGross', 'numTitles', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoGenresStreamParams = TypedDict('BoxofficemojoGenresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['totalGross', 'numTitles', 'grossToDate']],
    'sortDir': NotRequired[Literal['asc', 'desc']],
}, total=False)

BoxofficemojoLifetimeGrossesDefaultParams = TypedDict('BoxofficemojoLifetimeGrossesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'area': NotRequired[Literal['worldwide', 'domestic']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoLifetimeGrossesTextResponseParams = TypedDict('BoxofficemojoLifetimeGrossesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'area': NotRequired[Literal['worldwide', 'domestic']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoLifetimeGrossesStreamParams = TypedDict('BoxofficemojoLifetimeGrossesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'area': NotRequired[Literal['worldwide', 'domestic']],
    'offset': NotRequired[int],
}, total=False)

BoxofficemojoReleaseDefaultParams = TypedDict('BoxofficemojoReleaseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoReleaseTextResponseParams = TypedDict('BoxofficemojoReleaseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoReleaseStreamParams = TypedDict('BoxofficemojoReleaseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoReleaseGroupDefaultParams = TypedDict('BoxofficemojoReleaseGroupDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoReleaseGroupTextResponseParams = TypedDict('BoxofficemojoReleaseGroupTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoReleaseGroupStreamParams = TypedDict('BoxofficemojoReleaseGroupStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoShowdownDefaultParams = TypedDict('BoxofficemojoShowdownDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoShowdownTextResponseParams = TypedDict('BoxofficemojoShowdownTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoShowdownStreamParams = TypedDict('BoxofficemojoShowdownStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoShowdownsDefaultParams = TypedDict('BoxofficemojoShowdownsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

BoxofficemojoShowdownsTextResponseParams = TypedDict('BoxofficemojoShowdownsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

BoxofficemojoShowdownsStreamParams = TypedDict('BoxofficemojoShowdownsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

BoxofficemojoTitleDefaultParams = TypedDict('BoxofficemojoTitleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoTitleTextResponseParams = TypedDict('BoxofficemojoTitleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoTitleStreamParams = TypedDict('BoxofficemojoTitleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': NotRequired[str],
    'path': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

BoxofficemojoWeekendDomesticDefaultParams = TypedDict('BoxofficemojoWeekendDomesticDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticTextResponseParams = TypedDict('BoxofficemojoWeekendDomesticTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticStreamParams = TypedDict('BoxofficemojoWeekendDomesticStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticByDistributorDefaultParams = TypedDict('BoxofficemojoWeekendDomesticByDistributorDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticByDistributorTextResponseParams = TypedDict('BoxofficemojoWeekendDomesticByDistributorTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticByDistributorStreamParams = TypedDict('BoxofficemojoWeekendDomesticByDistributorStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticEstimatesDefaultParams = TypedDict('BoxofficemojoWeekendDomesticEstimatesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticEstimatesTextResponseParams = TypedDict('BoxofficemojoWeekendDomesticEstimatesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoWeekendDomesticEstimatesStreamParams = TypedDict('BoxofficemojoWeekendDomesticEstimatesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[int],
    'week': Required[int],
}, total=False)

BoxofficemojoYearDomesticDefaultParams = TypedDict('BoxofficemojoYearDomesticDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[int],
}, total=False)

BoxofficemojoYearDomesticTextResponseParams = TypedDict('BoxofficemojoYearDomesticTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[int],
}, total=False)

BoxofficemojoYearDomesticStreamParams = TypedDict('BoxofficemojoYearDomesticStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[int],
}, total=False)

BoxofficemojoYearWorldwideDefaultParams = TypedDict('BoxofficemojoYearWorldwideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': Required[int],
}, total=False)

BoxofficemojoYearWorldwideTextResponseParams = TypedDict('BoxofficemojoYearWorldwideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': Required[int],
}, total=False)

BoxofficemojoYearWorldwideStreamParams = TypedDict('BoxofficemojoYearWorldwideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': Required[int],
}, total=False)
