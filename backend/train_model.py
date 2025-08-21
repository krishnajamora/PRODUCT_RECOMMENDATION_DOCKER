from model_class import DummyRecommender
import pickle

model = DummyRecommender()

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("Model saved as model.pkl")
