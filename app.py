from datetime import datetime
import os
import platform
from flask import Flask

app = Flask(__name__)

BUILD_VERSION = "v3.0-CICD-LIVE"
DEPLOYED_TAG = "adityatest728/pythonapp:v2"


@app.route("/")
def home():
    now_utc = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Azure DevOps CI/CD - {BUILD_VERSION}</title>
        <style>
            body {{
                margin: 0;
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #0f172a, #1e3a8a);
                color: #f8fafc;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
            }}
            .card {{
                background: rgba(15, 23, 42, 0.9);
                border: 2px solid #38bdf8;
                border-radius: 16px;
                padding: 32px;
                max-width: 680px;
                width: 90%;
                box-shadow: 0 20px 40px rgba(0, 0, 0, 0.45);
            }}
            .badge {{
                display: inline-block;
                background: #16a34a;
                color: #ffffff;
                padding: 6px 14px;
                border-radius: 999px;
                font-weight: bold;
                font-size: 14px;
                margin-bottom: 14px;
            }}
            h1 {{
                margin: 8px 0 12px;
                font-size: 28px;
                color: #7dd3fc;
            }}
            .grid {{
                display: grid;
                grid-template-columns: repeat(2, minmax(0, 1fr));
                gap: 12px;
                margin-top: 20px;
            }}
            .box {{
                background: #1e293b;
                padding: 14px;
                border-radius: 10px;
                border-left: 4px solid #38bdf8;
            }}
            .label {{
                font-size: 12px;
                color: #94a3b8;
                text-transform: uppercase;
            }}
            .val {{
                font-size: 15px;
                font-weight: bold;
                margin-top: 4px;
                word-break: break-word;
            }}
        </style>
    </head>
    <body>
        <div class="card">
            <div class="badge">CI/CD AUTO-DEPLOYED • {BUILD_VERSION}</div>
            <h1>Major CI/CD Push Verified on Azure App Service</h1>
            <p>
                GitHub push &rarr; Azure DevOps YAML pipeline &rarr; Docker Hub image push &rarr;
                Azure App Service auto-pull flow is working end-to-end.
            </p>
            <div class="grid">
                <div class="box">
                    <div class="label">Container Image</div>
                    <div class="val">{DEPLOYED_TAG}</div>
                </div>
                <div class="box">
                    <div class="label">Container Start Time</div>
                    <div class="val">{now_utc}</div>
                </div>
                <div class="box">
                    <div class="label">Python Runtime</div>
                    <div class="val">{platform.python_version()}</div>
                </div>
                <div class="box">
                    <div class="label">Hostname</div>
                    <div class="val">{os.uname().nodename}</div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
