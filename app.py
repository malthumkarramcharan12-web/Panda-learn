from flask import Flask, request, jsonify
from flask_cors import CORS
import openai

app = Flask(__name__)
CORS(app)

openai.api_key = "YOUR_API_KEY"

users = {
    "student": "1234",
    "admin": "admin123"
}

@app.route("/")
def home():
    return "PANDA LEARN Backend Running"

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    if users.get(data["username"]) == data["password"]:
        return jsonify({"status": "success"})
    return jsonify({"status": "fail"})

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": user_input}]
    )

    return jsonify({
        "reply": response.choices[0].message.content
    })

@app.route("/summarize", methods=["POST"])
def summarize():
    text = request.json.get("text")

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": f"Summarize: {text}"}]
    )

    return jsonify({
        "summary": response.choices[0].message.content
    })

if __name__ == "__main__":
    app.run(debug=True)
