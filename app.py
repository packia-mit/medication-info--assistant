from flask import Flask, render_template, request, jsonify
from medication_db import search_medication, get_all_names

app = Flask(__name__)


@app.route("/")
def index():
    suggestions = get_all_names()
    return render_template("index.html", suggestions=suggestions)


@app.route("/search", methods=["GET"])
def search():
    query = request.args.get("q", "").strip()
    if not query:
        return jsonify({"error": "Please enter a medication name."}), 400

    result = search_medication(query)
    if result:
        return jsonify(result)
    else:
        return jsonify({"error": f"No information found for '{query}'. Try a common name like Ibuprofen or Amoxicillin."}), 404


if __name__ == "__main__":
    app.run(debug=True)
