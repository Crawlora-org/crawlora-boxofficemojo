# @crawlora-org/boxofficemojo — Box Office Mojo API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Box Office Mojo API.
It exposes 21 API endpoints for box office grosses, release calendars, weekend and annual charts, titles, franchises, brands, genres, and showdowns through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-javascript-homepage). It does not run a browser or scrape Box Office Mojo locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Box Office Mojo or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-javascript-pricing)

## Install

```sh
npm install @crawlora-org/boxofficemojo
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { BoxOfficeMojoClient } from "@crawlora-org/boxofficemojo";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new BoxOfficeMojoClient({ apiKey });
const result1 = await client.yearWorldwide({ year: 2024 });
console.log(result1);
const result2 = await client.title({ id: "tt1630029" });
console.log(result2);
```

The client also exports `Client` as an alias for `BoxOfficeMojoClient`. Operation
methods are available directly in camelCase and through the `boxofficemojo`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Box Office Mojo API endpoints

This package exposes each route below as a direct method and through the `boxofficemojo` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
