from typing import Dict
from .game import Move, random_move, decide_winner


BANNER = """\
==============================
   Rock – Paper – Scissors
==============================
Type: rock / paper / scissors
(or r / p / s). Q to quit.
"""


def play() -> None:
    print(BANNER)
    scores: Dict[str, int] = {"user": 0, "computer": 0, "tie": 0}

    while True:
        raw = input("Your move (r/p/s or word, Q to quit): ").strip()
        if raw.lower() in {"q", "quit", "exit"}:
            break
        try:
            user_move = Move.from_text(raw)
        except ValueError:
            print(f"Invalid choice. Try one of: {', '.join(Move.all_values())} or r/p/s.")
            continue

        comp_move = random_move()
        result = decide_winner(user_move, comp_move)

        print(f"You: {user_move.value}  |  Computer: {comp_move.value}")
        if result == "tie":
            print("Result: It's a tie.")
        elif result == "user":
            print("Result: You win! 🎉")
        else:
            print("Result: Computer wins. 💻")

        scores[result] += 1
        print(f"Score  You {scores['user']}  |  Computer {scores['computer']}  |  Ties {scores['tie']}\n")

    print("\nThanks for playing!")
    print(f"Final Score — You {scores['user']} | Computer {scores['computer']} | Ties {scores['tie']}")


if __name__ == "__main__":
    play()
