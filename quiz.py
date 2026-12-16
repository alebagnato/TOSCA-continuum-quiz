#!/usr/bin/env python3
"""TOSCA audit rules quiz (Tkinter).

Usage: python3 quiz.py [questions/audit_rules.json]

JSON format:
{
  "title": "Quiz title",
  "questions": [
    {"question": "...", "options": ["A", "B", "C"], "answer": 1, "explanation": "optional"}
  ]
}
"answer" is the 0-based index of the correct option.
"""
import json
import random
import sys
import tkinter as tk
from tkinter import messagebox


def load(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    questions = data["questions"]
    for i, q in enumerate(questions, 1):
        if not 0 <= q["answer"] < len(q["options"]):
            raise ValueError(f"Question {i}: answer index out of range")
    return data.get("title", "Quiz"), questions


class Quiz(tk.Tk):
    def __init__(self, title, questions):
        super().__init__()
        self.title(title)
        self.geometry("760x520")
        self.minsize(600, 420)
        self.all_questions = questions
        self.choice = tk.IntVar(value=-1)
        self.header = tk.Label(self, font=("Arial", 11), anchor="w")
        self.header.pack(fill="x", padx=20, pady=(16, 0))
        self.question = tk.Label(self, font=("Arial", 16, "bold"), wraplength=700,
                                 justify="left", anchor="w")
        self.question.pack(fill="x", padx=20, pady=12)
        self.opts_frame = tk.Frame(self)
        self.opts_frame.pack(fill="x", padx=20)
        self.feedback = tk.Label(self, font=("Arial", 12), wraplength=700,
                                 justify="left", anchor="w")
        self.feedback.pack(fill="x", padx=20, pady=12)
        self.button = tk.Button(self, font=("Arial", 12), width=14, command=self.on_button)
        self.button.pack(pady=8)
        self.start()

    def start(self):
        self.questions = random.sample(self.all_questions, len(self.all_questions))
        self.index = 0
        self.score = 0
        self.answered = False
        self.show()

    def show(self):
        q = self.questions[self.index]
        self.answered = False
        self.choice.set(-1)
        cat = f"    [{q['category']}]" if q.get("category") else ""
        self.header.config(text=f"Question {self.index + 1} / {len(self.questions)}"
                                f"    Score: {self.score}{cat}")
        self.question.config(text=q["question"])
        self.feedback.config(text="", fg="black")
        for w in self.opts_frame.winfo_children():
            w.destroy()
        for i, text in enumerate(q["options"]):
            tk.Radiobutton(self.opts_frame, text=text, variable=self.choice, value=i,
                           font=("Arial", 13), anchor="w", justify="left",
                           wraplength=680).pack(fill="x", pady=3)
        self.button.config(text="Validate")

    def on_button(self):
        if not self.answered:
            self.validate()
        elif self.index + 1 < len(self.questions):
            self.index += 1
            self.show()
        else:
            self.finish()

    def validate(self):
        pick = self.choice.get()
        if pick < 0:
            messagebox.showinfo("Pick an answer", "Please select an answer first.")
            return
        q = self.questions[self.index]
        self.answered = True
        ok = pick == q["answer"]
        if ok:
            self.score += 1
            msg = "Correct."
        else:
            msg = f"Wrong. Correct answer: {q['options'][q['answer']]}"
        if q.get("explanation"):
            msg += "\n" + q["explanation"]
        self.feedback.config(text=msg, fg="#006400" if ok else "#B00000")
        self.header.config(text=f"Question {self.index + 1} / {len(self.questions)}"
                                f"    Score: {self.score}")
        last = self.index + 1 == len(self.questions)
        self.button.config(text="Finish" if last else "Next")

    def finish(self):
        total = len(self.questions)
        pct = round(100 * self.score / total)
        if messagebox.askyesno("Quiz finished",
                               f"Score: {self.score} / {total} ({pct}%)\n\nPlay again?"):
            self.start()
        else:
            self.destroy()


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "questions/audit_rules.json"
    try:
        title, questions = load(path)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as e:
        print(f"Cannot load {path}: {e}", file=sys.stderr)
        sys.exit(1)
    Quiz(title, questions).mainloop()


if __name__ == "__main__":
    main()
