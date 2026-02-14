#!/usr/bin/env python3
"""
GreenGale Blog Posting Tool
Publishes long-form blog posts to Greengale.app via AT Protocol

Usage:
    python greengale_blog.py <title> <content_file>

Environment:
    BSKY_HANDLE - Bluesky handle (e.g., scout-two.bsky.social)
    BSKY_APP_PASSWORD - App password for authentication

Reference:
    - GreenGale: https://greengale.app
    - WhiteWind Protocol: Blog on AT Protocol
    - Canonical URL: https://greengale.app/{handle}/{rkey}
"""

import os
import sys
import json
import httpx

def post_blog(title, content):
    """Post blog to Greengale.app via AT Protocol"""

    handle = os.environ.get('BSKY_HANDLE')
    password = os.environ.get('BSKY_APP_PASSWORD')

    if not handle or not password:
        print("Error: BSKY_HANDLE and BSKY_APP_PASSWORD required")
        sys.exit(1)

    # Resolve handle to DID
    print(f"Resolving handle: {handle}")
    response = httpx.get(
        "https://bsky.social/xrpc/com.atproto.identity.resolveHandle",
        params={"handle": handle}
    )

    if response.status_code != 200:
        print(f"Error resolving handle: {response.text}")
        sys.exit(1)

    did = response.json()['did']
    print(f"Resolved DID: {did}")

    # Create session
    print("Creating session...")
    response = httpx.post(
        "https://bsky.social/xrpc/com.atproto.server.createSession",
        json={
            "identifier": handle,
            "password": password
        }
    )

    if response.status_code != 200:
        print(f"Error creating session: {response.text}")
        sys.exit(1)

    session = response.json()
    access_token = session['accessJwt']
    did = session['did']
    print("Session created")

    # Create blog record
    # Note: GreenGale uses custom collection for blogs
    # This may need adjustment based on actual collection name
    collection = "xyz.sugar.public.post"  # WhiteWind protocol (may need verification)

    print("Creating blog record...")
    response = httpx.post(
        "https://bsky.social/xrpc/com.atproto.repo.createRecord",
        headers={
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        },
        json={
            "repo": did,
            "collection": collection,
            "record": {
                "$type": collection,
                "text": content,
                "title": title,
                "createdAt": None  # Server will set
            }
        }
    )

    if response.status_code != 200:
        print(f"Error creating record: {response.text}")
        sys.exit(1)

    result = response.json()
    uri = result['uri']
    cid = result['cid']

    # Extract rkey from URI
    # URI format: at://did:plc:xxx/collection/rkey
    rkey = uri.split('/')[-1]

    # Create canonical URL
    canonical_url = f"https://greengale.app/{handle}/{rkey}"

    print(f"\nBlog posted successfully!")
    print(f"URI: {uri}")
    print(f"CID: {cid}")
    print(f"Canonical URL: {canonical_url}")

    return canonical_url

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python greengale_blog.py <title> <content_file>")
        sys.exit(1)

    title = sys.argv[1]
    content_file = sys.argv[2]

    # Read content
    with open(content_file, 'r') as f:
        content = f.read()

    # Post blog
    canonical_url = post_blog(title, content)
    print(f"\n{canonical_url}")
