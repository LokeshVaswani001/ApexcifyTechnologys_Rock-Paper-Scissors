import unittest
from rps.game import Move, decide_winner


class TestGame(unittest.TestCase):
    def test_ties(self):
        for m in Move:
            self.assertEqual(decide_winner(m, m), "tie")

    def test_user_wins(self):
        self.assertEqual(decide_winner(Move.ROCK, Move.SCISSORS), "user")
        self.assertEqual(decide_winner(Move.PAPER, Move.ROCK), "user")
        self.assertEqual(decide_winner(Move.SCISSORS, Move.PAPER), "user")

    def test_computer_wins(self):
        self.assertEqual(decide_winner(Move.SCISSORS, Move.ROCK), "computer")
        self.assertEqual(decide_winner(Move.ROCK, Move.PAPER), "computer")
        self.assertEqual(decide_winner(Move.PAPER, Move.SCISSORS), "computer")


if __name__ == "__main__":
    unittest.main()
