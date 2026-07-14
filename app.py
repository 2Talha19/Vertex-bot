from flask import Flask, request, render_template, jsonify, session, redirect, url_for, send_file
from bot import YourBot
import json
import os
from io import BytesIO
from datetime import datetime

app = Flask(__name__)
app.secret_key = "your-secret-key-here"

bot = YourBot()


ADMIN_PASSWORD = "admin123"



@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "").strip()
        
        if not user_message:
            return jsonify({"error": "Message is empty"}), 400
        
        print(f"📩 User: {user_message}")
        
        # Get answer
        reply = bot.ask(user_message)
        
        print(f"📤 Bot: {reply}")
        
        return jsonify({
            "reply": reply,
            "status": "success"
        })
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({"error": str(e)}), 500


@app.route("/admin", methods=["GET", "POST"])
def admin():
    if not session.get("logged_in"):
        return redirect(url_for("login"))
    
    knowledge = bot.knowledge
    
    if request.method == "POST":
        action = request.form.get("action")
        
        if action == "add":
            question = request.form.get("question", "").strip()
            answer = request.form.get("answer", "").strip()
            category = request.form.get("category", "General").strip()
            if question and answer:
                bot.teach(question, answer, category)
                return redirect(url_for("admin"))
        
        elif action == "delete":
            question = request.form.get("question", "").strip()
            if question in bot.knowledge:
                del bot.knowledge[question]
                bot.save_knowledge()
                return redirect(url_for("admin"))
        
        elif action == "bulk_import":
            bulk_data = request.form.get("bulk_data", "").strip()
            category = request.form.get("import_category", "General").strip()
            if bulk_data:
                lines = bulk_data.split("\n")
                count = 0
                for line in lines:
                    if "→" in line:
                        parts = line.split("→")
                        q = parts[0].strip()
                        a = parts[1].strip()
                        if q and a:
                            bot.teach(q, a, category)
                            count += 1
                return redirect(url_for("admin"))
    

    analytics = bot.get_analytics()
    popular = bot.get_popular_questions()
    categories = bot.get_categories()
    
    return render_template("admin.html", 
                          knowledge=knowledge, 
                          total=len(knowledge),
                          analytics=analytics,
                          popular=popular,
                          categories=categories)

@app.route("/admin/search", methods=["GET"])
def search_knowledge():
    if not session.get("logged_in"):
        return jsonify({"error": "Unauthorized"}), 401
    
    query = request.args.get("q", "").strip()
    if query:
        results = bot.search_knowledge(query)
        return jsonify(results)
    return jsonify({})

@app.route("/admin/export", methods=["GET"])
def export_knowledge():
    if not session.get("logged_in"):
        return jsonify({"error": "Unauthorized"}), 401
    
    data = bot.export_knowledge()
    return jsonify(data)

@app.route("/admin/import", methods=["POST"])
def import_knowledge():
    if not session.get("logged_in"):
        return jsonify({"error": "Unauthorized"}), 401
    
    try:
        data = request.get_json()
        count = bot.import_knowledge(data)
        return jsonify({"success": True, "count": count})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/admin/analytics", methods=["GET"])
def get_analytics():
    if not session.get("logged_in"):
        return jsonify({"error": "Unauthorized"}), 401
    
    return jsonify(bot.get_analytics())

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        password = request.form.get("password", "").strip()
        if password == ADMIN_PASSWORD:
            session["logged_in"] = True
            return redirect(url_for("admin"))
        else:
            return render_template("login.html", error="❌ Incorrect password!")
    
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop("logged_in", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)