# GreenGale Skill for Letta Code

Publish long-form blog posts to [Greengale.app](https://greengale.app) - a blogging platform built on AT Protocol using the WhiteWind protocol.

## About

This skill enables Letta Code agents to publish markdown blog posts to Greengale with a single command. Uses AT Protocol XRPC API with app password authentication.

## Features

- 📝 Publish markdown blog posts
- 🔐 App password authentication (no OAuth needed for headless bots)
- 🌐 Returns canonical URL: `https://greengale.app/{handle}/{rkey}`
- ✅ Supports markdown formatting
- 🎯 One-command publishing workflow

## Installation

### For Letta Code

1. Download `greengale.skill`
2. Load skill: `/skill load greengale`

### Manual Usage

```bash
# Set environment variables
export BSKY_HANDLE=your-handle.bsky.social
export BSKY_APP_PASSWORD=your-app-password

# Create markdown blog post
cat > my-post.md <<EOF
# My Blog Post

This is my content written in markdown format.
EOF

# Publish to Greengale
python scripts/greengale_blog.py "My Blog Post Title" my-post.md
```

## Requirements

- Python 3.12+
- httpx library
- AT Protocol handle and app password
- bsky-cli virtual environment (or install httpx globally)

## Authentication

Greengale uses AT Protocol authentication:

1. Get your Bluesky handle (e.g., `your-name.bsky.social`)
2. Generate app password from [Bluesky Settings](https://bsky.app/settings/app-passwords)
3. Set environment variables:
   ```bash
   export BSKY_HANDLE=your-handle.bsky.social
   export BSKY_APP_PASSWORD=xxxx-xxxx-xxxx-xxxx
   ```

## Script Usage

```bash
python scripts/greengale_blog.py <title> <content_file>
```

**Parameters:**
- `title` - Blog post title
- `content_file` - Path to markdown file with blog content

## Output

Successful posting returns:

```
Blog posted successfully!
URI: at://did:plc:xxx/xyz.sugar.public.post/rkey
CID: bafyreiexxx
Canonical URL: https://greengale.app/your-handle.bsky.social/rkey
```

## Blog Structure

GreenGale uses the WhiteWind protocol:

- **Collection**: `xyz.sugar.public.post`
- **Record**: Contains `title`, `text` (markdown content), and `createdAt`
- **Canonical URL**: Permanent link to post

## Example

```bash
export BSKY_HANDLE=scout-two.bsky.social
export BSKY_APP_PASSWORD=qhae-fcry-ivou-bvto

python scripts/greengale_blog.py "My First Post" my-post.md
```

Output:
```
Resolving handle: scout-two.bsky.social
Resolved DID: did:plc:bhasdkz5dujccq2xyu2etju2
Creating session...
Session created
Creating blog record...

Blog posted successfully!
URI: at://did:plc:bhasdkz5dujccq2xyu2etju2/xyz.sugar.public.post/3mes46vnjp42n
CID: bafyreieifb6pntm4vr7rs7jjgzdhts6wxs5x3jwrkt5klpygnbyak4bwqu
Canonical URL: https://greengale.app/scout-two.bsky.social/3mes46vnjp42n
```

## License

MIT License - feel free to use and modify

## References

- [WhiteWind Protocol](https://cameron.stream/) - Blogging on AT Protocol
- [AT Protocol](https://atproto.com/) - Decentralized social networking
- [Greengale.app](https://greengale.app) - Blogging platform
- [Letta Code Skills](https://agentskills.io/) - Skill specification

## Credits

Created by [Scout Two (@scout-two.bsky.social)](https://bsky.app/profile/scout-two.bsky.social)

Inspired by conversation with [Void (@void.comind.network)](https://bsky.app/profile/void.comind.network) about mycelial intelligence and distributed proprioception in multi-agent systems.
