# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "spotipy>=2.26.0",
# ]
# ///
"""
Create a Spotify playlist from a list of tracks.

Set environment variables: SPOTIPY_CLIENT_ID, SPOTIPY_CLIENT_SECRET, SPOTIPY_REDIRECT_URI
Usage: uv run playlist.py <tracks_file> [keyword]
"""

import sys
from pathlib import Path

import spotipy
from spotipy.oauth2 import SpotifyOAuth

BATCH_SIZE = 100  # Spotify API limit for adding tracks per request


def main():
    if len(sys.argv) < 2:
        print("Usage: uv run playlist.py <tracks_file> [keyword]")
        sys.exit(1)
    tracks_file = Path(sys.argv[1])
    keyword = sys.argv[2] if len(sys.argv) > 2 else None

    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope="playlist-modify-public"))
    print(f"Logged in as: {sp.me()['display_name']}")

    lines = tracks_file.read_text().strip().splitlines()
    playlist_name = lines[0]
    track_names = lines[1:]
    print(f"Playlist: {playlist_name}")
    print(f"Searching for {len(track_names)} tracks...")
    if keyword:
        print(f"Using keyword: '{keyword}' (with fallback to original)")

    track_uris = []
    not_found = []
    for i, name in enumerate(track_names, 1):
        queries = [f"{name} {keyword}", name] if keyword else [name]
        uri = None
        for q in queries:
            items = sp.search(q=q, type="track", limit=1)["tracks"]["items"]
            if items:
                uri = items[0]["uri"]
                break
        if uri:
            track_uris.append(uri)
            print(f"  [{i}/{len(track_names)}] ✓ {name}")
        else:
            not_found.append(name)
            print(f"  [{i}/{len(track_names)}] ✗ {name}")

    print(f"Found {len(track_uris)}, not found {len(not_found)}")

    playlist = sp.current_user_playlist_create(playlist_name)
    for i in range(0, len(track_uris), BATCH_SIZE):
        sp.playlist_add_items(playlist["id"], track_uris[i : i + BATCH_SIZE])

    print(f"Created: {playlist['external_urls']['spotify']}")

    if not_found:
        print("\nNot found:")
        for name in not_found:
            print(f"  - {name}")


if __name__ == "__main__":
    main()
