# crawlora-boxofficemojo — Box Office Mojo API client for Python

Python client for Crawlora's hosted Box Office Mojo API. It exposes 21 API endpoints covering box office grosses, release calendars, weekend and annual charts, titles, franchises, brands, genres, and showdowns. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-python-homepage); the package does not run a browser or scrape
Box Office Mojo locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Box Office Mojo or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-python-pricing)

## Install

```sh
python -m pip install crawlora-boxofficemojo
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=boxofficemojo-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_boxofficemojo import BoxOfficeMojoClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with BoxOfficeMojoClient(api_key=api_key) as client:
    result_1 = client.year_worldwide(year=2024)
    print(result_1)
    result_2 = client.title(id='tt1630029')
    print(result_2)
```

The package also exports `Client` as an alias for `BoxOfficeMojoClient`. Operation
methods are available directly in snake_case and through the `boxofficemojo`
group. The async package client is `AsyncBoxOfficeMojoClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_boxofficemojo import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.year_worldwide(year=2024)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/examples/python.py) for a complete usage example.

## Supported Box Office Mojo API endpoints

This package exposes every route below through direct snake_case methods and the `boxofficemojo` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-boxofficemojo/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
