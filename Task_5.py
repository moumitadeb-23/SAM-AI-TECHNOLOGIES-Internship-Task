# ==========================================================
# 🔐 Secure File Encryption & Decryption Tool 🔐
# ==========================================================

import os
import time
from colorama import init, Fore, Style

# Initialize Colorama
init(autoreset=True)

# ---------------- Loading Animation ----------------
def loading():
    print(Fore.CYAN + "\n⏳ Processing", end="")
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.4)
    print("\n")

# ---------------- Encrypt Function ----------------
def encrypt_file(file_path, key):

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    encrypted = ""

    for ch in text:
        encrypted += chr(ord(ch) + key)

    new_file = file_path + ".enc"

    with open(new_file, "w", encoding="utf-8") as file:
        file.write(encrypted)

    return new_file

# ---------------- Decrypt Function ----------------
def decrypt_file(file_path, key):

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    decrypted = ""

    for ch in text:
        decrypted += chr(ord(ch) - key)

    new_file = file_path.replace(".enc", "_decrypted.txt")

    with open(new_file, "w", encoding="utf-8") as file:
        file.write(decrypted)

    return new_file

# ---------------- Main Program ----------------
def main():

    print(Fore.CYAN + Style.BRIGHT + "=" * 60)
    print("🔐 WELCOME TO SECURE FILE ENCRYPTION TOOL 🔐".center(60))
    print("=" * 60)

    print(Fore.GREEN)
    print("1️⃣ Encrypt File")
    print("2️⃣ Decrypt File")
    print("3️⃣ Exit")

    choice = input(Fore.YELLOW + "\n👉 Enter your choice (1-3): ")

    try:

        if choice == "1":

            file_path = input("\n📂 Enter file name/path: ")

            if not os.path.exists(file_path):
                print(Fore.RED + "❌ File not found!")
                return

            key = int(input("🔑 Enter Encryption Key: "))

            loading()

            output = encrypt_file(file_path, key)

            print(Fore.GREEN + "✅ File Encrypted Successfully!")
            print(Fore.YELLOW + f"📁 Saved As : {output}")

            print(Fore.CYAN + f"📏 File Size : {os.path.getsize(output)} Bytes")

        elif choice == "2":

            file_path = input("\n📂 Enter encrypted file: ")

            if not os.path.exists(file_path):
                print(Fore.RED + "❌ File not found!")
                return

            key = int(input("🔑 Enter Decryption Key: "))

            loading()

            output = decrypt_file(file_path, key)

            print(Fore.GREEN + "✅ File Decrypted Successfully!")
            print(Fore.YELLOW + f"📁 Saved As : {output}")

            print(Fore.CYAN + f"📏 File Size : {os.path.getsize(output)} Bytes")

        elif choice == "3":

            print(Fore.MAGENTA + "\n👋 Thank you for using Secure Encryption Tool!")

        else:

            print(Fore.RED + "❌ Invalid Choice!")

    except ValueError:
        print(Fore.RED + "\n⚠ Encryption key must be a number!")

    except Exception as e:
        print(Fore.RED + f"\n⚠ Error: {e}")

# ---------------- Run ----------------
if __name__ == "__main__":
    main()