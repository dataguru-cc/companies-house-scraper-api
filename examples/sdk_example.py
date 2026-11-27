"""Companies House scraper API: DataGuru Python SDK example.

Runs DataGuru's Companies House APIs and prints the JSON they return:
  - Companies House Company Details: $0.0022 per successful request ($2.20 per 1,000)
  - Companies House Company Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py companieshouse-company-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def companieshouse_company_details(dg):
    """Companies House Company Details: Get a UK company's Companies House record, including status, type, registered office, incorporation date, accounts and confirmation statement dates, SIC codes, previous names, officers, persons with significant control and recent filing history."""
    return dg.call(
        "companieshouse-company-details",
        company_url="https://find-and-update.company-information.service.gov.uk/company/00002065",
    )


def companieshouse_company_search(dg):
    """Companies House Company Search: Search the UK Companies House register by company name or number and get matching companies with their company number, incorporation or dissolution date, registered office address and matching previous names."""
    return dg.call(
        "companieshouse-company-search",
        query="bp",
    )


EXAMPLES = {
    "companieshouse-company-details": companieshouse_company_details,
    "companieshouse-company-search": companieshouse_company_search,
}
DEFAULT = ['companieshouse-company-details', 'companieshouse-company-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
