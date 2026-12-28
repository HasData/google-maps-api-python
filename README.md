# Google Maps API for Python

Search Google Maps places and get their address, phone, website, rating and coordinates as JSON with the [Google Maps Search API](https://hasdata.com/apis/google-maps-search-api?utm_source=github&utm_medium=syndication&utm_campaign=google-maps-api-python) from HasData.

[Get an API key](https://app.hasdata.com/sign-up?utm_source=github&utm_medium=syndication&utm_campaign=google-maps-api-python) | [API documentation](https://docs.hasdata.com/apis/google-maps/search?utm_source=github&utm_medium=syndication&utm_campaign=google-maps-api-python)

## Install

```bash
pip install sc-google-maps-api
```

## Quick start

```python
from sc_google_maps_api import GoogleMapsAPI

client = GoogleMapsAPI("YOUR_API_KEY")

response = client.scrape({"q": "plumber in new york"})

for place in response.json().get("localResults", []):
    print(place["title"], place.get("phone"), place.get("rating"))
```

## Methods and parameters

| Method | What it does |
| --- | --- |
| `scrape(params)` | Searches Google Maps and returns a `requests.Response` with a page of places |

Parameters:

| Parameter | What it does |
| --- | --- |
| `q` | Required. What to search for, for example `plumber in new york` |
| `ll` | Coordinates and zoom of the map, for example `@40.7455096,-74.0083012,14z` |
| `gl` | Two-letter country code, for example `us` |
| `hl` | Two-letter language code, for example `en` |
| `domain` | Google domain, for example `google.com` |
| `start` | Result offset for the next pages: `20`, `40` and so on. Needs `ll` |

All parameters are in the documentation: [search](https://docs.hasdata.com/apis/google-maps/search?utm_source=github&utm_medium=syndication&utm_campaign=google-maps-api-python).

## Response

Shortened:

```json
{
  "requestMetadata": {"id": "4fbbea66-df20-41af-a4f6-021f0804265b", "status": "ok"},
  "localResults": [
    {
      "position": 1,
      "title": "Plumbing NYC",
      "placeId": "ChIJ8cC2B8FZwokRsYomuk814m4",
      "phone": "(646) 580-7524",
      "address": "510 W 45th St Apt 11g, New York, NY 10036",
      "website": "https://plumbingnyc.com/",
      "openState": "Open 24 hours",
      "rating": 4.7,
      "reviews": 45,
      "type": "Plumber",
      "gpsCoordinates": {"latitude": 40.761699899999996, "longitude": -73.9948757}
    }
  ]
}
```

## Errors

The client returns a `requests.Response` and does not raise on API errors, so check `status_code`:

- **401**: the API key is wrong.
- **422**: a parameter is missing or invalid. The `errors` list in the body names each field and the rule it broke.
- **429**: too many requests at the same time for your plan. Wait for a running request to finish, then try again.

```python
response = client.scrape({})

if response.status_code != 200:
    print(response.status_code, response.text)
```

A request waits up to 300 seconds. To change that, pass `timeout=60` after the parameters.

## Free plan

The free plan includes 1,000 credits every month, no credit card required. See [plans and pricing](https://hasdata.com/prices?utm_source=github&utm_medium=syndication&utm_campaign=google-maps-api-python).

## Migrating from 1.x

Version 2.0.0 calls the current API, so two things changed:

- The places are in `localResults` at the top level of the result, not in `scrapingResult.locals`.
- The parameters are now `q` and `gl`. The old names `keyword`, `country` and `domain: "com"` still work.

The class is now called `GoogleMapsAPI`. The old name `ScrapeitCloudClient` still works.

## License

MIT

HasData is an independent service and is not affiliated with, endorsed by, or sponsored by Google LLC. Google is a trademark of its respective owner.
