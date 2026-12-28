# Bulk Video Compressor & Converter MCP Server

Let your AI agent compress and convert video and audio by URL: MP4, WebM, GIF, MP3, M4A, WAV, FLAC and OGG. Fit a size limit in MB, lower the resolution, cut a clip, mute or normalize audio, grab a thumbnail.

Hosted on Apify: nothing to install. Pay only for results.

## Connect

```json
{
  "mcpServers": {
    "bulk-video-converter": {
      "url": "https://mcp.apify.com?tools=gfac/bulk-video-compressor-converter-mp4-mp3"
    }
  }
}
```

The first connection opens an Apify sign-in (OAuth). To use an API token instead, add `"headers": { "Authorization": "Bearer <APIFY_TOKEN>" }`.

## Example prompts

- "Compress this video to under 25 MB for email: <url>"
- "Extract the audio from these videos as MP3"
- "Make a 5-second GIF from 0:30 of this clip"

## Main inputs

| Field | Meaning |
|---|---|
| `mediaUrls` | Video or audio links |
| `format` | mp4, webm, gif, mp3, m4a, wav, flac, ogg |
| `maxResolution` | original, 1080, 720, 480, 360 |
| `level` | small, balanced, high |
| `targetMb` | Fit under this size |
| `startTime / endTime` | Cut a clip |
| `mute / normalizeAudio` | Audio options |
| `thumbnail` | Also return a still image |

Results come back as download links in the dataset.

[Actor page and pricing](https://apify.com/gfac/bulk-video-compressor-converter-mp4-mp3)
