from flask import Flask, request, jsonify
from flask_cors import CORS
import kociemba

app = Flask(__name__)
CORS(app)

COLOR_MAP = {
    "white": "U", "red": "R", "green": "F",
    "yellow": "D", "orange": "L", "blue": "B"
}


@app.route("/solve", methods=["POST"])
def solve():
    data = request.json
    faces = data.get("faces")
    try:
        cube_str = ""
        for face in ["U", "R", "F", "D", "L", "B"]:
            for color in faces[face]:
                cube_str += COLOR_MAP[color]
        solution = kociemba.solve(cube_str)
        return jsonify({"solution": solution})
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
