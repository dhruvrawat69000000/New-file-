# 🎬 ReelSnap – Instagram Reels Downloader

Free, no-watermark Instagram Reels downloader. Built with Flask + yt-dlp.

## 🚀 Deploy on Railway (FREE – Recommended)

### Step 1: GitHub pe upload karo
1. [github.com](https://github.com) pe jao
2. New Repository banao (e.g. `reelsnap`)
3. Saari files upload karo (app.py, templates/, requirements.txt, Procfile, railway.json)

### Step 2: Railway pe deploy karo
1. [railway.app](https://railway.app) pe jao
2. **"Start a New Project"** click karo
3. **"Deploy from GitHub repo"** choose karo
4. Apna `reelsnap` repo select karo
5. Railway automatically detect karega aur deploy karega
6. **Settings → Domains → Generate Domain** se free URL milega

### ✅ Done! Tera website live hai.

---

## 🚀 Deploy on Render (Alternative FREE option)

1. [render.com](https://render.com) pe account banao
2. **New → Web Service** click karo
3. GitHub repo connect karo
4. Settings:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT --timeout 120`
5. **Free plan** select karo → Deploy

---

## 💻 Local pe run karna ho toh

```bash
pip install -r requirements.txt
python app.py
```
Browser mein jao: `http://localhost:5000`

---

## 📁 Project Structure

```
reelsnap/
├── app.py              # Flask backend
├── templates/
│   └── index.html      # Frontend UI
├── requirements.txt    # Python dependencies
├── Procfile            # For Railway/Render
└── railway.json        # Railway config
```

## ⚠️ Note
- Sirf **public** reels download ho sakti hain
- Private account ki reels nahi chalegi
- Personal use ke liye hai
