# Companies House Scraper API

Scrape Companies House with a JSON API. This repo has working Python examples for DataGuru's Companies House scraper APIs: Companies House Company Details and Companies House Company Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Companies House APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Companies House Company Details](#companies-house-company-details) | Get a UK company's Companies House record, including status, type, registered office, incorporation date, accounts and confirmation statement dates, SIC codes, previous names, officers, persons with significant control and recent filing history. | $0.0022 | [https://dataguru.cc/apis/companieshouse-company-details/](https://dataguru.cc/apis/companieshouse-company-details/) |
| [Companies House Company Search](#companies-house-company-search) | Search the UK Companies House register by company name or number and get matching companies with their company number, incorporation or dissolution date, registered office address and matching previous names. | $0.0012 | [https://dataguru.cc/apis/companieshouse-company-search/](https://dataguru.cc/apis/companieshouse-company-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/companies-house-scraper-api.git
cd companies-house-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py companieshouse-company-details
```

## Examples

Every example covers all 2 Companies House APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O companies-house.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Companies House Company Details

Get a UK company's Companies House record, including status, type, registered office, incorporation date, accounts and confirmation statement dates, SIC codes, previous names, officers, persons with significant control and recent filing history.

- Endpoint: `POST https://api.dataguru.cc/api/v1/companieshouse/companies/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/companieshouse-company-details/
- Documentation: https://dataguru.cc/documentation/companieshouse-company-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `company_url` | string | yes | Companies House company URL (e.g. https://find-and-update.company-information.service.gov.uk/company/00002065) or a company number such as 00002065 or SC725848. |

**Response fields:** `company_number`, `name`, `url`, `status`, `status_detail`, `company_type`, `registered_office_address`, `creation_label`, `incorporated_on`, `dissolved_on`, `accounts`, `confirmation_statement`, `sic_codes`, `previous_names`, `notices`, `fields`, `officers`, `persons_with_significant_control`, `filing_history`, `sections_unavailable`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/companieshouse/companies/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_url": "https://find-and-update.company-information.service.gov.uk/company/00002065"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "company_number": "string",
  "name": "string",
  "url": "https://example.com/...",
  "status": "string",
  "status_detail": "string",
  "company_type": "string",
  "registered_office_address": "string",
  "creation_label": "string",
  "incorporated_on": "string",
  "dissolved_on": "string",
  "accounts": {
    "next_made_up_to": "string",
    "next_due_by": "string",
    "last_made_up_to": "string",
    "overdue": false,
    "text": "string"
  },
  "confirmation_statement": {
    "next_statement_date": "2026-01-01T12:00:00Z",
    "next_due_by": "string",
    "last_statement_date": "2026-01-01T12:00:00Z",
    "overdue": false,
    "text": "string"
  },
  "sic_codes": [
    {
      "code": "string",
      "description": "string"
    }
  ],
  "previous_names": [
    {
      "name": "string",
      "period": "string",
      "from": "string",
      "to": "string"
    }
  ],
  "notices": [
    "string"
  ],
  "fields": {},
  "officers": {
    "summary": "string",
    "total_active": 0,
    "total_inactive": 0,
    "items": [
      {
        "name": "string",
        "url": "https://example.com/...",
        "status": "string",
        "role": "string",
        "address": "string",
        "appointed_on": "string",
        "resigned_on": "string",
        "notified_on": "string",
        "ceased_on": "string",
        "date_of_birth": "string",
        "nationality": "string",
        "country_of_residence": "string",
        "occupation": "string",
        "natures_of_control": [
          "string"
        ],
        "fields": {}
      }
    ]
  },
  "persons_with_significant_control": {
    "summary": "string",
    "total_active": 0,
    "total_inactive": 0,
    "items": [
      {
        "name": "string",
        "url": "https://example.com/...",
        "status": "string",
        "role": "string",
        "address": "string",
        "appointed_on": "string",
        "resigned_on": "string",
        "notified_on": "string",
        "ceased_on": "string",
        "date_of_birth": "string",
        "nationality": "string",
        "country_of_residence": "string",
        "occupation": "string",
        "natures_of_control": [
          "string"
        ],
        "fields": {}
      }
    ]
  },
  "filing_history": {
    "items": [
      {
        "date": "2026-01-01T12:00:00Z",
        "type": "string",
        "description": "string",
        "document_url": "https://example.com/...",
        "pages": 0
      }
    ]
  },
  "sections_unavailable": [
    "string"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Companies House Company Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Companies House Company Search

Search the UK Companies House register by company name or number and get matching companies with their company number, incorporation or dissolution date, registered office address and matching previous names.

- Endpoint: `POST https://api.dataguru.cc/api/v1/companieshouse/companies/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/companieshouse-company-search/
- Documentation: https://dataguru.cc/documentation/companieshouse-company-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of companies to return (1-100). Default: `20`. |
| `query` | string | yes | Company name or number, e.g. "bp" or "00102498". |

**Response fields:** `query`, `total_results`, `returned_results`, `search_url`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/companieshouse/companies/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bp"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "total_results": 0,
  "returned_results": 0,
  "search_url": "https://example.com/...",
  "results": [
    {
      "position": 0,
      "company_number": "string",
      "name": "string",
      "url": "https://example.com/...",
      "description": "string",
      "incorporated_on": "string",
      "dissolved_on": "string",
      "dissolved": false,
      "address": "string",
      "matching_previous_names": [
        "string"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Companies House Company Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
