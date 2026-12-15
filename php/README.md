# Crawlora Box Office Mojo API client for PHP (`crawlora/boxofficemojo`)

This PHP package calls Crawlora's hosted Box Office Mojo API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering box office grosses, release calendars, weekend and annual charts, titles, franchises, brands, genres, and showdowns. It does not call or scrape Box Office Mojo directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-php-pricing)

## Install

```sh
composer require crawlora/boxofficemojo
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Boxofficemojo\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("boxofficemojo-year-worldwide", ['year' => 2024]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 21 API operations.

## Supported Box Office Mojo API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-boxofficemojo). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/docs/usage.md).
