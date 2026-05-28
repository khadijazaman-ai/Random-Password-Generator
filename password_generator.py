# ============================================================
# password_generator.py
# DecodeLabs — Project 3: Enterprise Random Password Generator
# Batch 2026 | Key Skills: secrets, string, math modules
# ============================================================

import secrets
import string
import math


def get_password_length():
    """
    Phase 1: Input — Capture and validate the desired password length.
    NIST 2024 recommends a minimum of 15 characters for high-security contexts.
    """
    while True:
        try:
            length = int(input("Enter desired password length (minimum 15 recommended): "))

            if length < 1:
                print("❌ Error: Password length must be at least 1.")
            elif length < 15:
                print(f"⚠️  Warning: {length} characters is below the NIST 2024 minimum of 15.")
                if input("   Continue anyway? (yes/no): ").strip().lower() == 'yes':
                    return length
            elif length > 64:
                print("❌ Error: Length cannot exceed 64 characters.")
            else:
                return length

        except ValueError:
            print("❌ Error: Please enter a valid integer.")


def generate_password(length, use_letters=True, use_digits=True, use_symbols=True):
    """
    Phase 2: Process — The backend transformation engine.
    Uses secrets.choice() for cryptographically secure randomness.
    Uses ''.join() for O(N) linear time complexity.
    """
    character_pool = ""
    if use_letters:
        character_pool += string.ascii_letters
    if use_digits:
        character_pool += string.digits
    if use_symbols:
        character_pool += string.punctuation

    if not character_pool:
        raise ValueError("At least one character type must be selected.")

    # Generate password using secrets.choice() — NOT random.choice()
    # Use list comprehension + ''.join() for O(N) efficiency
    password = ''.join(secrets.choice(character_pool) for _ in range(length))

    return password, character_pool


def calculate_entropy(length, pool_size):
    """
    Phase 3: Output — Mathematically prove the password's strength.
    Formula: E = L × log₂(R)
    """
    return round(length * math.log2(pool_size), 2)


def get_strength_label(entropy):
    """Rate password strength based on entropy bits."""
    if entropy < 28:
        return "❌ Very Weak"
    elif entropy < 36:
        return "🟠 Weak"
    elif entropy < 60:
        return "🟡 Moderate"
    elif entropy < 128:
        return "🟢 Strong"
    else:
        return "🔵 Very Strong (Enterprise Grade)"


def display_results(password, entropy, strength):
    """Display the generated password and its security metrics."""
    print("\n" + "=" * 50)
    print("🔐  GENERATED PASSWORD")
    print("=" * 50)
    print(f"  Password : {password}")
    print(f"  Length   : {len(password)} characters")
    print(f"  Entropy  : {entropy} bits")
    print(f"  Strength : {strength}")
    print("=" * 50 + "\n")


def main():
    print("\n🛡️  DecodeLabs — Enterprise Random Password Generator")
    print("     Powered by: secrets module + NIST 2024 Guidelines\n")

    # --- PHASE 1: INPUT ---
    length = get_password_length()

    print("\nSelect character types to include:")
    use_letters = input("  Include letters? (yes/no) [default: yes]: ").strip().lower() != 'no'
    use_digits  = input("  Include numbers? (yes/no) [default: yes]: ").strip().lower() != 'no'
    use_symbols = input("  Include symbols (@, #, $, etc.)? (yes/no) [default: yes]: ").strip().lower() != 'no'

    # --- PHASE 2: PROCESS ---
    try:
        password, pool = generate_password(length, use_letters, use_digits, use_symbols)
    except ValueError as e:
        print(f"❌ Error: {e}")
        return

    # --- PHASE 3: OUTPUT ---
    entropy  = calculate_entropy(length, len(pool))
    strength = get_strength_label(entropy)
    display_results(password, entropy, strength)

    if input("Generate another password? (yes/no): ").strip().lower() == 'yes':
        main()


if __name__ == "__main__":
    main()
