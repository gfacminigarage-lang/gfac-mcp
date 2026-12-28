# Bulk File & Image Downloader MCP Server

Let your AI agent download images, PDFs and any files from a list of URLs (or an Apify dataset) into one ZIP. Name files and folders from your data, such as SKU or brand, convert or shrink images on the way, and skip duplicates.

Hosted on Apify: nothing to install. Pay only for results.

## Connect

```json
{
  "mcpServers": {
    "bulk-file-downloader": {
      "url": "https://mcp.apify.com?tools=gfac/bulk-file-image-downloader-zip"
    }
  }
}
```

The first connection opens an Apify sign-in (OAuth). To use an API token instead, add `"headers": { "Authorization": "Bearer <APIFY_TOKEN>" }`.

## Example prompts

- "Download these 300 product images into a ZIP named by SKU"
- "Save every PDF link from this list into one archive"
- "Download these images as WebP, max 1000 px wide"

## Main inputs

| Field | Meaning |
|---|---|
| `fileUrls` | File links |
| `datasetId / linkFields` | Read links from an Apify dataset |
| `fileName` | Name pattern built from your data fields (default `{name}`) |
| `makeZip` | Return one ZIP (default on) |
| `imageFormat` | original, jpeg, webp, png |
| `maxImageWidth` | Shrink images |
| `skipSameContent` | Skip duplicate files |
| `maxFiles / maxFileMb` | Limits |

Results come back as download links in the dataset.

[Actor page and pricing](https://apify.com/gfac/bulk-file-image-downloader-zip)
