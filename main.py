from quiz_engine import QuizEngine

def run_quiz():
    engine = QuizEngine('questions.json')
    score = 0
    
    print("--- Welcome to the AI-Assisted Quiz! ---")
    
    for item in engine.questions:
        print(f"\nQuestion: {item['question']}")
        user_input = input("Your Answer: ")
        
        if engine.check_answer(user_input, item['answer']):
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Wrong! The answer was: {item['answer']}")
            
    percentage = (score / len(engine.questions)) * 100
    print(f"\nFinal Score: {score}/{len(engine.questions)} ({percentage}%)")

if __name__ == "__main__":
    run_quiz()
