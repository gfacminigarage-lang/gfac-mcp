# GFAC MCP tools: Korean real estate data and bulk file tools for AI agents

Four hosted MCP servers that give AI agents things they can't easily do on their own. Each runs on Apify, so there is nothing to install or host. Connect by URL and pay only for results.

| Server | What it does | MCP URL |
|---|---|---|
| [Korea Real Estate Prices](servers/korea-real-estate) | Every reported apartment, officetel, villa and house sale or rent in South Korea (MOLIT 실거래가), as clean English JSON | `https://mcp.apify.com?tools=gfac/korea-real-estate-transactions` |
| [Bulk Image Converter](servers/bulk-image-converter) | Convert and compress images by URL: HEIC, AVIF, WebP, JPG, PNG; resize or hit a target KB | `https://mcp.apify.com?tools=gfac/bulk-image-converter-heic-avif-webp` |
| [Bulk Video Compressor & Converter](servers/bulk-video-converter) | Compress and convert video or audio by URL: MP4, WebM, GIF, MP3; fit a size limit, cut, mute | `https://mcp.apify.com?tools=gfac/bulk-video-compressor-converter-mp4-mp3` |
| [Bulk File & Image Downloader](servers/bulk-file-downloader) | Download a list of file or image URLs into one ZIP, with file names taken from your data | `https://mcp.apify.com?tools=gfac/bulk-file-image-downloader-zip` |

## Connect

Add one or more to your MCP client (Claude, Cursor, VS Code, Windsurf…). To get all four as one server, list them together:

```json
{
  "mcpServers": {
    "gfac-tools": {
      "url": "https://mcp.apify.com?tools=gfac/korea-real-estate-transactions,gfac/bulk-image-converter-heic-avif-webp,gfac/bulk-video-compressor-converter-mp4-mp3,gfac/bulk-file-image-downloader-zip"
    }
  }
}
```

The first connection opens an Apify sign-in (OAuth). To use an API token instead, add:

```json
"headers": { "Authorization": "Bearer <APIFY_TOKEN>" }
```

Each Actor shows up as a tool named `gfac--<actor-name>`.

## Why an agent would use these

- **Korean real estate:** the official API needs a Korean data.go.kr account, a separate key approval for each dataset, XML parsing and 5-digit district codes. This tool takes "Seoul" or "Gangnam-gu" and returns English JSON.
- **Files:** most agents can't run ffmpeg or decode iPhone HEIC photos inside a chat. These tools take URLs and return converted files as download links.

## Pricing

Pay per result through your Apify account; Apify's free plan includes $5 of monthly credit. See each Actor page for current prices.

## License

Configuration and examples in this repository are MIT licensed. Real estate data comes from MOLIT via [data.go.kr](https://www.data.go.kr/data/15126469/openapi.do).

More: [Apify profile](https://apify.com/gfac) · [Articles on dev.to](https://dev.to/gfac_data)
