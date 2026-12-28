"""Pull every apartment sale in one Seoul district for one month.

pip install apify-client
"""
from apify_client import ApifyClient

client = ApifyClient("<APIFY_TOKEN>")
run = client.actor("gfac/korea-real-estate-transactions").call(run_input={
    "regions": ["Gangnam-gu"],          # "Seoul", "강남구", "Bundang", or a 5-digit code like "11680"
    "propertyTypes": ["apartment"],     # apartment, officetel, rowhouse, house
    "dealType": "sale",                 # sale, rent, both
    "startMonth": "2026-11",
    "endMonth": "2026-11",
})

for row in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(row["contractDate"], row["neighborhoodEn"], row["buildingName"], row["areaM2"], row["priceKRW"])
