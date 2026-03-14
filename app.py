from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

API_KEY = os.environ.get("GOOGLE_API_KEY")

@app.route("/check_url", methods=["POST"])
def check_url():

    data = request.get_json()
    url = data["url"]

    endpoint = "https://safebrowsing.googleapis.com/v4/threatMatches:find"

    payload = {
        "client": {
            "clientId": "securo",
            "clientVersion": "1.0"
        },
        "threatInfo": {
            "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING","UNWANTED_SOFTWARE"],
            "platformTypes": ["ANY_PLATFORM"],
            "threatEntryTypes": ["URL"],
            "threatEntries": [{"url": url}]
        }
    }

    response = requests.post(
        endpoint + "?key=" + API_KEY,
        json=payload
    )

    result = response.json()

    if "matches" in result:
        return jsonify({"danger": True})
    else:
        return jsonify({"danger": False})


if __name__ == "__main__":
    app.run()