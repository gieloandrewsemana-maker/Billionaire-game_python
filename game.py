import time
import threading

BILLION_MONEY = 1_000_000_000.0
current_prize = 0

class Question:
    def __init__(self, text, choices, correct_answer, points):
        self.text = text
        self.choices = choices
        self.correct_answer = correct_answer
        self.points = points

    def display(self, number):
        print(f"\nFor {self.points} points")
        print(f"Question {number}. {self.text}")
        for c in self.choices:
            print(c)

    def is_correct(self, ans):
        return ans.upper() == self.correct_answer.upper()


# TIMER FUNCTION
def ask_with_timer():
    user_answer = [None]
    done = [False]

    def timer():
        for sec in range(10, 0, -1):
            if done[0]:
                return
            print(f"Time left: {sec} seconds")
            time.sleep(1)
        print("Time's up!")

    # Start timer thread
    t = threading.Thread(target=timer)
    t.start()

    # Ask user
    ans = input("Enter the correct answer: \n").upper()
    user_answer[0] = ans
    done[0] = True

    return user_answer[0]


def wants_to_exit():
    ch = input("Continue playing? (yes/no): ").lower()
    return ch == "no"


def deduct_points(points):
    global current_prize
    current_prize -= (points / 100.0) * BILLION_MONEY
    if current_prize < 0:
        current_prize = 0


# MAIN GAME
def main():
    global current_prize

    print("============== WELCOME TO WHO WANTS TO BE A BILLIONAIRE =============")
    print("Directions: Answer all questions correctly to win the Billion Money! Each question has a")
    print("corresponding point value; the higher the points, the more difficult the question.")
    print()
    print("Note: If you answer a question incorrectly, the points for that question will be deducted from")
    print("your total prize. For example, if you miss a 10-point question, 10% will be deducted from")
    print("your Billion Money.");
    print()
    print("I Agree to the Terms and Conditions. \n")

    # Agreement
    while True:
        ag = input("Enter Y(Yes) or N(No) to Proceed: ").upper()
        if ag in ["Y", "N"]:
            break
        print("Invalid input. Please enter Y or N.")

    if ag == "N":
        print("You must agree to play. Exiting game.")
        return

    print("\nLet's begin!")
    print(f"Prize: {BILLION_MONEY:,.2f}")

    questions = [
        # EASY
        Question("What color is the sky on a clear day?",
                 ["A. Green", "B. Blue", "C. Red", "D. Yellow"],
                 "B", 5),

        Question("How many days are in a week?",
                 ["A. 5", "B. 6", "C. 7", "D. 8"],
                 "C", 5),

        Question("What is 2 + 2?",
                 ["A. 3", "B. 4", "C. 5", "D. 6"],
                 "B", 5),

        # MEDIUM
        Question("What is the capital city of the Philippines?",
                 ["A. Davao City", "B. Quezon City", "C. Manila", "D. Cebu City"],
                 "C",10),

        Question("What is the capital of France?",
                 ["A. London", "B. Paris", "C. Rome", "D. Berlin"],
                 "B",10),

        Question("What is 15 × 3?",
                 ["A. 35", "B. 40", "C. 45", "D. 50"],
                 "C",10),

        # HARD
        Question("What is the smallest country in the world?",
                 ["A. Monaco", "B. Vatican City", "C. San Marino", "D. Liechtenstein"],
                 "B",20),

        Question("In which year did World War II end?",
                 ["A. 1943", "B. 1944", "C. 1945", "D. 1946"],
                 "C",20),

        Question("What is the square root of 144?",
                 ["A. 10", "B. 11", "C. 12", "D. 13"],
                 "C",20)
    ]

    # Gameplay loop
    for i, q in enumerate(questions, start=1):
        q.display(i)
        ans = ask_with_timer()

        if ans is None or ans == "":
            print("No answer detected. Time's up!")
            deduct_points(q.points)
            break

        if q.is_correct(ans):
            current_prize += q.points
            print(f"Correct! Your current prize is: ${current_prize:,.2f}")
        else:
            deduct_points(q.points)
            print(f"Incorrect! Your current prize is: ${current_prize:,.2f}")
            break

        if wants_to_exit():
            print(f"Thanks for playing! You won: ${current_prize:,.2f}")
            break

main()