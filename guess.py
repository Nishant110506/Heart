import tkinter as tk
from tkinter import messagebox
import random

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Number Guessing Game 🎯")
        self.root.geometry("400x350")
        self.root.resizable(False, False)
        self.root.config(bg="#f2f2f2")

        self.setup_start_screen()

    def setup_start_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="🎯 Number Guessing Game", font=("Helvetica", 18, "bold"), bg="#f2f2f2").pack(pady=30)
        tk.Label(self.root, text="Choose Difficulty:", font=("Helvetica", 12), bg="#f2f2f2").pack(pady=10)

        tk.Button(self.root, text="Easy (1–20)", width=15, command=lambda: self.start_game(1, 20, 6)).pack(pady=5)
        tk.Button(self.root, text="Medium (1–50)", width=15, command=lambda: self.start_game(1, 50, 7)).pack(pady=5)
        tk.Button(self.root, text="Hard (1–100)", width=15, command=lambda: self.start_game(1, 100, 8)).pack(pady=5)

    def start_game(self, low, high, attempts):
        self.low = low
        self.high = high
        self.attempts_left = attempts
        self.secret = random.randint(low, high)

        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text=f"I'm thinking of a number between {low} and {high}", font=("Helvetica", 13), bg="#f2f2f2").pack(pady=20)
        tk.Label(self.root, text=f"You have {attempts} attempts", font=("Helvetica", 11), bg="#f2f2f2").pack()

        self.guess_entry = tk.Entry(self.root, font=("Helvetica", 14), justify="center")
        self.guess_entry.pack(pady=15)
        self.guess_entry.focus()

        tk.Button(self.root, text="Guess", width=10, command=self.check_guess).pack(pady=10)
        self.feedback_label = tk.Label(self.root, text="", font=("Helvetica", 12), bg="#f2f2f2")
        self.feedback_label.pack(pady=10)

    def check_guess(self):
        guess_text = self.guess_entry.get().strip()
        if not guess_text.isdigit():
            self.feedback_label.config(text="⚠️ Enter a valid number.", fg="red")
            return

        guess = int(guess_text)
        if guess < self.low or guess > self.high:
            self.feedback_label.config(text=f"Number must be between {self.low} and {self.high}.", fg="red")
            return

        self.attempts_left -= 1

        if guess == self.secret:
            messagebox.showinfo("🎉 Correct!", f"You guessed it! The number was {self.secret}.")
            self.ask_restart()
            return
        elif guess < self.secret:
            self.feedback_label.config(text="Too low! Try again.", fg="blue")
        else:
            self.feedback_label.config(text="Too high! Try again.", fg="blue")

        if self.attempts_left <= 0:
            messagebox.showerror("😢 Game Over", f"You're out of attempts. The number was {self.secret}.")
            self.ask_restart()
        else:
            self.feedback_label.config(text=f"{self.feedback_label.cget('text')} ({self.attempts_left} left)")
        self.guess_entry.delete(0, tk.END)

    def ask_restart(self):
        again = messagebox.askyesno("Play Again?", "Would you like to play another round?")
        if again:
            self.setup_start_screen()
        else:
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    game = NumberGuessingGame(root)
    root.mainloop()
