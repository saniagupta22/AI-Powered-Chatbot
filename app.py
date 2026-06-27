from flask import Flask, render_template, request, jsonify
from chatbot import get_response
from database import create_db, save_chat

app = Flask(__name__)
create_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    print("Chat route called")
    user_message = request.json["message"]
    print("User:", user_message)
    response = get_response(user_message)
    print("Bot:", response)
   # save_chat(user_message, response)
    
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
