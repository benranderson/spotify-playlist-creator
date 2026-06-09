# Spotify Playlist Creator

Create a Spotify playlist from a list of tracks.

## Setup

Set the following environment variables:

- `SPOTIPY_CLIENT_ID`
- `SPOTIPY_CLIENT_SECRET`
- `SPOTIPY_REDIRECT_URI`

## Usage

```
uv run playlist.py <tracks_file> [keyword]
```

- `tracks_file`: A text file where the first line is the playlist name and each subsequent line is a track to search for
- `keyword` (optional): An additional search term appended to each track query (falls back to the original query if no match is found)

## Track File Format

```
My Playlist Name
Song Title - Artist
Another Song
...
```

## Example

```
uv run playlist.py tracks/motown.txt
uv run playlist.py tracks/henle.txt piano
```
