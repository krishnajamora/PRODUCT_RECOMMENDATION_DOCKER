class DummyRecommender:
    def __init__(self):
        self.items = ["A", "B", "C", "D", "E"]

    def get_recommendations(self, user_id):
        idx = user_id % len(self.items)
        return self.items[idx:] + self.items[:idx]
