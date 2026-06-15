def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, 26 - shift)

def main():
    print("=" * 40)
    print("   Caesar Cipher Tool")
    print("=" * 40)
    
    choice = input("\n1. Encrypt\n2. Decrypt\nChoose (1/2): ")
    message = input("Enter message: ")
    shift = int(input("Enter shift value (1-25): "))
    
    if choice == "1":
        result = encrypt(message, shift)
        print(f"\nEncrypted: {result}")
    elif choice == "2":
        result = decrypt(message, shift)
        print(f"\nDecrypted: {result}")
    else:
        print("Invalid choice!")
    
    print("=" * 40)

if __name__ == "__main__":
    main()