# ==========================================
#      ✨ Interactive Simple Calculator ✨
# ==========================================

import time

# Function for colorful text
def color(text, code):
    return f"\033[{code}m{text}\033[0m"

print(color("=" * 50, "96"))
print(color("🧮 WELCOME TO THE SMART CALCULATOR 🧮", "92"))
print(color("=" * 50, "96"))

time.sleep(1)

try:
    # Taking user input
    num1 = float(input(color("\n🔢 Enter First Number : ", "94")))
    num2 = float(input(color("🔢 Enter Second Number: ", "94")))

    print(color("\nChoose an Operation", "93"))
    print(color("➕ 1. Addition (+)", "96"))
    print(color("➖ 2. Subtraction (-)", "96"))
    print(color("✖️ 3. Multiplication (*)", "96"))
    print(color("➗ 4. Division (/)", "96"))

    choice = input(color("\n👉 Enter your choice (1-4): ", "95"))

    print(color("\n⏳ Calculating...", "93"))
    time.sleep(1)

    if choice == '1':
        result = num1 + num2
        print(color(f"\n✅ Result: {num1} + {num2} = {result}", "92"))

    elif choice == '2':
        result = num1 - num2
        print(color(f"\n✅ Result: {num1} - {num2} = {result}", "92"))

    elif choice == '3':
        result = num1 * num2
        print(color(f"\n✅ Result: {num1} × {num2} = {result}", "92"))

    elif choice == '4':
        if num2 != 0:
            result = num1 / num2
            print(color(f"\n✅ Result: {num1} ÷ {num2} = {result}", "92"))
        else:
            print(color("\n❌ Error! Division by zero is not allowed.", "91"))

    else:
        print(color("\n⚠️ Invalid Choice! Please run the program again.", "91"))

except ValueError:
    print(color("\n❌ Invalid Input! Please enter only numbers.", "91"))

print(color("\n🎉 Thank you for using Smart Calculator!", "95"))
print(color("=" * 50, "96"))