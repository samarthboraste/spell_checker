import tkinter as tk
from spellchecker import SpellChecker

class SpellCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Spell Checker")
        self.root.geometry("900x600")   # 🔥 Bigger window
        self.root.configure(bg="#1e1e1e")

        self.spell = SpellChecker()

        # Title
        tk.Label(root, text="Spell Checker",
                 font=("Arial", 28, "bold"),   # 🔥 Bigger title
                 bg="#1e1e1e", fg="white").pack(pady=20)

        # Input box
        self.text_input = tk.Text(root,
                                 height=6,
                                 font=("Arial", 16),   # 🔥 Bigger input text
                                 padx=10, pady=10)
        self.text_input.pack(padx=30, pady=15, fill="x")

        # Button
        tk.Button(root,
                  text="Check Spelling",
                  font=("Arial", 16, "bold"),   # 🔥 Bigger button text
                  command=self.correct_text,
                  bg="#4CAF50",
                  fg="white",
                  padx=10, pady=5).pack(pady=15)

        # Output label
        self.output_label = tk.Label(root,
                                    text="",
                                    font=("Arial", 16),   # 🔥 Bigger output text
                                    bg="#1e1e1e",
                                    fg="lightgreen",
                                    wraplength=800,
                                    justify="left")
        self.output_label.pack(padx=30, pady=20)

    def correct_text(self):
        text = self.text_input.get("1.0", tk.END).strip()
        words = text.split()
        corrected_words = []

        for word in words:
            corrected_word = self.spell.correction(word)

            if corrected_word and corrected_word != word.lower():
                print(f'Correcting "{word}" → "{corrected_word}"')

            corrected_words.append(corrected_word if corrected_word else word)

        corrected_text = " ".join(corrected_words)
        self.output_label.config(text=f"Corrected Text:\n{corrected_text}")


if __name__ == "__main__":
    root = tk.Tk()
    app = SpellCheckerApp(root)
    root.mainloop()