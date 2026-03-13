def quiz_app():
    print("=== Python Programming Quiz ===")
    
    questions = [
        {
            'question': "What is the correct way to create a list in Python?",
            'options': ['A) list = {}', 'B) list = []', 'C) list = ()', 'D) list = ""'],
            'answer': 'B',
            'explanation': 'Square brackets [] are used to create lists in Python'
        },
        {
            'question': "Which keyword is used to define a function in Python?",
            'options': ['A) function', 'B) func', 'C) def', 'D) define'],
            'answer': 'C',
            'explanation': 'The "def" keyword is used to define functions in Python'
        },
        {
            'question': "What will len('Hello') return?",
            'options': ['A) 4', 'B) 5', 'C) 6', 'D) Error'],
            'answer': 'B',
            'explanation': 'The string "Hello" has 5 characters, so len() returns 5'
        },
        {
            'question': "Which of these is NOT a valid Python data type?",
            'options': ['A) int', 'B) float', 'C) char', 'D) bool'],
            'answer': 'C',
            'explanation': 'Python does not have a "char" data type. Single characters are strings'
        },
        {
            'question': "What does the range(3) function produce?",
            'options': ['A) [1, 2, 3]', 'B) [0, 1, 2]', 'C) [0, 1, 2, 3]', 'D) [3]'],
            'answer': 'B',
            'explanation': 'range(3) produces numbers from 0 up to (but not including) 3'
        }
    ]
    
    score = 0
    total = len(questions)
    
    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}/{total}:")
        print(q['question'])
        for option in q['options']:
            print(option)
        
        while True:
            answer = input("\nYour answer (A/B/C/D): ").upper().strip()
            if answer in ['A', 'B', 'C', 'D']:
                break
            print("Please enter A, B, C, or D")
        
        if answer == q['answer']:
            print("✓ Correct!")
            score += 1
        else:
            print(f"✗ Wrong! The correct answer is {q['answer']}")
        
        print(f"Explanation: {q['explanation']}")
        
        if i < total:
            input("Press Enter for next question...")
    
    print(f"\n=== Quiz Complete ===")
    print(f"Your score: {score}/{total} ({score/total*100:.0f}%)")
    
    if score == total:
        print("Perfect! You're a Python expert! 🎉")
    elif score >= total * 0.8:
        print("Great job! You know your Python well! 👍")
    elif score >= total * 0.6:
        print("Not bad! Keep studying Python! 📚")
    else:
        print("Keep practicing! Python takes time to master! 💪")
if __name__ == "__main__":
   quiz_app()  # Replace with actual function name
    