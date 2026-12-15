# Box Office Mojo API endpoint reference and client usage

This reference lists all 21 public Box Office Mojo API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/boxofficemojo`, `crawlora-boxofficemojo`, and `crawlora-boxofficemojo` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Box Office Mojo locally; Crawlora is independent from and not endorsed by Box Office Mojo or its owners.

The package tracks the public API contract revision `sha256:901808a44bb2741385c0da3fa0003ee1f2228786b126860f8f9bfa8416a35701` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `boxofficemojo`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `brand` | `brand` | `boxofficemojo.brand` | `GET /boxofficemojo/brand` | `id` (query, optional), `path` (query, optional), `url` (query, optional), `sort` (query, optional; values: `grossToDate`, `maxNumTheaters`, `openingWeekendGross`, `openingNumTheaters`, `releaseDate`), `sortDir` (query, optional; values: `asc`, `desc`), `offset` (query, optional) | Box Office Mojo brand detail |
| `brands` | `brands` | `boxofficemojo.brands` | `GET /boxofficemojo/brands` | `sort` (query, optional; values: `totalGross`, `numReleases`, `grossToDate`), `sortDir` (query, optional; values: `asc`, `desc`) | Box Office Mojo brand chart |
| `calendar` | `calendar` | `boxofficemojo.calendar` | `GET /boxofficemojo/calendar` | `year` (query, required), `month` (query, required) | Box Office Mojo domestic release schedule |
| `calendarChanges` | `calendar_changes` | `boxofficemojo.calendar_changes` | `GET /boxofficemojo/calendar/changes` | `offset` (query, optional) | Box Office Mojo domestic release schedule changes |
| `calendarDate` | `calendar_date` | `boxofficemojo.calendar_date` | `GET /boxofficemojo/calendar/date` | `date` (query, required) | Box Office Mojo domestic release schedule date |
| `dateDomestic` | `date_domestic` | `boxofficemojo.date_domestic` | `GET /boxofficemojo/date/domestic` | `date` (query, required) | Box Office Mojo domestic daily box office |
| `franchise` | `franchise` | `boxofficemojo.franchise` | `GET /boxofficemojo/franchise` | `id` (query, optional), `path` (query, optional), `url` (query, optional), `sort` (query, optional; values: `grossToDate`, `maxNumTheaters`, `openingWeekendGross`, `openingNumTheaters`, `releaseDate`), `sortDir` (query, optional; values: `asc`, `desc`), `offset` (query, optional) | Box Office Mojo franchise detail |
| `franchises` | `franchises` | `boxofficemojo.franchises` | `GET /boxofficemojo/franchises` | `sort` (query, optional; values: `totalGross`, `numReleases`, `grossToDate`), `sortDir` (query, optional; values: `asc`, `desc`) | Box Office Mojo franchise chart |
| `genre` | `genre` | `boxofficemojo.genre` | `GET /boxofficemojo/genre` | `id` (query, optional), `path` (query, optional), `url` (query, optional), `sort` (query, optional; values: `grossToDate`, `maxNumTheaters`, `openingWeekendGross`, `openingNumTheaters`, `releaseDate`), `sortDir` (query, optional; values: `asc`, `desc`), `offset` (query, optional) | Box Office Mojo genre detail |
| `genres` | `genres` | `boxofficemojo.genres` | `GET /boxofficemojo/genres` | `sort` (query, optional; values: `totalGross`, `numTitles`, `grossToDate`), `sortDir` (query, optional; values: `asc`, `desc`) | Box Office Mojo genre chart |
| `lifetimeGrosses` | `lifetime_grosses` | `boxofficemojo.lifetime_grosses` | `GET /boxofficemojo/lifetime-grosses` | `area` (query, optional; values: `worldwide`, `domestic`), `offset` (query, optional) | Box Office Mojo lifetime gross chart |
| `release` | `release` | `boxofficemojo.release` | `GET /boxofficemojo/release` | `id` (query, optional), `path` (query, optional), `url` (query, optional) | Box Office Mojo release detail |
| `releaseGroup` | `release_group` | `boxofficemojo.release_group` | `GET /boxofficemojo/release-group` | `id` (query, optional), `path` (query, optional), `url` (query, optional) | Box Office Mojo release group detail |
| `showdown` | `showdown` | `boxofficemojo.showdown` | `GET /boxofficemojo/showdown` | `id` (query, optional), `path` (query, optional), `url` (query, optional) | Box Office Mojo showdown detail |
| `showdowns` | `showdowns` | `boxofficemojo.showdowns` | `GET /boxofficemojo/showdowns` | — | Box Office Mojo showdowns |
| `title` | `title` | `boxofficemojo.title` | `GET /boxofficemojo/title` | `id` (query, optional), `path` (query, optional), `url` (query, optional) | Box Office Mojo title detail |
| `weekendDomestic` | `weekend_domestic` | `boxofficemojo.weekend_domestic` | `GET /boxofficemojo/weekend/domestic` | `year` (query, required), `week` (query, required) | Box Office Mojo domestic weekend box office |
| `weekendDomesticByDistributor` | `weekend_domestic_by_distributor` | `boxofficemojo.weekend_domestic_by_distributor` | `GET /boxofficemojo/weekend/domestic/by-distributor` | `year` (query, required), `week` (query, required) | Box Office Mojo domestic weekend by distributor |
| `weekendDomesticEstimates` | `weekend_domestic_estimates` | `boxofficemojo.weekend_domestic_estimates` | `GET /boxofficemojo/weekend/domestic/estimates` | `year` (query, required), `week` (query, required) | Box Office Mojo domestic weekend estimates |
| `yearDomestic` | `year_domestic` | `boxofficemojo.year_domestic` | `GET /boxofficemojo/year/domestic` | `year` (query, required) | Box Office Mojo domestic yearly box office |
| `yearWorldwide` | `year_worldwide` | `boxofficemojo.year_worldwide` | `GET /boxofficemojo/year/worldwide` | `year` (query, required) | Box Office Mojo worldwide yearly box office |

## Client forms

- JavaScript: import `BoxOfficeMojoClient` (also exported as `Client`) from `@crawlora-org/boxofficemojo`; use `new BoxOfficeMojoClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `BoxOfficeMojoClient` (also exported as `Client`) from `crawlora_boxofficemojo`; use `with BoxOfficeMojoClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncBoxOfficeMojoClient`, used with `async with` and `await`.
- Rust: add `crawlora-boxofficemojo` with Cargo; import `Client` and the generated operation parameter struct, then call `client.boxofficemojo.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
