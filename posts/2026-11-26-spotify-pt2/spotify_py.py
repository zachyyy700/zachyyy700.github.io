import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Spotify Reprise (`.py`)
    """)


@app.cell
def _():
    import os
    import spotipy
    from spotipy.oauth2 import SpotifyOAuth
    from dotenv import load_dotenv
    import pandas as pd
    # os.getcwd()
    load_dotenv("spotify_keys.env")
    return SpotifyOAuth, pd, spotipy


@app.cell
def _(SpotifyOAuth, spotipy):
    scope="user-top-read"
    sp = spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope))
    return (sp,)


@app.cell
def _(sp):
    top_artists = sp.current_user_top_artists(time_range="short_term")
    return (top_artists,)


@app.cell
def _(pd, top_artists):
    artist_df = pd.DataFrame([
        {
            "id": item["id"],
            "name": item["name"],
            "popularity": item["popularity"],
            "followers": item["followers"]["total"],
            "genres": ", ".join(item["genres"]),
            "image_url": item["images"][0]["url"] if item["images"] else None,
            "spotify_url": item["external_urls"]["spotify"],
        }
        for item in top_artists["items"]
    ])
    return (artist_df,)


@app.cell
def _(artist_df):
    artist_df


@app.cell
def _(sp):
    top_tracks = sp.current_user_top_tracks()
    return (top_tracks,)


@app.cell
def _(pd, top_tracks):
    tracks_df = pd.DataFrame([
        {
            "id": item["id"],
            "name": item["name"],
            "track_popularity": item["popularity"],
            "artist": ", ".join([a["name"] for a in item["artists"]]),
            "album_name": item["album"]["name"],
            "album_date": item["album"]["release_date"]
            # "popularity": item["popularity"],
            # "followers": item["followers"]["total"],
            # "genres": ", ".join(item["genres"]),
            # "image_url": item["images"][0]["url"] if item["images"] else None,
            # "spotify_url": item["external_urls"]["spotify"],
        }
        for item in top_tracks["items"]
    ])
    return (tracks_df,)


@app.cell
def _(tracks_df):
    tracks_df


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
