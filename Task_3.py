# ===============================================
# 📄✨ Interactive Word Counter Program ✨📄
# ===============================================

import time

# Function for colorful output
def color(text, code):
    return f"\033[{code}m{text}\033[0m"

print(color("=" * 55, "96"))
print(color("📖 WELCOME TO THE SMART WORD COUNTER 📖", "92"))
print(color("=" * 55, "96"))

time.sleep(1)

# Take filename from the user
filename = input(color("\n📂 Enter the text file name (Example: sample.txt): ", "94"))

print(color("\n⏳ Reading file...", "93"))
time.sleep(1)

try:
    # Open and read the file
    with open(filename, "r") as file:
        content = file.read()

    # Count words
    words = content.split()
    word_count = len(words)

    print(color("\n✅ File Read Successfully!", "92"))
    print(color("-" * 40, "96"))
    print(color("📜 File Content:\n", "95"))
    print(content)
    print(color("-" * 40, "96"))
    print(color(f"📝 Total Number of Words: {word_count}", "92"))

except FileNotFoundError:
    print(color("\n❌ Error: File Not Found!", "91"))
    print(color("💡 Please check the file name and try again.", "93"))

except Exception as e:
    print(color(f"\n⚠️ Unexpected Error: {e}", "91"))

print(color("\n🎉 Thank you for using Smart Word Counter!", "95"))
print(color("=" * 55, "96"))