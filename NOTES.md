Fixed case-insensitive city alias normalization.
 Fixed experience parsing to select the minimum number of years.
 Fixed duplicate detection across case differences using normalized company/title/city job identity; URL tracking parameters do not affect that identity.
 Kept all original tests unchanged; all 3 tests pass.
 Added `search()` with city, role, and fresher-only filters.
 Normalized city names in search results.
 Sorted job results by `posted_on`, newest first.
 Added a Flask `GET /jobs` API endpoint.
 Removed no original job records or test cases.
 Deployment: Successfully deployed on Render; public API tested and working.