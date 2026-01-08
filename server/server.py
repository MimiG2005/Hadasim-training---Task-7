from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if not file:
        return jsonify({"success": False, "message": "No file provided"}), 400
    
    print(f"Received file: {file.filename}")
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(host="localhost", port=8000)

