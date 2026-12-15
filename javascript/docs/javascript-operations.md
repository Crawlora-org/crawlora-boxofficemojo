# Crawlora Box Office Mojo JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `21`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| boxofficemojo | `boxofficemojo.brand` | `boxofficemojo-brand` | `GET /boxofficemojo/brand` | `id` (query string)<br>`path` (query string)<br>`url` (query string)<br>`sort` (query "grossToDate" \| "maxNumTheaters" \| "openingWeekendGross" \| "openingNumTheaters" \| "releaseDate")<br>`sortDir` (query "asc" \| "desc")<br>`offset` (query number) | `ApiKeyAuth` | `BoxofficemojoBrandResponse` |  |
| boxofficemojo | `boxofficemojo.brands` | `boxofficemojo-brands` | `GET /boxofficemojo/brands` | `sort` (query "totalGross" \| "numReleases" \| "grossToDate")<br>`sortDir` (query "asc" \| "desc") | `ApiKeyAuth` | `BoxofficemojoBrandsResponse` |  |
| boxofficemojo | `boxofficemojo.calendar` | `boxofficemojo-calendar` | `GET /boxofficemojo/calendar` | `year` (query number required)<br>`month` (query number required) | `ApiKeyAuth` | `BoxofficemojoCalendarResponse` |  |
| boxofficemojo | `boxofficemojo.calendarChanges` | `boxofficemojo-calendar-changes` | `GET /boxofficemojo/calendar/changes` | `offset` (query number) | `ApiKeyAuth` | `BoxofficemojoCalendarChangesResponse` |  |
| boxofficemojo | `boxofficemojo.calendarDate` | `boxofficemojo-calendar-date` | `GET /boxofficemojo/calendar/date` | `date` (query string required) | `ApiKeyAuth` | `BoxofficemojoCalendarDateResponse` |  |
| boxofficemojo | `boxofficemojo.dateDomestic` | `boxofficemojo-date-domestic` | `GET /boxofficemojo/date/domestic` | `date` (query string required) | `ApiKeyAuth` | `BoxofficemojoDateDomesticResponse` |  |
| boxofficemojo | `boxofficemojo.franchise` | `boxofficemojo-franchise` | `GET /boxofficemojo/franchise` | `id` (query string)<br>`path` (query string)<br>`url` (query string)<br>`sort` (query "grossToDate" \| "maxNumTheaters" \| "openingWeekendGross" \| "openingNumTheaters" \| "releaseDate")<br>`sortDir` (query "asc" \| "desc")<br>`offset` (query number) | `ApiKeyAuth` | `BoxofficemojoFranchiseResponse` |  |
| boxofficemojo | `boxofficemojo.franchises` | `boxofficemojo-franchises` | `GET /boxofficemojo/franchises` | `sort` (query "totalGross" \| "numReleases" \| "grossToDate")<br>`sortDir` (query "asc" \| "desc") | `ApiKeyAuth` | `BoxofficemojoFranchisesResponse` |  |
| boxofficemojo | `boxofficemojo.genre` | `boxofficemojo-genre` | `GET /boxofficemojo/genre` | `id` (query string)<br>`path` (query string)<br>`url` (query string)<br>`sort` (query "grossToDate" \| "maxNumTheaters" \| "openingWeekendGross" \| "openingNumTheaters" \| "releaseDate")<br>`sortDir` (query "asc" \| "desc")<br>`offset` (query number) | `ApiKeyAuth` | `BoxofficemojoGenreResponse` |  |
| boxofficemojo | `boxofficemojo.genres` | `boxofficemojo-genres` | `GET /boxofficemojo/genres` | `sort` (query "totalGross" \| "numTitles" \| "grossToDate")<br>`sortDir` (query "asc" \| "desc") | `ApiKeyAuth` | `BoxofficemojoGenresResponse` |  |
| boxofficemojo | `boxofficemojo.lifetimeGrosses` | `boxofficemojo-lifetime-grosses` | `GET /boxofficemojo/lifetime-grosses` | `area` (query "worldwide" \| "domestic")<br>`offset` (query number) | `ApiKeyAuth` | `BoxofficemojoLifetimeGrossesResponse` |  |
| boxofficemojo | `boxofficemojo.release` | `boxofficemojo-release` | `GET /boxofficemojo/release` | `id` (query string)<br>`path` (query string)<br>`url` (query string) | `ApiKeyAuth` | `BoxofficemojoReleaseResponse` |  |
| boxofficemojo | `boxofficemojo.releaseGroup` | `boxofficemojo-release-group` | `GET /boxofficemojo/release-group` | `id` (query string)<br>`path` (query string)<br>`url` (query string) | `ApiKeyAuth` | `BoxofficemojoReleaseGroupResponse` |  |
| boxofficemojo | `boxofficemojo.showdown` | `boxofficemojo-showdown` | `GET /boxofficemojo/showdown` | `id` (query string)<br>`path` (query string)<br>`url` (query string) | `ApiKeyAuth` | `BoxofficemojoShowdownResponse` |  |
| boxofficemojo | `boxofficemojo.showdowns` | `boxofficemojo-showdowns` | `GET /boxofficemojo/showdowns` | none | `ApiKeyAuth` | `BoxofficemojoShowdownsResponse` |  |
| boxofficemojo | `boxofficemojo.title` | `boxofficemojo-title` | `GET /boxofficemojo/title` | `id` (query string)<br>`path` (query string)<br>`url` (query string) | `ApiKeyAuth` | `BoxofficemojoTitleResponse` |  |
| boxofficemojo | `boxofficemojo.weekendDomestic` | `boxofficemojo-weekend-domestic` | `GET /boxofficemojo/weekend/domestic` | `year` (query number required)<br>`week` (query number required) | `ApiKeyAuth` | `BoxofficemojoWeekendDomesticResponse` |  |
| boxofficemojo | `boxofficemojo.weekendDomesticByDistributor` | `boxofficemojo-weekend-domestic-by-distributor` | `GET /boxofficemojo/weekend/domestic/by-distributor` | `year` (query number required)<br>`week` (query number required) | `ApiKeyAuth` | `BoxofficemojoWeekendDomesticByDistributorResponse` |  |
| boxofficemojo | `boxofficemojo.weekendDomesticEstimates` | `boxofficemojo-weekend-domestic-estimates` | `GET /boxofficemojo/weekend/domestic/estimates` | `year` (query number required)<br>`week` (query number required) | `ApiKeyAuth` | `BoxofficemojoWeekendDomesticEstimatesResponse` |  |
| boxofficemojo | `boxofficemojo.yearDomestic` | `boxofficemojo-year-domestic` | `GET /boxofficemojo/year/domestic` | `year` (query number required) | `ApiKeyAuth` | `BoxofficemojoYearDomesticResponse` |  |
| boxofficemojo | `boxofficemojo.yearWorldwide` | `boxofficemojo-year-worldwide` | `GET /boxofficemojo/year/worldwide` | `year` (query number required) | `ApiKeyAuth` | `BoxofficemojoYearWorldwideResponse` |  |
