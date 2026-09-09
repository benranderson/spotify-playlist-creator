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

- `tracks_file`: A text file with one track per line. The file name (without the extension) is used as the playlist name
- `keyword` (optional): An additional search term appended to each track query (falls back to the original query if no match is found)

## Track File Format

```
Song Title - Artist
Another Song
...
```

## Example

```
uv run playlist.py "tracks/Motown Anthology.txt"
uv run playlist.py "tracks/Henle Piano Album.txt" piano
```
