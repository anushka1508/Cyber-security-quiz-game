import tkinter as tk
from tkinter import messagebox
import random

# Questions database
questions = [
    {
        "question": "You receive an email asking for your password. What should you do?",
        "options": ["A. Reply with password", "B. Ignore it", "C. Report as phishing", "D. Click links in email"],
        "answer": "C",
        "explanation": "Never share passwords via email. Report suspicious emails to IT/security."
    },
    {
        "question": "Which password is the strongest?",
        "options": ["A. 123456", "B. password", "C. P@ssw0rd!", "D. qwerty"],
        "answer": "C",
        "explanation": "Strong passwords include uppercase, lowercase, numbers, and symbols."
    },
    {
        "question": "What is phishing?",
        "options": [
            "A. A hacking tool",
            "B. A fake message to steal information",
            "C. Antivirus software",
            "D. A firewall type"
        ],
        "answer": "B",
        "explanation": "Phishing is a scam where attackers pretend to be trustworthy to steal data."
    },
    {
        "question": "You find a USB drive in a parking lot. What should you do?",
        "options": [
            "A. Plug it into your computer",
            "B. Throw it away",
            "C. Give it to IT/security team",
            "D. Take it home"
        ],
        "answer": "C",
        "explanation": "Unknown USB drives can contain malware. Always report to security."
    },
    {
        "question": "What does 2FA stand for?",
        "options": [
            "A. Two-Factor Authentication",
            "B. Two File Access",
            "C. Fast Access",
            "D. Firewall Access"
        ],
        "answer": "A",
        "explanation": "2FA adds an extra layer of security beyond just passwords."
    },
    {
        "question": "What should you do if you suspect a data breach?",
        "options": [
            "A. Ignore it",
            "B. Change all passwords immediately",
            "C. Report to authorities",
            "D. Both B and C"
        ],
        "answer": "D",
        "explanation": "Change passwords and report the breach to prevent further damage."
    },
    {
        "question": "Which of these is a secure way to store passwords?",
        "options": [
            "A. Write them on a sticky note",
            "B. Use a password manager",
            "C. Save in browser",
            "D. Email them to yourself"
        ],
        "answer": "B",
        "explanation": "Password managers encrypt and securely store your passwords."
    }
]

class CyberSecurityGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Cybersecurity Awareness Training Game")
        self.root.geometry("700x500")
        self.root.configure(bg="#f0f0f0")

        self.score = 0
        self.current_question = 0
        random.shuffle(questions)
        self.questions = questions

        # Title
        self.title_label = tk.Label(root, text="🛡️ Cybersecurity Awareness Game", font=("Arial", 18, "bold"), bg="#f0f0f0")
        self.title_label.pack(pady=10)

        # UI Elements
        self.question_label = tk.Label(root, text="", wraplength=600, font=("Arial", 14), bg="#f0f0f0", justify=tk.LEFT)
        self.question_label.pack(pady=20)

        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(root, text="", command=lambda i=i: self.check_answer(i), font=("Arial", 12), width=60, height=2, bg="#ffffff", relief=tk.RAISED)
            btn.pack(pady=5)
            self.option_buttons.append(btn)

        self.feedback_label = tk.Label(root, text="", fg="blue", font=("Arial", 12), bg="#f0f0f0", wraplength=600, justify=tk.LEFT)
        self.feedback_label.pack(pady=10)

        self.next_button = tk.Button(root, text="Next Question", command=self.next_question, state=tk.DISABLED, font=("Arial", 12), bg="#4CAF50", fg="white")
        self.next_button.pack(pady=10)

        self.score_label = tk.Label(root, text=f"Score: {self.score}/{len(self.questions)}", font=("Arial", 12), bg="#f0f0f0")
        self.score_label.pack()

        self.display_question()

    def display_question(self):
        if self.current_question < len(self.questions):
            q = self.questions[self.current_question]
            self.question_label.config(text=f"Question {self.current_question + 1}: {q['question']}")
            for i, option in enumerate(q["options"]):
                self.option_buttons[i].config(text=option, state=tk.NORMAL, bg="#ffffff")
            self.feedback_label.config(text="")
            self.next_button.config(state=tk.DISABLED)
        else:
            self.show_results()

    def check_answer(self, selected_index):
        q = self.questions[self.current_question]
        selected_option = chr(65 + selected_index)  # A, B, C, D
        if selected_option == q["answer"]:
            self.feedback_label.config(text="✅ Correct! " + q["explanation"], fg="green")
            self.score += 1
            self.option_buttons[selected_index].config(bg="#d4edda")  # Light green
        else:
            self.feedback_label.config(text=f"❌ Wrong! Correct is {q['answer']}. " + q["explanation"], fg="red")
            self.option_buttons[selected_index].config(bg="#f8d7da")  # Light red
            # Highlight correct answer
            correct_index = ord(q["answer"]) - 65
            self.option_buttons[correct_index].config(bg="#d4edda")

        self.score_label.config(text=f"Score: {self.score}/{len(self.questions)}")
        for btn in self.option_buttons:
            btn.config(state=tk.DISABLED)
        self.next_button.config(state=tk.NORMAL)

    def next_question(self):
        self.current_question += 1
        self.display_question()

    def show_results(self):
        # Hide game elements
        self.title_label.pack_forget()
        self.question_label.pack_forget()
        for btn in self.option_buttons:
            btn.pack_forget()
        self.feedback_label.pack_forget()
        self.next_button.pack_forget()
        self.score_label.pack_forget()

        # Show results
        percentage = (self.score / len(self.questions)) * 100
        result_text = f"🎯 Game Over!\nYour Score: {self.score}/{len(self.questions)} ({percentage:.1f}%)\n\n"
        if self.score == len(self.questions):
            result_text += "🏆 Excellent! You're fully cybersecurity aware!"
        elif percentage >= 70:
            result_text += "👍 Good job! You have good security knowledge."
        elif percentage >= 50:
            result_text += "🤔 Not bad, but there's room for improvement."
        else:
            result_text += "⚠️ You need more cybersecurity awareness training."

        result_label = tk.Label(self.root, text=result_text, font=("Arial", 14), bg="#f0f0f0", justify=tk.LEFT)
        result_label.pack(pady=20)

        play_again_btn = tk.Button(self.root, text="Play Again", command=self.restart_game, font=("Arial", 12), bg="#2196F3", fg="white")
        play_again_btn.pack(pady=10)

        quit_btn = tk.Button(self.root, text="Quit", command=self.root.quit, font=("Arial", 12), bg="#f44336", fg="white")
        quit_btn.pack()

    def restart_game(self):
        self.score = 0
        self.current_question = 0
        random.shuffle(self.questions)
        # Recreate UI
        self.title_label.pack(pady=10)
        self.question_label.pack(pady=20)
        for btn in self.option_buttons:
            btn.pack(pady=5)
        self.feedback_label.pack(pady=10)
        self.next_button.pack(pady=10)
        self.score_label.pack()
        # Remove result elements
        for widget in self.root.winfo_children():
            if isinstance(widget, tk.Label) and "Game Over" in widget.cget("text"):
                widget.destroy()
            elif isinstance(widget, tk.Button) and widget.cget("text") in ["Play Again", "Quit"]:
                widget.destroy()
        self.display_question()

if __name__ == "__main__":
    root = tk.Tk()
    game = CyberSecurityGame(root)
    root.mainloop()
