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
each_year_store = {}

TOP_X_TO_COUNT = 50

json_files_in_store = glob.glob("./store/*.json")

def get_year_from_filename(filename):
    year_string = filename.split("./store/Streaming_History_Audio_")[-1].split(".")[0]
    if len(year_string) > 8:
        return year_string[0:9]
    else: 
        return year_string[0:4]

for file_number in range(0, len(json_files_in_store)):
    with open(json_files_in_store[file_number], 'r') as input_file:
        print("> Processing data from ", json_files_in_store[file_number])
        input_data = json.load(input_file)
        this_year_song_store = {}
        for music_entry in input_data:
            if type(music_entry['ms_played']) is int and music_entry['ms_played'] > 5000 and music_entry['master_metadata_track_name'] is not None:
                song_key = music_entry['master_metadata_track_name'] + " - " + music_entry['master_metadata_album_artist_name']
                artist_key = music_entry['master_metadata_album_artist_name']
                album_key = music_entry['master_metadata_album_album_name']

                # SONGS ALL TIME 
                if song_store.get(song_key) is None:
                    song_store.update({ song_key : 1 })
                else:
                    song_store[song_key] += 1

                # SONGS THIS YEAR
                if this_year_song_store.get(song_key) is None:
                    this_year_song_store.update({ song_key : 1 })
                else:
                    this_year_song_store[song_key] += 1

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

            # Build each year store
            if input_data.index(music_entry) == len(input_data) - 1:
                current_year = get_year_from_filename(json_files_in_store[file_number])
                sorted_top_ten_songs_this_year = sorted(this_year_song_store.items(), key=lambda x: x[1], reverse=True)[0:10]
                each_year_store.update({ current_year : sorted_top_ten_songs_this_year })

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

print("""
 _                                            _                                   
| |_ ___  _ __    ___  ___  _ __   __ _ ___  | |__  _   _   _   _  ___  __ _ _ __ 
| __/ _ \| '_ \  / __|/ _ \| '_ \ / _` / __| | '_ \| | | | | | | |/ _ \/ _` | '__|
| || (_) | |_) | \__ \ (_) | | | | (_| \__ \ | |_) | |_| | | |_| |  __/ (_| | |   
 \__\___/| .__/  |___/\___/|_| |_|\__, |___/ |_.__/ \__, |  \__, |\___|\__,_|_|   
         |_|                      |___/             |___/   |___/                 
""")

sorted_by_ascending_year_song_store = dict(sorted(each_year_store.items()))

for year in sorted_by_ascending_year_song_store:
    print("\n---> Top 10 songs in", year, "<---")
    for i in range(0, len(sorted_by_ascending_year_song_store[year])):
        print(i + 1, "-", sorted_by_ascending_year_song_store[year][i][0], "-", sorted_by_ascending_year_song_store[year][i][1], "times")


print("""\n
╔╦╗┬ ┬┌─┐┌┐┌┬┌─┌─┐  ┌─┐┌─┐┬─┐  ┬ ┬┌─┐┬┌┐┌┌─┐
 ║ ├─┤├─┤│││├┴┐└─┐  ├┤ │ │├┬┘  │ │└─┐│││││ ┬
 ╩ ┴ ┴┴ ┴┘└┘┴ ┴└─┘  └  └─┘┴└─  └─┘└─┘┴┘└┘└─┘""")
