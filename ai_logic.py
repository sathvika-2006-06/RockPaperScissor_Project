import random

class AIPlayer:
    def __init__(self):
        self.user_moves = []

    def predict_move(self):
        if len(self.user_moves) == 0:
            return random.choice(["rock", "paper", "scissors"])

        rock = self.user_moves.count("rock")
        paper = self.user_moves.count("paper")
        scissors = self.user_moves.count("scissors")

        if rock >= paper and rock >= scissors:
            predicted = "rock"
        elif paper >= rock and paper >= scissors:
            predicted = "paper"
        else:
            predicted = "scissors"

        return predicted

    def counter_move(self):
        predicted = self.predict_move()

        if predicted == "rock":
            return "paper"
        elif predicted == "paper":
            return "scissors"
        else:
            return "rock"

    def update_history(self, move):
        self.user_moves.append(move)