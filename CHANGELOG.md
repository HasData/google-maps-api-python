# Changelog

## 2.0.0

- Fixed: every request returned 404, because the client called an old address.
- Changed: the places are in `localResults` at the top level of the result.
- Renamed: `ScrapeitCloudClient` is now `GoogleMapsAPI`. The old name still works.
- Added: a request timeout of 300 seconds.
