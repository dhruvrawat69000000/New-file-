import os
import re
import uuid
import threading
import time
from flask import Flask, request, jsonify, send_file, render_template, after_this_request
import yt_dlp

app = Flask(__name__)

DOWNLOAD_DIR = "/tmp/reelsnap"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def cleanup_file(path, delay=60):
    """Delete file after delay seconds"""
    def _delete():
        time.sleep(delay)
        try:
            os.remove(path)
        except:
            pass
    threading.Thread(target=_delete, daemon=True).start()

def is_valid_instagram_url(url):
    pattern = r'https?://(www\.)?instagram\.com/(reel|p|tv)/[\w-]+/?'
    return bool(re.match(pattern, url))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/download', methods=['POST'])
def download():
    data = request.get_json()
    url = data.get('url', '').strip()

    if not url:
        return jsonify({'error': 'URL required'}), 400

    if not is_valid_instagram_url(url):
        return jsonify({'error': 'Invalid Instagram URL. Use a Reel, Post, or IGTV link.'}), 400

    file_id = str(uuid.uuid4())
    output_path = os.path.join(DOWNLOAD_DIR, f"{file_id}.mp4")

    ydl_opts = {
        'outtmpl': output_path,
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'merge_output_format': 'mp4',
        'quiet': True,
        'no_warnings': True,
        'noplaylist': True,
        # Spoof browser headers to avoid blocks
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Sec-Fetch-Mode': 'navigate',
        },
        'extractor_args': {
            'instagram': {
                'include_dash_manifest': ['false']
            }
        }
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = info.get('title') or info.get('description') or 'Instagram Reel'
            title = title[:60].strip()

        if not os.path.exists(output_path):
            # Try alternate filename (yt-dlp sometimes appends extension)
            alts = [f for f in os.listdir(DOWNLOAD_DIR) if f.startswith(file_id)]
            if alts:
                output_path = os.path.join(DOWNLOAD_DIR, alts[0])
            else:
                return jsonify({'error': 'Download failed. Reel might be private.'}), 500

        cleanup_file(output_path, delay=120)

        return send_file(
            output_path,
            as_attachment=True,
            download_name=f"{title}.mp4",
            mimetype='video/mp4'
        )

    except yt_dlp.utils.DownloadError as e:
        err = str(e)
        if 'private' in err.lower() or 'login' in err.lower():
            return jsonify({'error': 'This reel is private or requires login.'}), 403
        elif 'not found' in err.lower() or '404' in err:
            return jsonify({'error': 'Reel not found. Check the URL.'}), 404
        else:
            return jsonify({'error': 'Could not download. Try another URL.'}), 500
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
