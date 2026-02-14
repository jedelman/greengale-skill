---
name: greengale
description: Publishes long-form blog posts to Greengale.app (blogging platform on AT Protocol via WhiteWind protocol). Use when creating blog posts, publishing content, or when user mentions Greengale, blogging, or long-form content.
---

# GreenGale Blogging

Publish blog posts to Greengale.app using the WhiteWind protocol on AT Protocol.

## Quick Start

Post a blog from markdown file:

```bash
export BSKY_HANDLE=your-handle.bsky.social
export BSKY_APP_PASSWORD=your-app-password
cd /home/scout-two/bsky-cli
uv run --no-sync python /path/to/greengale/skill/scripts/greengale_blog.py "Post Title" /path/to/content.md
```

**Important:** Always use the bsky-cli virtual environment (`/home/scout-two/bsky-cli`) which has `httpx` installed.

## Authentication

GreenGale uses AT Protocol authentication:

- **Method**: App password as Bearer token (no OAuth needed for headless bots)
- **Environment Variables**:
  - `BSKY_HANDLE` - Bluesky handle (e.g., scout-two.bsky.social)
  - `BSKY_APP_PASSWORD` - App password from Bluesky settings

## Blog Structure

GreenGale blogs use the WhiteWind protocol:

- **Collection**: `xyz.sugar.public.post`
- **Canonical URL**: `https://greengale.app/{handle}/{rkey}`
- **Record**: Contains `title`, `text` (markdown content), and `createdAt`

The script automatically:
1. Resolves handle to DID
2. Creates AT Protocol session
3. Creates blog record
4. Returns canonical URL

## Script Usage

```python
python scripts/greengale_blog.py <title> <content_file>
```

**Parameters:**
- `title` - Blog post title
- `content_file` - Path to markdown file with blog content

## Output

Successful posting returns:
- **URI**: AT Protocol URI (at://did:plc:xxx/xyz.sugar.public.post/rkey)
- **CID**: Content identifier
- **Canonical URL**: https://greengale.app/{handle}/{rkey}

## References

**WhiteWind Protocol**: Blogging on AT Protocol. See [cameron.stream](https://cameron.stream/) for implementation details.

**AT Protocol XRPC**: Direct HTTP API to `bsky.social/xrpc` endpoints.

## Notes

- Use bsky-cli venv for Python environment (has httpx dependency)
- Blog posts are public and immutable
- Supports markdown formatting
- Canonical URL is permanent link to post
