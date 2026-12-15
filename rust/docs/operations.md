# Crawlora Box Office Mojo Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `21`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| boxofficemojo | `boxofficemojo.brand` | `boxofficemojo-brand` | `GET /boxofficemojo/brand` | `id` (query String)<br>`path` (query String)<br>`url` (query String)<br>`sort` (query String enum{grossToDate, maxNumTheaters, openingWeekendGross, openingNumTheaters, releaseDate})<br>`sortDir` (query String enum{asc, desc})<br>`offset` (query i64) | `ApiKeyAuth` | `BoxofficemojoBrandResponse` |  |
| boxofficemojo | `boxofficemojo.brands` | `boxofficemojo-brands` | `GET /boxofficemojo/brands` | `sort` (query String enum{totalGross, numReleases, grossToDate})<br>`sortDir` (query String enum{asc, desc}) | `ApiKeyAuth` | `BoxofficemojoBrandsResponse` |  |
| boxofficemojo | `boxofficemojo.calendar` | `boxofficemojo-calendar` | `GET /boxofficemojo/calendar` | `year` (query i64 required)<br>`month` (query i64 required) | `ApiKeyAuth` | `BoxofficemojoCalendarResponse` |  |
| boxofficemojo | `boxofficemojo.calendar_changes` | `boxofficemojo-calendar-changes` | `GET /boxofficemojo/calendar/changes` | `offset` (query i64) | `ApiKeyAuth` | `BoxofficemojoCalendarChangesResponse` |  |
| boxofficemojo | `boxofficemojo.calendar_date` | `boxofficemojo-calendar-date` | `GET /boxofficemojo/calendar/date` | `date` (query String required) | `ApiKeyAuth` | `BoxofficemojoCalendarDateResponse` |  |
| boxofficemojo | `boxofficemojo.date_domestic` | `boxofficemojo-date-domestic` | `GET /boxofficemojo/date/domestic` | `date` (query String required) | `ApiKeyAuth` | `BoxofficemojoDateDomesticResponse` |  |
| boxofficemojo | `boxofficemojo.franchise` | `boxofficemojo-franchise` | `GET /boxofficemojo/franchise` | `id` (query String)<br>`path` (query String)<br>`url` (query String)<br>`sort` (query String enum{grossToDate, maxNumTheaters, openingWeekendGross, openingNumTheaters, releaseDate})<br>`sortDir` (query String enum{asc, desc})<br>`offset` (query i64) | `ApiKeyAuth` | `BoxofficemojoFranchiseResponse` |  |
| boxofficemojo | `boxofficemojo.franchises` | `boxofficemojo-franchises` | `GET /boxofficemojo/franchises` | `sort` (query String enum{totalGross, numReleases, grossToDate})<br>`sortDir` (query String enum{asc, desc}) | `ApiKeyAuth` | `BoxofficemojoFranchisesResponse` |  |
| boxofficemojo | `boxofficemojo.genre` | `boxofficemojo-genre` | `GET /boxofficemojo/genre` | `id` (query String)<br>`path` (query String)<br>`url` (query String)<br>`sort` (query String enum{grossToDate, maxNumTheaters, openingWeekendGross, openingNumTheaters, releaseDate})<br>`sortDir` (query String enum{asc, desc})<br>`offset` (query i64) | `ApiKeyAuth` | `BoxofficemojoGenreResponse` |  |
| boxofficemojo | `boxofficemojo.genres` | `boxofficemojo-genres` | `GET /boxofficemojo/genres` | `sort` (query String enum{totalGross, numTitles, grossToDate})<br>`sortDir` (query String enum{asc, desc}) | `ApiKeyAuth` | `BoxofficemojoGenresResponse` |  |
| boxofficemojo | `boxofficemojo.lifetime_grosses` | `boxofficemojo-lifetime-grosses` | `GET /boxofficemojo/lifetime-grosses` | `area` (query String enum{worldwide, domestic})<br>`offset` (query i64) | `ApiKeyAuth` | `BoxofficemojoLifetimeGrossesResponse` |  |
| boxofficemojo | `boxofficemojo.release` | `boxofficemojo-release` | `GET /boxofficemojo/release` | `id` (query String)<br>`path` (query String)<br>`url` (query String) | `ApiKeyAuth` | `BoxofficemojoReleaseResponse` |  |
| boxofficemojo | `boxofficemojo.release_group` | `boxofficemojo-release-group` | `GET /boxofficemojo/release-group` | `id` (query String)<br>`path` (query String)<br>`url` (query String) | `ApiKeyAuth` | `BoxofficemojoReleaseGroupResponse` |  |
| boxofficemojo | `boxofficemojo.showdown` | `boxofficemojo-showdown` | `GET /boxofficemojo/showdown` | `id` (query String)<br>`path` (query String)<br>`url` (query String) | `ApiKeyAuth` | `BoxofficemojoShowdownResponse` |  |
| boxofficemojo | `boxofficemojo.showdowns` | `boxofficemojo-showdowns` | `GET /boxofficemojo/showdowns` | none | `ApiKeyAuth` | `BoxofficemojoShowdownsResponse` |  |
| boxofficemojo | `boxofficemojo.title` | `boxofficemojo-title` | `GET /boxofficemojo/title` | `id` (query String)<br>`path` (query String)<br>`url` (query String) | `ApiKeyAuth` | `BoxofficemojoTitleResponse` |  |
| boxofficemojo | `boxofficemojo.weekend_domestic` | `boxofficemojo-weekend-domestic` | `GET /boxofficemojo/weekend/domestic` | `year` (query i64 required)<br>`week` (query i64 required) | `ApiKeyAuth` | `BoxofficemojoWeekendDomesticResponse` |  |
| boxofficemojo | `boxofficemojo.weekend_domestic_by_distributor` | `boxofficemojo-weekend-domestic-by-distributor` | `GET /boxofficemojo/weekend/domestic/by-distributor` | `year` (query i64 required)<br>`week` (query i64 required) | `ApiKeyAuth` | `BoxofficemojoWeekendDomesticByDistributorResponse` |  |
| boxofficemojo | `boxofficemojo.weekend_domestic_estimates` | `boxofficemojo-weekend-domestic-estimates` | `GET /boxofficemojo/weekend/domestic/estimates` | `year` (query i64 required)<br>`week` (query i64 required) | `ApiKeyAuth` | `BoxofficemojoWeekendDomesticEstimatesResponse` |  |
| boxofficemojo | `boxofficemojo.year_domestic` | `boxofficemojo-year-domestic` | `GET /boxofficemojo/year/domestic` | `year` (query i64 required) | `ApiKeyAuth` | `BoxofficemojoYearDomesticResponse` |  |
| boxofficemojo | `boxofficemojo.year_worldwide` | `boxofficemojo-year-worldwide` | `GET /boxofficemojo/year/worldwide` | `year` (query i64 required) | `ApiKeyAuth` | `BoxofficemojoYearWorldwideResponse` |  |
