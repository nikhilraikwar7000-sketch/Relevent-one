MUMMY-PAPA ANNIVERSARY WEBSITE — VERCEL READY

This is your Flask + Python project prepared for Vercel.

FASTEST DEPLOY METHOD (GitHub + Vercel)
1. Extract this ZIP on your computer.
2. Create a GitHub account if you do not already have one.
3. On GitHub, create a New repository (for example: mummy-papa-anniversary).
4. Upload all files and folders from THIS extracted project to the repository root.
   Important: app.py, requirements.txt, templates/, and public/ must be at the root.
5. Open https://vercel.com and sign up/log in (Continue with GitHub is easiest).
6. Click Add New -> Project, import the GitHub repository.
7. Keep the detected Python/Flask settings; do not set a custom Output Directory.
8. Click Deploy. When it finishes, Vercel gives you a public https://....vercel.app link.
9. Open that link on your phone to test all pages and photos.

OPTIONAL SECRET KEY (recommended)
In Vercel Project -> Settings -> Environment Variables, add:
Name: SECRET_KEY
Value: a long random secret string
Then redeploy.

LOCAL RUN
pip install -r requirements.txt
python app.py
Open http://127.0.0.1:5000

NOTES
- This is a Flask app, not a static-only site. Vercel supports Flask deployments.
- CSS and photos are placed under public/static/ for Vercel static delivery.
- Your three photos and the five HTML template pages are included.
- Music is not included; the original ZIP had only a MUSIC_HERE.txt placeholder.
