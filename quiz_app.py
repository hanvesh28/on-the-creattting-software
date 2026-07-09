import random

class QuizApp:
    def __init__(self):
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["London", "Paris", "Berlin", "Madrid"],
                "correct": 1
            },
            {
                "question": "Which planet is known as the Red Planet?",
                "options": ["Venus", "Mars", "Jupiter", "Saturn"],
                "correct": 1
            },
            {
                "question": "What is the largest ocean on Earth?",
                "options": ["Atlantic", "Indian", "Pacific", "Arctic"],
                "correct": 2
            },
            {
                "question": "Who wrote 'Romeo and Juliet'?",
                "options": ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"],
                "correct": 1
            },
            {
                "question": "What is the smallest prime number?",
                "options": ["0", "1", "2", "3"],
                "correct": 2
            },
            {
                "question": "Which country is home to the kangaroo?",
                "options": ["New Zealand", "Brazil", "Australia", "South Africa"],
                "correct": 2
            },
            {
                "question": "What is the chemical symbol for gold?",
                "options": ["Gd", "Au", "Go", "Ag"],
                "correct": 1
            },
            {
                "question": "In which year did the Titanic sink?",
                "options": ["1912", "1905", "1920", "1898"],
                "correct": 0
            },
            {
                "question": "What is the capital of Japan?",
                "options": ["Osaka", "Tokyo", "Kyoto", "Hiroshima"],
                "correct": 1
            },
            {
                "question": "How many sides does a hexagon have?",
                "options": ["4", "5", "6", "8"],
                "correct": 2
            }
        ]
        self.score = 0
        self.current_question = 0

    def display_question(self):
        q = self.questions[self.current_question]
        print(f"\n{'='*60}")
        print(f"Question {self.current_question + 1}/{len(self.questions)}")
        print(f"{'='*60}")
        print(f"\n{q['question']}\n")
        
        for i, option in enumerate(q['options']):
            print(f"{i + 1}. {option}")

    def check_answer(self, user_input):
        try:
            choice = int(user_input) - 1
            if choice < 0 or choice >= len(self.questions[self.current_question]['options']):
                print("❌ Invalid choice! Please enter a number between 1 and 4.")
                return False
            
            if choice == self.questions[self.current_question]['correct']:
                print("✅ Correct!")
                self.score += 1
                return True
            else:
                correct_option = self.questions[self.current_question]['options'][
                    self.questions[self.current_question]['correct']
                ]
                print(f"❌ Wrong! The correct answer is: {correct_option}")
                return False
        except ValueError:
            print("❌ Invalid input! Please enter a number.")
            return False

    def show_results(self):
        percentage = (self.score / len(self.questions)) * 100
        print(f"\n{'='*60}")
        print(f"QUIZ COMPLETED!")
        print(f"{'='*60}")
        print(f"Your Score: {self.score}/{len(self.questions)}")
        print(f"Percentage: {percentage:.1f}%")
        print(f"{'='*60}\n")
        
        if percentage == 100:
            print("🏆 Perfect score! You're a quiz master!")
        elif percentage >= 80:
            print("🎉 Excellent performance!")
        elif percentage >= 60:
            print("👍 Good job!")
        elif percentage >= 40:
            print("📚 Keep learning!")
        else:
            print("💪 Try again to improve!")

    def run(self):
        print(f"\n{'='*60}")
        print("🎯 WELCOME TO THE GENERAL KNOWLEDGE QUIZ! 🎯")
        print(f"{'='*60}")
        print(f"Total Questions: {len(self.questions)}")
        print("Let's test your knowledge!\n")
        input("Press Enter to start...")

        for self.current_question in range(len(self.questions)):
            self.display_question()
            while True:
                user_answer = input("Your answer (1-4): ").strip()
                if user_answer:
                    self.check_answer(user_answer)
                    break
                print("Please enter a valid answer!")

        self.show_results()


if __name__ == "__main__":
    quiz = QuizApp()
    quiz.run()
    
    while True:
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again in ['yes', 'y']:
            quiz = QuizApp()
            quiz.run()
        elif play_again in ['no', 'n']:
            print("\n👋 Thanks for playing! Goodbye!")
            break
        else:
            print("Please enter 'yes' or 'no'")
