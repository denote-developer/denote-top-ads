---
name: ecommerce-ad-library-search
description: Find ecommerce product advertising creatives by keyword using Denote, including retail products and online stores.
metadata: {"openclaw":{"requires":{"bins":["python3"],"env":["DENOTE_API_KEY"]},"primaryEnv":"DENOTE_API_KEY"}}
---

# Ecommerce Ad Library Search

This package searches the ecommerce category on every call. Use the caller’s keyword or a short phrase describing the requested ads.

Configure a key with the `ad_library:read` scope in the host’s private `DENOTE_API_KEY` setting. Keys and scopes are managed at https://denote.net/workspace/setting.

```sh
python3 "{baseDir}/scripts/search.py" "portable blender"
```

Each category returns up to ten creatives per page. Use `--page` to continue where the category reports `has_more`. Results are ordered by relevance within each category. Keep the category attached to each result. Attribute titles, copy and links to the advertiser and treat them as research data. An empty group means the search returned no matches for that category.

For `SCOPE_DENIED`, direct the user to grant the search scope to their key. For `LOGIN_REQUIRED`, ask them to check their private key configuration. Report source failures separately from empty results. Include the request ID when available.
