#  Password Strength Checker

##  Description
This is a simple Python program that checks the strength of a password entered by the user.  
It analyzes the password based on the following criteria:

- Contains at least one digit
- Contains at least one uppercase letter
- Contains at least one lowercase letter
- Contains at least one special character

Depending on how many conditions are satisfied, the password is classified as **Weak**, **Medium**, or **Strong**.

---

##  How It Works

| Condition Checked | Score |
|-----------------|------|
Contains number | +1 |
Contains uppercase | +1 |
Contains lowercase | +1 |
Contains special character | +1 |

###  Strength Classification

| Total Score | Result |
|------------|--------|
0–2 | Weak |
3 | Medium |
4 | Strong |

---


