import random
from enum import Enum
from typing import Literal


class Move(Enum):
    ROCK = "rock"
    PAPER = "paper"
    SCISSORS = "scissors"

    @staticmethod
    def from_text(text: str) -> "Move":
        """Parse user input into a Move. Accepts r/p/s and full words."""
        t = text.strip().lower()
        short = {"r": "rock", "p": "paper", "s": "scissors"}
        if t in short:
            t = short[t]
        for m in Move:
            if m.value == t:
                return m
        raise ValueError("Invalid move")

    @staticmethod
    def all_values() -> list[str]:
        return [m.value for m in Move]


def random_move() -> Move:
    """Computer makes a random choice."""
    return random.choice(list(Move))


def decide_winner(user: Move, comp: Move) -> Literal["user", "computer", "tie"]:
    """Return who won given two moves."""
    if user == comp:
        return "tie"
    beats = {
        Move.ROCK: Move.SCISSORS,
        Move.PAPER: Move.ROCK,
        Move.SCISSORS: Move.PAPER,
    }
    return "user" if beats[user] == comp else "computer"
