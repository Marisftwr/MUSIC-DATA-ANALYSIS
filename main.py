import pandas as pd #data manipulation
import plotly.express as px #interactive graphs

table = pd.read_csv("spotify_wrapped_2025_top50_songs.csv", encoding = "latin1")

table = table.rename(columns= {
        "wrapped_2025_rank" : "rank",
        "song_title" : "title",
        "artist" : "artist",
        "streams_2025_bilions": "streams",
        "primary_genre" : "genre",
        "bpm": "BPM",
        "duration_seconds": "seconds",
        "release_year" : "release_year",
        "artist_country": "artist_country",
        "explicit" : "explicit",
        "danceability": "danceability",
        "energy" : "energy",
        "valence": "valence",
        "peak_global_chart_position" : "peak"
})
    



#filter

table = table[["BPM", "seconds", "energy", "danceability", "valence"]]

#normalizing BPM

table["BPM"] = table["BPM"]/2 #usually bpm variates between 85-190. Better to work with 0-100

#normalizing seconds

table["seconds"] = table["seconds"]/3

#we need to calculate what is common in a top 50 song (at least in 2025)
avg = table.mean()

#drawning the graph

fig = px.line_polar(r=avg.values, theta = avg.index, line_close=True, range_r=[0, 100], title="What is common in 2025 top songs on Spotify?")

fig.show()

#MAIN GOAL - MAKE THIS PROJECT MORE INTERESTING AND WITH BETTER ANALYSIS