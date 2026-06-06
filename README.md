# spotify gesture controller 🎵

control spotify using just your hand gestures through your webcam. no keyboard, no mouse, just vibes.

built this as a fun computer vision project using python, opencv, mediapipe, and spotipy.

---

## gestures

| gesture | action |
|---|---|
| open palm | play / pause |
| one finger up | volume up |
| three fingers up | volume down |
| two fingers tilted right | next track |
| two fingers tilted left | previous track |

---

## setup

### 1. clone the repo
```bash
git clone https://github.com/bhavika232/Lazy-DJ.git
cd spotify-controller
```

### 2. install dependencies
```bash
pip install opencv-python mediapipe spotipy python-dotenv
```

### 3. set up spotify
- go to [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard)
- create an app and set the redirect URI to `http://127.0.0.1:8888/callback`
- grab your client ID and secret

### 4. create a `.env` file
```
SPOTIFY_CLIENT_ID=your_client_id
SPOTIFY_CLIENT_SECRET=your_client_secret
SPOTIFY_REDIRECT_URI=http://127.0.0.1:8888/callback
```

### 5. run it
```bash
python hand_detection.py
```

first run will open a browser asking you to log in to spotify and approve access. after that it'll just work.

---

## notes

- make sure spotify is open and playing before running
- works with both left and right hand
- press `q` to quit

---

## tech stack

- python
- opencv
- mediapipe
- spotipy
