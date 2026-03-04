import os
from datetime import datetime
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    now = datetime.now().strftime("%H:%M:%S")
    
    env_status = os.getenv("APP_ENV", "Production (Défaut)")

    html_content = f"""
    <body style="font-family: sans-serif; text-align: center; background: #fafafa; padding: 50px;">
        <div style="max-width: 600px; margin: auto; background: white; padding: 30px; border-radius: 15px; box-shadow: 0 10px 25px rgba(0,0,0,0.1);">
            <h1 style="color: #0070f3;">🚀 Démo PaaS Avancée</h1>
            <p style="font-size: 1.2em;">Statut du déploiement : <strong style="color: #00bb00;">Succès ✅</strong></p>
            <hr style="border: 0; height: 1px; background: #eee;">
            
            <div style="text-align: left; margin: 20px 0;">
                <p><strong>🌍 Environnement :</strong> {env_status}</p>
                <p><strong>⏰ Heure Serveur :</strong> {now}</p>
                <p><strong>🛠️ Plateforme :</strong> Vercel Serverless (Python)</p>
            </div>

            <p style="color: #666; font-style: italic;">Modifié via GitHub -> Déployé par Vercel</p>
            <a href="/api/health" style="display: inline-block; padding: 10px 20px; background: #0070f3; color: white; text-decoration: none; border-radius: 5px;">Voir l'API Status</a>
        </div>
    </body>
    """
    return html_content

@app.route('/api/health')
def health():
    return jsonify({
        "status": "UP",
        "deployment": "CI/CD Pipeline",
        "framework": "Flask",
        "message": "Le micro-service répond correctement"
    })

if __name__ == "__main__":
    app.run(debug=True)