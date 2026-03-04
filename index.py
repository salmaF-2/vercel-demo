from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Ma Démo DevOps sur Vercel ! ⚡</h1><p>Déploiement automatique via GitHub.</p>"

@app.route('/about')
def about():
    return "C'est une route secondaire sur mon PaaS."