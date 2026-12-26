import os, re, uuid
from urllib.parse import urlparse
from flask import Flask, render_template, request, jsonify, send_file
import yt_dlp

app = Flask(__name__)
DOWNLOAD_DIR = os.path.join(os.path.dirname(__file__), "downloads")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)
ALLOWED_HOSTS = ("youtube.com","youtu.be","instagram.com","facebook.com","fb.watch","tiktok.com")

def valid_url(url):
    try:
        p = urlparse(url)
        host = (p.hostname or "").lower()
        return p.scheme in ("http","https") and any(host == h or host.endswith("." + h) for h in ALLOWED_HOSTS)
    except Exception:
        return False

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/download")
def download():
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()
    quality = data.get("quality", "720")
    if not valid_url(url):
        return jsonify(error="Paste a valid YouTube, Instagram, Facebook, or TikTok link."), 400
    if quality not in ("360","720","1080","best"):
        quality = "720"
    job = uuid.uuid4().hex
    # bv*+ba merges best video + best audio (YouTube splits them, so plain
    # "best" can give a silent video). FFmpeg does the merging.
    fmt = "bv*+ba/b" if quality == "best" else f"bv*[height<={quality}]+ba/b[height<={quality}]/b"
    opts = {
        "format": fmt,
        "outtmpl": os.path.join(DOWNLOAD_DIR, job + ".%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "max_filesize": 200 * 1024 * 1024,
        "merge_output_format": "mp4",
    }
    try:
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=True)
            path = ydl.prepare_filename(info)
        if not os.path.exists(path):
            # Extension can differ after merging; find the job file.
            matches = [os.path.join(DOWNLOAD_DIR, f) for f in os.listdir(DOWNLOAD_DIR) if f.startswith(job + ".")]
            if not matches:
                return jsonify(error="Download finished but the file was not found."), 500
            path = matches[0]
        title = re.sub(r'[\\/:*?"<>|]+', "_", info.get("title") or "video")[:80]
        return send_file(path, as_attachment=True, download_name=title + os.path.splitext(path)[1])
    except Exception as e:
        return jsonify(error=f"Could not download this video: {e}"), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=False)
