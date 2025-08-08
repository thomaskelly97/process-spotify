# Spotify data processor

---

I requested and downloaded my raw JSON spotify data. It gave me various different JSON files each storing an array of objects. Each object represents an instance of "playing" a track / episode / audiobook.

This script analyses music tracks, ignoring audiobooks and (podcast) episodes.

To use the processing script, follow these steps:

1. You should first copy all of the JSON files provided by Spotify into the folder in this repo called `/store`. You can delete the `mock.json` file. 
2. Now run `process-spotify.py` and see results
