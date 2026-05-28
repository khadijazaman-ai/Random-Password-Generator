# 🔐 Random Password Generator

> **DecodeLabs — Project 3 | Batch 2026**  
> A cryptographically secure, NIST 2024-compliant password generator built with Python's `secrets` module.

---

## 📌 Overview

This CLI tool generates strong, random passwords using Python's built-in `secrets` module — the enterprise standard for cryptographic security. It validates user input, supports customizable character types, and calculates the entropy (bit strength) of every generated password.

---

## ⚙️ Features

- ✅ Cryptographically secure via `secrets.choice()` (not `random`)
- ✅ NIST SP 800-63-4 (2024) length guidelines enforced (min 15, max 64)
- ✅ Customizable character pools — letters, digits, symbols
- ✅ Entropy calculation using `E = L × log₂(R)`
- ✅ Strength rating — from Very Weak to Enterprise Grade
- ✅ Input validation with helpful error messages
- ✅ Generate multiple passwords in one session

---

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher (no external packages required)

### Run

```bash
python password_generator.py
```

---

## 🖥️ Sample Output

```
🛡️  DecodeLabs — Enterprise Random Password Generator
     Powered by: secrets module + NIST 2024 Guidelines

Enter desired password length (minimum 15 recommended): 16

Select character types to include:
  Include letters? (yes/no) [default: yes]: yes
  Include numbers? (yes/no) [default: yes]: yes
  Include symbols (@, #, $, etc.)? (yes/no) [default: yes]: yes

==================================================
🔐  GENERATED PASSWORD
==================================================
  Password : A!B9c$D#xZ2@kW7!
  Length   : 16 characters
  Entropy  : 104.96 bits
  Strength : 🟢 Strong
==================================================
```

---

## 🧠 Key Concepts

| Concept | Detail |
|---|---|
| `secrets` module | OS-level entropy source — cryptographically secure |
| `string` module | Built-in character pool constants (no manual typing) |
| `''.join()` | O(N) string assembly vs O(N²) for `+=` |
| Entropy formula | `E = L × log₂(R)` where L = length, R = pool size |

### Strength Tiers

| Entropy | Rating |
|---|---|
| < 28 bits | ❌ Very Weak |
| 28–35 bits | 🟠 Weak |
| 36–59 bits | 🟡 Moderate |
| 60–127 bits | 🟢 Strong |
| 128+ bits | 🔵 Very Strong (Enterprise Grade) |

---

## 📁 Project Structure

```
Week 3 - Random Password Generator/
└── password_generator.py
└── README.md
```

---

## 📚 References

- [Python `secrets` module docs](https://docs.python.org/3/library/secrets.html)
- [NIST SP 800-63-4 Digital Identity Guidelines](https://pages.nist.gov/800-63-4/)

---

*Built as part of the DecodeLabs Python Internship Program — Week 3.*
