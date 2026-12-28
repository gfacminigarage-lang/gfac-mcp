# Bulk Image Converter & Compressor MCP Server

Let your AI agent convert and compress images by URL. Reads iPhone **HEIC**, JPG, PNG, WebP, **AVIF**, GIF, TIFF and SVG. Writes WebP, AVIF, JPG or PNG.

Hosted on Apify: nothing to install. Pay only for results.

## Connect

```json
{
  "mcpServers": {
    "bulk-image-converter": {
      "url": "https://mcp.apify.com?tools=gfac/bulk-image-converter-heic-avif-webp"
    }
  }
}
```

The first connection opens an Apify sign-in (OAuth). To use an API token instead, add `"headers": { "Authorization": "Bearer <APIFY_TOKEN>" }`.

## Example prompts

- "Convert these iPhone HEIC photos to JPG: <urls>"
- "Compress these product images to under 200 KB as WebP"
- "Resize these images to max 1200 px wide and zip them"

## Main inputs

| Field | Meaning |
|---|---|
| `imageUrls` | Image links to convert |
| `format` | webp, avif, jpeg, png |
| `quality` | 1-100, default 80 |
| `targetKb` | Target file size in KB |
| `maxWidth / maxHeight` | Resize limits |
| `fit` | inside or cover |
| `makeZip` | Also return one ZIP |
| `lossless` | Lossless WebP/AVIF |
| `keepMetadata` | Keep EXIF |

Results come back as download links in the dataset.

[Actor page and pricing](https://apify.com/gfac/bulk-image-converter-heic-avif-webp)
