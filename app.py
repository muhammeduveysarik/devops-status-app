from flask import Flask, jsonify
from datetime import datetime
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>DevOps Status Dashboard</title>
        <style>
            * {{ box-sizing: border-box; }}
            body {{
                margin: 0;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                font-family: Arial, sans-serif;
                color: white;
                background: linear-gradient(135deg, #07111f, #102a43);
            }}
            .card {{
                width: 90%;
                max-width: 650px;
                padding: 40px;
                border: 1px solid #334e68;
                border-radius: 20px;
                background: rgba(16, 42, 67, 0.8);
                box-shadow: 0 20px 60px rgba(0,0,0,.4);
            }}
            h1 {{ margin-top: 0; color: #38bdf8; }}
            .status {{
                display: inline-block;
                padding: 8px 16px;
                border-radius: 20px;
                color: #052e16;
                background: #4ade80;
                font-weight: bold;
            }}
            .info {{
                margin-top: 25px;
                padding: 18px;
                border-radius: 12px;
                background: #0b1f33;
                line-height: 1.8;
            }}
            code {{ color: #7dd3fc; }}
        </style>
    </head>
    <body>
        <main class="card">
            <span class="status">● SYSTEM OPERATIONAL</span>
            <h1>DevOps Status Dashboard</h1>
            <p>Docker container içerisinde çalışan Flask servisi.</p>
            <div class="info">
                <b>Container:</b> <code>{socket.gethostname()}</code><br>
                <b>Environment:</b> <code>{os.getenv("APP_ENV", "development")}</code><br>
                <b>Health endpoint:</b> <code>/health</code><br>
                <b>Server time:</b> <code>{datetime.now().strftime("%d.%m.%Y %H:%M:%S")}</code>
            </div>
        </main>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify(
        status="healthy",
        service="devops-status-app",
        timestamp=datetime.now().isoformat()
    ), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)