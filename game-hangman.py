# เกม Hangman (เกมทายคำศัพท์) ด้วย tkinter
import tkinter as tk
import random

WORDS = ["python", "hangman", "computer", "program", "science", "teacher", "student"]

class HangmanGame:
    def __init__(self, master):
        self.master = master
        master.title("Hangman Game")
        self.word = random.choice(WORDS)
        self.guessed = []
        self.tries = 6

        self.word_label = tk.Label(master, text=self.get_display_word(), font=("Arial", 24))
        self.word_label.pack(pady=10)

        self.info_label = tk.Label(master, text=f"Tries left: {self.tries}", font=("Arial", 14))
        self.info_label.pack(pady=5)

        self.entry = tk.Entry(master, font=("Arial", 14), width=5)
        self.entry.pack(pady=5)
        self.entry.focus()

        self.guess_button = tk.Button(master, text="Guess", command=self.guess)
        self.guess_button.pack(pady=5)

        self.result_label = tk.Label(master, text="", font=("Arial", 14))
        self.result_label.pack(pady=10)

    def get_display_word(self):
        return " ".join([c if c in self.guessed else "_" for c in self.word])

    def guess(self):
        letter = self.entry.get().lower()
        self.entry.delete(0, tk.END)
        if not letter or len(letter) != 1 or not letter.isalpha():
            self.result_label.config(text="กรุณากรอกตัวอักษรภาษาอังกฤษ 1 ตัว")
            return
        if letter in self.guessed:
            self.result_label.config(text="ทายตัวนี้ไปแล้ว!")
            return
        self.guessed.append(letter)
        if letter in self.word:
            self.result_label.config(text="ทายถูก!")
        else:
            self.tries -= 1
            self.result_label.config(text="ทายผิด!")
        self.word_label.config(text=self.get_display_word())
        self.info_label.config(text=f"Tries left: {self.tries}")
        if all(c in self.guessed for c in self.word):
            self.result_label.config(text=f"คุณชนะ! คำคือ '{self.word}'")
            self.guess_button.config(state=tk.DISABLED)
        elif self.tries == 0:
            self.result_label.config(text=f"คุณแพ้! คำคือ '{self.word}'")
            self.guess_button.config(state=tk.DISABLED)


if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
