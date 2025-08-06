import json
import glob
from itertools import islice

print("""
╔═╗┌─┐┌─┐┌┬┐┬┌─┐┬ ┬  ╔═╗┬─┐┌─┐┌─┐┌─┐┌─┐┌─┐┌─┐┬─┐
╚═╗├─┘│ │ │ │├┤ └┬┘  ╠═╝├┬┘│ ││  ├┤ └─┐└─┐│ │├┬┘
╚═╝┴  └─┘ ┴ ┴└   ┴   ╩  ┴└─└─┘└─┘└─┘└─┘└─┘└─┘┴└─\n""")

song_store = {}
artist_store = {}
album_store = {}

TOP_X_TO_COUNT = 50

json_files_in_store = glob.glob("./store/*.json")

for file_number in range(0, len(json_files_in_store)):
    with open(json_files_in_store[file_number], 'r') as input_file:
        print("> Processing data from ", json_files_in_store[file_number])
        input_data = json.load(input_file)
        for music_entry in input_data:
            if type(music_entry['ms_played']) is int and music_entry['ms_played'] > 5000 and music_entry['master_metadata_track_name'] is not None:
                song_key = music_entry['master_metadata_track_name'] + " - " + music_entry['master_metadata_album_artist_name']
                artist_key = music_entry['master_metadata_album_artist_name']
                album_key = music_entry['master_metadata_album_album_name']

                # SONGS
                if song_store.get(song_key) is None: # If track is not in store add it 
                    song_store.update({ song_key : 1 })
                else: # Track is in store, increment count
                    song_store[song_key] += 1

                # ARTISTS 
                if artist_store.get(artist_key) is None:
                    artist_store.update({ artist_key : 1 })
                else: 
                    artist_store[artist_key] += 1

                # ALBUMS 
                if album_store.get(album_key) is None:
                    album_store.update({ album_key : 1 })
                else: 
                    album_store[album_key] += 1


sorted_top_ten_songs_all_time = sorted(song_store.items(), key=lambda x: x[1], reverse=True)[0:TOP_X_TO_COUNT]
sorted_top_ten_artists_all_time = sorted(artist_store.items(), key=lambda x: x[1], reverse=True)[0:TOP_X_TO_COUNT]
sorted_top_ten_albums_all_time = sorted(album_store.items(), key=lambda x: x[1], reverse=True)[0:TOP_X_TO_COUNT]

print("""
┬ ┬┌─┐┬ ┬┬─┐  ┌┬┐┌─┐┌─┐  ┌─┐┌─┐┌┐┌┌─┐┌─┐  ┌─┐┌─┐  ┌─┐┬  ┬    ┌┬┐┬┌┬┐┌─┐
└┬┘│ ││ │├┬┘   │ │ │├─┘  └─┐│ │││││ ┬└─┐  │ │├┤   ├─┤│  │     │ ││││├┤ 
 ┴ └─┘└─┘┴└─   ┴ └─┘┴    └─┘└─┘┘└┘└─┘└─┘  └─┘└    ┴ ┴┴─┘┴─┘   ┴ ┴┴ ┴└─┘
""")

for i in range(0, TOP_X_TO_COUNT):
    print(i + 1, "-", sorted_top_ten_songs_all_time[i][0], " - ", sorted_top_ten_songs_all_time[i][1], "times")

print("""
┬ ┬┌─┐┬ ┬┬─┐  ┌┬┐┌─┐┌─┐  ┌─┐┬─┐┌┬┐┬┌─┐┌┬┐┌─┐  ┌─┐┌─┐  ┌─┐┬  ┬    ┌┬┐┬┌┬┐┌─┐
└┬┘│ ││ │├┬┘   │ │ │├─┘  ├─┤├┬┘ │ │└─┐ │ └─┐  │ │├┤   ├─┤│  │     │ ││││├┤ 
 ┴ └─┘└─┘┴└─   ┴ └─┘┴    ┴ ┴┴└─ ┴ ┴└─┘ ┴ └─┘  └─┘└    ┴ ┴┴─┘┴─┘   ┴ ┴┴ ┴└─┘
""")

for i in range(0, TOP_X_TO_COUNT):
    print(i + 1, "-", sorted_top_ten_artists_all_time[i][0], " - ", sorted_top_ten_artists_all_time[i][1], "times")

print("""
┬ ┬┌─┐┬ ┬┬─┐  ┌┬┐┌─┐┌─┐  ┌─┐┬  ┌┐ ┬ ┬┌┬┐┌─┐  ┌─┐┌─┐  ┌─┐┬  ┬    ┌┬┐┬┌┬┐┌─┐
└┬┘│ ││ │├┬┘   │ │ │├─┘  ├─┤│  ├┴┐│ ││││└─┐  │ │├┤   ├─┤│  │     │ ││││├┤ 
 ┴ └─┘└─┘┴└─   ┴ └─┘┴    ┴ ┴┴─┘└─┘└─┘┴ ┴└─┘  └─┘└    ┴ ┴┴─┘┴─┘   ┴ ┴┴ ┴└─┘
""")

for i in range(0, TOP_X_TO_COUNT):
    print(i + 1, "-", sorted_top_ten_albums_all_time[i][0], " - ", sorted_top_ten_albums_all_time[i][1], "times")


print("""\n
╔╦╗┬ ┬┌─┐┌┐┌┬┌─┌─┐  ┌─┐┌─┐┬─┐  ┬ ┬┌─┐┬┌┐┌┌─┐
 ║ ├─┤├─┤│││├┴┐└─┐  ├┤ │ │├┬┘  │ │└─┐│││││ ┬
 ╩ ┴ ┴┴ ┴┘└┘┴ ┴└─┘  └  └─┘┴└─  └─┘└─┘┴┘└┘└─┘""")