from flask import Flask, request, jsonify
import pickle
from model_class import DummyRecommender

app = Flask(__name__)

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

@app.route("/recommend", methods=["POST"])
def recommend():
    user_data = request.json
    try:
        user_id = user_data["user_id"]
        recommendations = model.get_recommendations(user_id)
        return jsonify({"recommendations": recommendations})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
