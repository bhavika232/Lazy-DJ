import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

load_dotenv()

SCOPE = "user-modify-playback-state user-read-playback-state"


def create_spotify_client():
    return spotipy.Spotify(auth_manager=SpotifyOAuth(
        client_id=os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret=os.getenv("SPOTIFY_CLIENT_SECRET"),
        redirect_uri=os.getenv("SPOTIFY_REDIRECT_URI"),
        scope=SCOPE,
    ))


class SpotifyController:

    def __init__(self):
        self.sp = create_spotify_client()

    def play_pause(self):
        try:
            playback = self.sp.current_playback()
            if playback and playback.get("is_playing"):
                self.sp.pause_playback()
                print("Paused")
            else:
                devices = self.sp.devices()
                device_id = devices["devices"][0]["id"]
                self.sp.start_playback(device_id=device_id)
                print("Playing")
        except Exception as e:
            print(f"play_pause error: {e}")

    def next_track(self):
        try:
            self.sp.next_track()
            print("Next track")
        except Exception as e:
            print(f"next_track error: {e}")

    def previous_track(self):
        try:
            self.sp.previous_track()
            print("Previous track")
        except Exception as e:
            print(f"previous_track error: {e}")

    def volume_up(self, step=10):
        try:
            playback = self.sp.current_playback()
            if playback:
                current_vol = playback["device"]["volume_percent"]
                new_vol = min(100, current_vol + step)
                self.sp.volume(new_vol)
                print(f"Volume up: {new_vol}%")
        except Exception as e:
            print(f"volume_up error: {e}")

    def volume_down(self, step=10):
        try:
            playback = self.sp.current_playback()
            if playback:
                current_vol = playback["device"]["volume_percent"]
                new_vol = max(0, current_vol - step)
                self.sp.volume(new_vol)
                print(f"Volume down: {new_vol}%")
        except Exception as e:
            print(f"volume_down error: {e}")

    def get_volume(self):
        try:
            playback = self.sp.current_playback()
            if playback:
                return playback["device"]["volume_percent"]
        except:
            return None