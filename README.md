# Video Saver — beginner project

A Flask (Python) web app. The HTML/CSS/JavaScript page sends the pasted link to
Python with `fetch("/api/download")`; Python uses `yt-dlp` to download the video
and sends the file back to the browser. That fetch call is how the frontend and
Python are linked — they run together in one Flask app, so there is no separate
linking step.

## Run on your laptop (VS Code)
1. Install Python from python.org (tick "Add Python to PATH" on Windows).
2. Open this folder in VS Code: File > Open Folder.
3. Open Terminal > New Terminal and run:
   - Windows: `py -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install libraries: `pip install -r requirements.txt`
5. Also install FFmpeg (needed to merge best video+audio): ffmpeg.org/download
6. Start: `python app.py`
7. Open http://127.0.0.1:5000 in your browser.

## Host it online
Good beginner options: Render.com or Railway.app (free/cheap tiers change often).
1. Put this folder in a GitHub repository.
2. On Render: New > Web Service > connect the repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app --timeout 300`
5. Deploy. Render gives you a public https link.

Notes: free hosts are slow, downloads use lots of bandwidth/storage, and some
sites block datacenter IPs, so a link that works on your laptop may fail online.
Never host with `debug=True` publicly — gunicorn handles that.

## Publish on Google Play
A website is not an Android app. Two routes:
1. PWA + Trusted Web Activity (Bubblewrap): make the site installable, wrap it,
   and upload the signed .aab to Play Console.
2. Capacitor: wrap the web UI in an Android shell in Android Studio.
Either way you need: a Google Play Console developer account (one-time $25),
an app icon, screenshots, a privacy policy page, a signed release bundle (.aab),
and to pass Play review.

IMPORTANT: Google Play and YouTube/Instagram/Facebook/TikTok rules generally do
not allow apps whose main purpose is downloading other people's videos from those
platforms. Such apps are commonly rejected or removed. Only offer downloading of
content users own or have rights to, and expect review problems otherwise.

## Legal note
Only download videos you own or have permission to save. Do not use this to
bypass logins, private accounts, DRM, or paywalls.
