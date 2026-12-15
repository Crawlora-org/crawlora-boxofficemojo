# Crawlora Box Office Mojo API client for Ruby (`crawlora-boxofficemojo`)

This Ruby gem calls Crawlora's hosted Box Office Mojo API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering box office grosses, release calendars, weekend and annual charts, titles, franchises, brands, genres, and showdowns; it does not call or scrape Box Office Mojo directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-pricing)

## Install

```ruby
gem "crawlora-boxofficemojo"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/boxofficemojo"

client = Crawlora::Boxofficemojo::Client.new
result = client.request("boxofficemojo-year-worldwide", JSON.parse("{\"year\": 2024}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 21 API operations.

```ruby
client = Crawlora::Boxofficemojo::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Box Office Mojo API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-boxofficemojo) for account setup, the API operation reference, and release history.
