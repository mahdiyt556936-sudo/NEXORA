
from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="fa" dir="rtl">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>NEXORA</title>
        <style>
            body {
                background: #070b16;
                color: white;
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 60px 15px;
            }
            .box {
                max-width: 450px;
                margin: auto;
                padding: 35px 20px;
                border: 1px solid #087cff;
                border-radius: 20px;
                box-shadow: 0 0 25px #087cff55;
            }
            h1 {
                color: #168cff;
                font-size: 42px;
            }
            p {
                color: #c5d5ef;
                font-size: 18px;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h1>♛ NEXORA</h1>
            <h2>پنل مدیریت بازیکنان</h2>
            <p>سیستم NEXORA با موفقیت راه‌اندازی شد.</p>
            <p>به دنیای سلطنتی گیمینگ خوش آمدید!</p>
        </div>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
  
