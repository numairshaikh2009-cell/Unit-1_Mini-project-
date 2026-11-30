# Python Pioneer - Interactive Trivia Game

# Welcome message
print("===================================")
print("     Welcome to Python Pioneer!")
print("===================================")

name = input("Enter your name: ")

print(f"\nHello, {name}! Let's test your Python knowledge.")
print("Answer the following questions by typing A, B, C, or D.\n")

# Game loop
while True:

    score = 0

    # Questions and options
    questions = [
        {
            "question": "Who created Python?",
            "options": ["A. Dennis Ritchie", "B. Guido van Rossum",
                        "C. James Gosling", "D. Bjarne Stroustrup"],
            "answer": "B"
        },
        {
            "question": "In which year was Python created?",
            "options": ["A. 1989", "B. 1995", "C. 2000", "D. 2008"],
            "answer": "A"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
            "answer": "C"
        },
        {
            "question": "Which function is used to display output?",
            "options": ["A. input()", "B. print()", "C. display()", "D. output()"],
            "answer": "B"
        },
        {
            "question": "Which data type stores True or False?",
            "options": ["A. Integer", "B. String", "C. Float", "D. Boolean"],
            "answer": "D"
        },
        {
            "question": "What is the output of 10 / 2 in Python?",
            "options": ["A. 5", "B. 5.0", "C. 2", "D. 10"],
            "answer": "B"
        },
        {
            "question": "Which keyword is used for a condition?",
            "options": ["A. for", "B. print", "C. if", "D. input"],
            "answer": "C"
        },
        {
            "question": "Which loop runs while a condition is true?",
            "options": ["A. if loop", "B. while loop",
                        "C. switch loop", "D. print loop"],
            "answer": "B"
        },
        {
            "question": "Which function accepts input from the user?",
            "options": ["A. input()", "B. print()", "C. type()", "D. len()"],
            "answer": "A"
        },
        {
            "question": "Which operator checks equality?",
            "options": ["A. =", "B. +", "C. ==", "D. !"],
            "answer": "C"
        }
    ]

    # Display questions and check answers
    for question in questions:

        print("\n" + question["question"])

        for option in question["options"]:
            print(option)

        user_answer = input("Your answer: ").upper()

        # Check the answer
        if user_answer == question["answer"]:
            print("Correct!")
            score += 1

        elif user_answer in ["A", "B", "C", "D"]:
            print(f"Incorrect. The right answer was {question['answer']}.")
        
        else:
            print("Invalid input! The right answer was", question["answer"])

    # Display final score
    print("\n===================================")
    print(f"Quiz completed, {name}!")
    print(f"Your final score is: {score}/10")
    print("===================================")

    # Performance message
    if score >= 8:
        print("Excellent job!")
    elif score >= 5:
        print("Good effort!")
    else:
        print("You need more practice.")

    # Ask to play again
    play_again = input("\nWould you like to play again? (yes/no): ").lower()

    if play_again == "yes":
        print("\nRestarting the game...\n")

    elif play_again == "no":
        print(f"\nThank you for playing, {name}!")
        break

    else:
        print("Invalid choice. Game ended.")
        break