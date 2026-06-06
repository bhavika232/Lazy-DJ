#import os
#from dotenv import load_dotenv
from spotify_controller import SpotifyController

#load_dotenv()

sp = SpotifyController()
sp.sp.pause_playback()

#playback = sp.sp.current_playback()
#print(playback) to get the api terms of spotipy