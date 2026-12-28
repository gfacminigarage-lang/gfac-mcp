# Korea Real Estate Prices MCP Server (MOLIT 실거래가)

Give your AI agent every reported real-estate deal in South Korea: apartment, officetel, villa and house **sales** and **jeonse / monthly rents**, straight from the Ministry of Land (MOLIT, 국토교통부 실거래가 공개시스템), returned as clean English JSON.

- **No Korean API key needed.** The official API needs a separate data.go.kr key approval for every dataset. This server already has them.
- **Ask in plain words.** Regions can be "Seoul", "Gangnam-gu", "강남구", "Bundang", "Busan Haeundae-gu" or a 5-digit district code.
- **English fields.** Prices in KRW and 만원, price per m² and per pyeong, floor, build year, buyer and seller type, cancelled-deal flag, rent type, renewal-right use.
- **Up to date with district changes**, including Incheon's July 2026 reorganization (Jemulpo-gu, Yeongjong-gu, Seohae-gu, Geomdan-gu).

## Connect

Hosted on Apify. Add this to any MCP client (Claude, Cursor, VS Code, Windsurf…):

```json
{
  "mcpServers": {
    "korea-real-estate": {
      "url": "https://mcp.apify.com?tools=gfac/korea-real-estate-transactions"
    }
  }
}
```

The first connection opens an Apify sign-in (OAuth). To use an API token instead, add a header:

```json
"headers": { "Authorization": "Bearer <APIFY_TOKEN>" }
```

The tool appears as `gfac--korea-real-estate-transactions`.

## Example prompts

- "What did 84 m² apartments sell for in Gangnam-gu last month?"
- "Compare median jeonse deposits in Mapo-gu and Seongdong-gu over the last 3 months."
- "List every sale over ₩3 billion in Seoul in November 2026."
- "How have officetel monthly rents near Pangyo (Bundang-gu) changed this year?"

## Tool input

| Field | Example | Notes |
|---|---|---|
| `regions` | `["Seoul"]`, `["Gangnam-gu", "Seocho-gu"]` | City, district, Korean name or 5-digit code |
| `propertyTypes` | `["apartment"]` | `apartment`, `officetel`, `rowhouse` (villa), `house` |
| `dealType` | `"sale"` | `sale`, `rent`, `both` |
| `startMonth`, `endMonth` | `"2026-09"`, `"2026-11"` | Default: last 3 months |
| `minAreaM2`, `maxAreaM2` | `80`, `90` | Exclusive floor area |
| `minPriceManwon`, `maxPriceManwon` | `100000` | 만원 (10,000 KRW). Deposit for rents |
| `buildingNameContains`, `neighborhoodContains` | `"래미안"`, `"대치동"` | Text filters |
| `includeCancelled` | `false` | Cancelled deals are dropped by default |
| `maxResults` | `500` | Stop early |
| `listRegions` | `true` | Free: returns every region name and code |

## Example output

```json
{
  "propertyType": "apartment",
  "dealType": "sale",
  "contractDate": "2026-12-11",
  "provinceEn": "Seoul",
  "districtEn": "Jongno-gu",
  "neighborhoodEn": "Changsin-dong",
  "buildingName": "유성",
  "areaM2": 59.85,
  "areaPyeong": 18.1,
  "floor": 3,
  "buildYear": 1996,
  "priceManwon": 68000,
  "priceKRW": 680000000,
  "pricePerPyeongManwon": 3755.9,
  "cancelled": false,
  "dealingMethod": "broker",
  "sellerType": "individual",
  "buyerType": "individual"
}
```

## Pricing

$0.50 per 1,000 transactions, billed by Apify. Apify's free plan includes $5 of credit a month (about 9,500 transactions). All Seoul apartment sales for one month are about 3,500–4,500 rows.

## Good to know

- Buyers have 30 days to report a deal, so the current month and the month before are still filling in.
- MOLIT reports exclusive area (전용면적). Korean listing sites usually quote supply area (공급면적), so per-pyeong prices here look higher.
- If a run stops at your cost limit, the result says **PARTIAL DATA**. Raise the limit and run again.

## Without MCP

Call the same tool through the Apify API or Python client: see [`examples/real_estate_python.py`](../../examples/real_estate_python.py), or the [Actor page](https://apify.com/gfac/korea-real-estate-transactions).

## Source and license

Data: MOLIT real-estate transaction data via [data.go.kr](https://www.data.go.kr/data/15126469/openapi.do). Configuration and examples are MIT licensed.

Article with Seoul November 2026 numbers: [dev.to/gfac_data](https://dev.to/gfac_data/how-to-get-korean-real-estate-transaction-prices-molit-as-clean-json-with-seoul-nov-2026-numbers-bp3)
