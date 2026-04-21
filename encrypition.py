def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():  # Check if it's a letter
            shift_base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char  # Keep spaces and symbols unchanged

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)  # Reverse shift


def main():
    print("=== Caesar Cipher Program ===")

    while True:
        print("\n1. Encrypt")
        print("2. Decrypt")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            message = input("Enter message to encrypt: ")
            shift = int(input("Enter shift value: "))
            encrypted = encrypt(message, shift)
            print("Encrypted message:", encrypted)

        elif choice == '2':
            message = input("Enter message to decrypt: ")
            shift = int(input("Enter shift value: "))
            decrypted = decrypt(message, shift)
            print("Decrypted message:", decrypted)

        elif choice == '3':
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
