# Companies House Scraper API

Scrape Companies House with a JSON API. This repo has working Python examples for DataGuru's Companies House scraper APIs: Companies House Company Details and Companies House Company Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Companies House APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Companies House Company Details](#companies-house-company-details) | Get a UK company's Companies House record, including status, type, registered office, incorporation date, accounts and confirmation statement dates, SIC codes, previous names, officers, persons with significant control and recent filing history. | $0.0012 | [https://dataguru.cc/apis/companieshouse-company-details/](https://dataguru.cc/apis/companieshouse-company-details/) |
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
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
  "company_number": "00445790",
  "name": "TESCO PLC",
  "url": "https://find-and-update.company-information.service.gov.uk/company/00445790",
  "status": "Active",
  "status_detail": null,
  "company_type": "Public limited Company",
  "registered_office_address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
  "creation_label": "Incorporated on",
  "incorporated_on": "27 November 1947",
  "dissolved_on": null,
  "accounts": {
    "next_made_up_to": "26 February 2027",
    "next_due_by": "26 August 2027",
    "last_made_up_to": "28 February 2026",
    "overdue": false,
    "text": "Accounts Next accounts made up to 26 February 2027 due by 26 August 2027 Last accounts made up to 28 February 2026"
  },
  "confirmation_statement": {
    "next_statement_date": "18 June 2027",
    "next_due_by": "2 July 2027",
    "last_statement_date": "18 June 2026",
    "overdue": false,
    "text": "Confirmation statement Next statement date 18 June 2027 due by 2 July 2027 Last statement dated 18 June 2026"
  },
  "sic_codes": [
    {
      "code": "47110",
      "description": "Retail sale in non-specialised stores with food, beverages or tobacco predominating"
    }
  ],
  "previous_names": [
    {
      "name": "TESCO STORES (HOLDINGS) PUBLIC LIMITED COMPANY",
      "period": "14 Dec 1981 - 25 Aug 1983",
      "from": "14 Dec 1981",
      "to": "25 Aug 1983"
    },
    {
      "name": "TESCO STORES (HOLDINGS) LIMITED",
      "period": "27 Nov 1947 - 14 Dec 1981",
      "from": "27 Nov 1947",
      "to": "14 Dec 1981"
    }
  ],
  "notices": [],
  "fields": {
    "Registered office address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
    "Company status": "Active",
    "Company type": "Public limited Company",
    "Incorporated on": "27 November 1947"
  },
  "officers": {
    "summary": "75 officers / 63 resignations",
    "total_active": 75,
    "total_inactive": 63,
    "items": [
      {
        "name": "BECKER, Wendy Mira",
        "url": "https://find-and-update.company-information.service.gov.uk/officers/RAeJeBL4UWpXdvRWY8_J0yfnY98/appointments",
        "status": "Active",
        "role": "Director",
        "address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
        "appointed_on": "1 November 2026",
        "resigned_on": null,
        "notified_on": null,
        "ceased_on": null,
        "date_of_birth": "November 1965",
        "nationality": "British",
        "country_of_residence": "United Kingdom",
        "occupation": null,
        "fields": {
          "Correspondence address": "Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, United Kingdom, AL7 1GA",
          "Role": "Director",
          "Date of birth": "November 1965",
          "Appointed on": "1 November 2026",
          "Nationality": "British",
          "Place of residence": "United Kingdom",
          "Identity verification status": "Verification requirements complete"
        }
      },
      {
        "name": "AGER, Rowley Stuart",
        "url": "https://find-and-update.company-information.service.gov.uk/officers/j-dcXUaiZA5jFA343l9fwukxVfs/appointments",
        "status": "Resigned",
        "role": "Director",
        "address": "Tesco House, Delamare Road, Cheshunt, Hertfordshire, EN8 9SL",
        "appointed_on": "5 October 1992",
        "resigned_on": "27 February 2004",
        "notified_on": null,
        "ceased_on": null,
        "date_of_birth": "July 1945",
        "nationality": "British",
        "country_of_residence": "United Kingdom",
        "occupation": null,
        "fields": {
          "Correspondence address": "Tesco House, Delamare Road, Cheshunt, Hertfordshire, EN8 9SL",
          "Role": "Director",
          "Date of birth": "July 1945",
          "Appointed on": "5 October 1992",
          "Resigned on": "27 February 2004",
          "Nationality": "British",
          "Place of residence": "United Kingdom"
        }
      }
    ]
  },
  "persons_with_significant_control": {
    "summary": null,
    "total_active": null,
    "total_inactive": null,
    "items": []
  },
  "filing_history": {
    "items": [
      {
        "date": "24 Nov 2026",
        "type": "SH06",
        "description": "Cancellation of shares. Statement of capital on 23 November 2026 GBP 394,736,734.71",
        "document_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzU1NzY4MTAxM2FkaXF6a2N4/document?format=pdf&download=0",
        "pages": 4
      },
      {
        "date": "24 Nov 2026",
        "type": "SH06",
        "description": "Cancellation of shares. Statement of capital on 2 November 2026 GBP 394,736,839.91",
        "document_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzU1NjU0MTg0NWFkaXF6a2N4/document?format=pdf&download=0",
        "pages": 4
      }
    ]
  },
  "sections_unavailable": [],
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
- Rate limit: 100 requests/minute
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
  "query": "bp",
  "total_results": 6878,
  "returned_results": 20,
  "search_url": "https://find-and-update.company-information.service.gov.uk/search/companies?q=bp",
  "results": [
    {
      "company_number": "SC725848",
      "name": "ABERDEEN CITY ENERGY LIMITED",
      "url": "https://find-and-update.company-information.service.gov.uk/company/SC725848",
      "description": "SC725848 - Incorporated on 10 March 2022",
      "incorporated_on": "10 March 2022",
      "dissolved_on": null,
      "dissolved": false,
      "address": "C/O Johnston Carmichael Bishop's Court, 29 Albyn Place, Aberdeen, Aberdeenshire, Scotland, AB10 1YL",
      "matching_previous_names": [
        "BP ABERDEEN HYDROGEN ENERGY LIMITED"
      ],
      "position": 1
    },
    {
      "company_number": "10041931",
      "name": "ASHTEAD TECHNOLOGY MIDCO LIMITED",
      "url": "https://find-and-update.company-information.service.gov.uk/company/10041931",
      "description": "10041931 - Incorporated on 3 March 2016",
      "incorporated_on": "3 March 2016",
      "dissolved_on": null,
      "dissolved": false,
      "address": "1 Gateshead Close, Sunderland Road, Sandy, Bedfordshire, England, SG19 1RS",
      "matching_previous_names": [
        "BP INV2 PLEDGECO LTD"
      ],
      "position": 2
    },
    {
      "company_number": "12098424",
      "name": "BP ABSTRACT SOFTWARE PROJECTS LTD",
      "url": "https://find-and-update.company-information.service.gov.uk/company/12098424",
      "description": "12098424 - Dissolved on 22 September 2026",
      "incorporated_on": null,
      "dissolved_on": "22 September 2026",
      "dissolved": true,
      "address": "134 Swarcliffe Avenue, Leeds, England, LS14 5NH",
      "matching_previous_names": [],
      "position": 4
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
