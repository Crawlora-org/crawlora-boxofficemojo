# Box Office Mojo clients for Crawlora

Official Crawlora client packages for the hosted Box Office Mojo API. Access 21 API endpoints covering box office grosses, release calendars, weekend and annual charts, titles, franchises, brands, genres, and showdowns from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Box Office Mojo locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Box Office Mojo or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/boxofficemojo`](javascript/README.md)
- Python: [`crawlora-boxofficemojo`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-boxofficemojo`](go.mod)
- Ruby: [`crawlora-boxofficemojo`](ruby/README.md)
- Java: [`net.crawlora:crawlora-boxofficemojo:0.1.0`](java/README.md)
- PHP: [`crawlora/boxofficemojo`](php/README.md)
- Rust: [`crawlora-boxofficemojo`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 21 selected public Box Office Mojo API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/boxofficemojo/brand` | `boxofficemojo-brand` | Box Office Mojo brand detail |
| `GET` | `/boxofficemojo/brands` | `boxofficemojo-brands` | Box Office Mojo brand chart |
| `GET` | `/boxofficemojo/calendar` | `boxofficemojo-calendar` | Box Office Mojo domestic release schedule |
| `GET` | `/boxofficemojo/calendar/changes` | `boxofficemojo-calendar-changes` | Box Office Mojo domestic release schedule changes |
| `GET` | `/boxofficemojo/calendar/date` | `boxofficemojo-calendar-date` | Box Office Mojo domestic release schedule date |
| `GET` | `/boxofficemojo/date/domestic` | `boxofficemojo-date-domestic` | Box Office Mojo domestic daily box office |
| `GET` | `/boxofficemojo/franchise` | `boxofficemojo-franchise` | Box Office Mojo franchise detail |
| `GET` | `/boxofficemojo/franchises` | `boxofficemojo-franchises` | Box Office Mojo franchise chart |
| `GET` | `/boxofficemojo/genre` | `boxofficemojo-genre` | Box Office Mojo genre detail |
| `GET` | `/boxofficemojo/genres` | `boxofficemojo-genres` | Box Office Mojo genre chart |
| `GET` | `/boxofficemojo/lifetime-grosses` | `boxofficemojo-lifetime-grosses` | Box Office Mojo lifetime gross chart |
| `GET` | `/boxofficemojo/release` | `boxofficemojo-release` | Box Office Mojo release detail |
| `GET` | `/boxofficemojo/release-group` | `boxofficemojo-release-group` | Box Office Mojo release group detail |
| `GET` | `/boxofficemojo/showdown` | `boxofficemojo-showdown` | Box Office Mojo showdown detail |
| `GET` | `/boxofficemojo/showdowns` | `boxofficemojo-showdowns` | Box Office Mojo showdowns |
| `GET` | `/boxofficemojo/title` | `boxofficemojo-title` | Box Office Mojo title detail |
| `GET` | `/boxofficemojo/weekend/domestic` | `boxofficemojo-weekend-domestic` | Box Office Mojo domestic weekend box office |
| `GET` | `/boxofficemojo/weekend/domestic/by-distributor` | `boxofficemojo-weekend-domestic-by-distributor` | Box Office Mojo domestic weekend by distributor |
| `GET` | `/boxofficemojo/weekend/domestic/estimates` | `boxofficemojo-weekend-domestic-estimates` | Box Office Mojo domestic weekend estimates |
| `GET` | `/boxofficemojo/year/domestic` | `boxofficemojo-year-domestic` | Box Office Mojo domestic yearly box office |
| `GET` | `/boxofficemojo/year/worldwide` | `boxofficemojo-year-worldwide` | Box Office Mojo worldwide yearly box office |

## License

MIT. See [LICENSE](LICENSE).
