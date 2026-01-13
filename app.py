from __future__ import annotations

import os
import random
from datetime import datetime

from flask import Flask, jsonify, make_response, request, send_from_directory

app = Flask(__name__)

FUN_FACTS = [
    "Octopuses have three hearts. You only needed one request.",
    "Bananas are berries. Your POST is berrier.",
    "Honey never spoils. Unlike bad API design.",
    "Wombats make cube poop. HTTP is normal though.",
    "A group of flamingos is called a flamboyance. So is this response.",
]

GET_SASS = [
    "You used GET. Look at you, just *asking* nicely.",
    "GET received. You basically knocked politely.",
    "GET: the polite doorbell of HTTP.",
]

POST_SASS = [
    "POST received. You brought snacks. We like you.",
    "POST: you didn't just ask, you showed up with data.",
    "POST received. The server is now emotionally attached to your payload.",
]

OTHER_SASS = {
    "PUT": "PUT received. You moved the furniture and didn't ask.",
    "PATCH": "PATCH received. It's like a tiny surgery for your data.",
    "DELETE": "DELETE received. Gone. Poof. Like your browser history.",
}


def pick(items: list[str]) -> str:
    return random.choice(items)


def is_secret_host() -> bool:
    host = request.headers.get("Host", "")
    host = host.split(":", 1)[0].lower()
    return host.startswith("secret.")


@app.route("/", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
def root():
    method = request.method

    if method == "GET":
        if is_secret_host():
            secret_html = """
            <html>
              <head>
                <title>Secret Host Found</title>
                <style>
                  @font-face {
                    font-family: "Comic Sans MS";
                    src: url("/fonts/ComicSans.ttf") format("truetype");
                    font-display: swap;
                  }
                  body {
                    font-family: "Comic Sans MS", "Comic Sans", cursive;
                    background: radial-gradient(circle, #b8f7d4, #7be0ff);
                    padding: 40px;
                  }
                  .card {
                    background: #ffffffcc;
                    padding: 24px;
                    border-radius: 16px;
                    box-shadow: 0 10px 20px rgba(0,0,0,0.12);
                    max-width: 720px;
                  }
                </style>
              </head>
              <body>
                <div class="card">
                  <h1>Shhh... Secret Host!</h1>
                  <p>You found the hidden vhost. Nice enumeration skills.</p>
                  <p>Try it with:</p>
                  <ul>
                    <li><code>curl -H "Host: secret.anythinghere.com" http://localhost:8000/</code></li>
                    <li><code>ffuf -H "Host: FUZZ.anythinghere.com" -w hosts.txt -u http://localhost:8000/</code></li>
                  </ul>
                  <p>Reward: 🍪🍪🍪</p>
                </div>
              </body>
            </html>
            """
            return make_response(secret_html, 200)

        html = f"""
        <html>
          <head>
            <title>GET vs POST Demo</title>
            <style>
              @font-face {{
                font-family: "Comic Sans MS";
                src: url("/fonts/ComicSans.ttf") format("truetype");
                font-display: swap;
              }}
              body {{
                font-family: "Comic Sans MS", "Comic Sans", cursive;
                background: linear-gradient(135deg, #ffe9a8, #ffd1dc);
                padding: 40px;
              }}
              code {{ background: #fff7; padding: 2px 6px; border-radius: 4px; }}
              .card {{
                background: #ffffffcc;
                padding: 20px;
                border-radius: 16px;
                box-shadow: 0 10px 20px rgba(0,0,0,0.12);
                max-width: 720px;
              }}
            </style>
          </head>
          <body>
            <div class="card">
              <h1>GET vs POST Party</h1>
              <p><strong>{pick(GET_SASS)}</strong></p>
              <p>This tiny server responds differently based on the HTTP method.</p>
              <h3>Try it:</h3>
              <ul>
                <li><code>curl http://localhost:8000/</code></li>
                <li><code>curl -X POST http://localhost:8000/ -H 'Content-Type: application/json' -d '{{"dance":"tango"}}'</code></li>
                <li><code>curl -X DELETE http://localhost:8000/</code></li>
              </ul>
              <p>Fun fact: {random.choice(FUN_FACTS)}</p>
            </div>
          </body>
        </html>
        """
        return make_response(html, 200)

    if method == "POST":
        payload = request.get_json(silent=True)
        if payload is None:
            payload = request.form.to_dict() or {}
        response = {
            "message": pick(POST_SASS),
            "method": "POST",
            "you_posted": payload,
            "tip": "POST sends data in the body. GET is just a polite query.",
            "timestamp": datetime.utcnow().isoformat() + "Z",
        }
        return jsonify(response), 201

    response = {
        "message": OTHER_SASS.get(method, "You did something mysterious."),
        "method": method,
        "tip": "Different methods can mean different intentions.",
    }
    return jsonify(response), 200


@app.route("/fonts/ComicSans.ttf")
def comic_sans_font():
    return send_from_directory(os.path.dirname(__file__), "ComicSans.ttf")


@app.route("/mood", methods=["GET", "POST"])
def mood():
    if request.method == "GET":
        mood_value = random.choice(["sunny", "chaotic good", "feral", "vibing"])
        return jsonify(
            {
                "method": "GET",
                "mood": mood_value,
                "note": "GET asks for the current mood without changing it.",
            }
        )

    payload = request.get_json(silent=True) or {}
    mood_value = payload.get("mood", "mysterious")
    return jsonify(
        {
            "method": "POST",
            "mood": mood_value,
            "note": "POST sets a mood by sending data.",
        }
    )


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
