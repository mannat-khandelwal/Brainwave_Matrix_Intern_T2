# Brainwave_Matrix_Intern_T2

🔐 Password Strength Checker (Python)

📌 Overview

This project is a Password Strength Checker built in pure Python (no external libraries).
It evaluates user-entered passwords against multiple factors such as:

Length

Character diversity (lowercase, uppercase, digits, symbols)

Uniqueness (avoiding repetition)

Sequential patterns (e.g., abc, 123, qwerty)

Common/dictionary words

Date-like patterns (e.g., 20250822)

Entropy estimation (in bits)

It provides a score (0–100), a strength label, and warnings/suggestions.

⚙️ Features

✅ Real-time analysis of password strength in terminal

✅ Detects weak patterns (repetition, sequences, dictionary words, dates)

✅ Estimates entropy bits for better security understanding

✅ Works offline with no external dependencies

✅ Simple CLI interface

📂 Project Structure
password-checker/
│── password_checker.py    # Main script
│── README.md              # Documentation

🚀 How to Run

Clone or download the repository.

Run the script:

- python password_checker.py

  Enter a password when prompted.
  Type exit to quit.

🔎 Scoring Logic

Length: up to 40 points

Character variety: up to 32 points (+ bonuses)

Penalties:

Repetition (up to -22)

Sequences (up to -30)

Dictionary words (-18 to -35)

Date-like patterns (-12)

Final score is mapped to strength:

0–24 → Very Weak

25–49 → Weak

50–69 → Fair

70–84 → Good

85–100 → Strong

🏁 Conclusion

This project shows how simple algorithms can evaluate password strength based on length, complexity, and patterns.
It helps users create stronger, more secure passwords to improve their overall cybersecurity.


