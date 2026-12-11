import os
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__, static_folder="public/static", static_url_path="/static")
app.secret_key = os.environ.get("SECRET_KEY", "local-dev-only-change-me")

LEVELS = [
    {"title": "Mood Check", "emoji": "🌷", "question": "आज आप दोनों का मूड कैसा है?", "hint": "आज का दिन मुस्कुराने और खुश रहने के नाम!", "choices": ["😊 बहुत खुश", "🥰 प्यार भरा", "✨ उत्साहित", "😌 सुकून भरा"], "reward": "आप दोनों की मुस्कान ही घर की सबसे प्यारी रौनक है। ❤️"},
    {"title": "Appreciation Challenge", "emoji": "💝", "question": "एक-दूसरे की कौन-सी बात आपको सबसे ज्यादा पसंद है?", "hint": "एक-दूसरे को दिल से अपनी पसंदीदा बात बताइए।", "choices": ["उनकी परवाह ❤️", "उनकी मुस्कान 😊", "उनका साथ 🤝", "उनका प्यार और अपनापन 💗"], "reward": "एक-दूसरे की खूबियाँ पहचानना भी प्यार जताने का खूबसूरत तरीका है। 🌸"},
    {"title": "Memory Lane", "emoji": "📸", "question": "आप दोनों की साथ बिताई सबसे प्यारी याद कौन-सी है?", "hint": "थोड़ा यादों में खो जाइए और एक-दूसरे को वो किस्सा सुनाइए।", "choices": ["शादी के शुरुआती दिन 🌹", "परिवार के साथ बिताया पल 🏡", "कोई यादगार यात्रा ✈️", "कोई मजेदार किस्सा 😂"], "reward": "आपकी हर साझा याद हमारे परिवार की अनमोल धरोहर है। 💗"},
    {"title": "One Beautiful Promise", "emoji": "🤝", "question": "आने वाले सालों के लिए आप दोनों कौन-सा प्यारा वादा करेंगे?", "hint": "एक-दूसरे के लिए थोड़ा और समय और ढेर सारी मुस्कान!", "choices": ["हम साथ में समय बिताएँगे ❤️", "हम छोटी खुशियाँ मनाएँगे 🎉", "हम एक-दूसरे का साथ देंगे 🤝", "हम हमेशा मुस्कुराते रहेंगे 🌸"], "reward": "आप दोनों का साथ यूँ ही बना रहे। आने वाला हर साल पहले से ज्यादा खूबसूरत हो। ✨"}
]

@app.route('/')
def home():
    session.setdefault('completed', [])
    return render_template('index.html', completed=session['completed'])

@app.route('/quest')
def quest():
    completed = session.get('completed', [])
    level = min(len(completed), len(LEVELS)-1)
    return render_template('quest.html', levels=LEVELS, completed=completed, level=level, show_hearts=False)

@app.route('/answer', methods=['POST'])
def answer():
    completed = session.get('completed', [])
    level = int(request.form.get('level', 0))
    if level == len(completed) and level < len(LEVELS):
        completed.append(level)
        session['completed'] = completed
    return render_template('quest.html', levels=LEVELS, completed=completed,
                           level=min(level, len(LEVELS)-1), show_hearts=True)

@app.route('/little-things')
def little_things():
    return render_template('little_things.html', completed=session.get('completed', []))

@app.route('/my-letter')
def my_letter():
    return render_template('my_letter.html', completed=session.get('completed', []))

@app.route('/surprise')
def surprise():
    return render_template('surprise.html', completed=session.get('completed', []))

@app.route('/reset')
def reset():
    session['completed'] = []
    return redirect(url_for('quest'))

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
