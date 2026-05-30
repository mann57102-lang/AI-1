# Welcome message
print("🤖 Hi there! I'm Smart Chat Bot.")
print("What's your name?")

# Get user's name
user_name = input()

# Greeting
print(f"Hello {user_name}! It's great to have you here.")

# Ask about favorite activity
print("What do you enjoy doing the most? (coding/gaming/reading)")
activity = input().lower()

# Respond based on activity
if activity == "coding":
    print("Awesome! Coding helps build amazing projects.")
elif activity == "gaming":
    print("Nice! Gaming can be both fun and challenging.")
elif activity == "reading":
    print("Great choice! Reading expands knowledge and imagination.")
else:
    print("That sounds interesting! Everyone has unique hobbies.")

# Ask another simple question
print("Do you like technology? (yes/no)")
answer = input().lower()

if answer == "yes":
    print("That's wonderful! Technology is shaping the future.")
else:
    print("No worries! Different people have different interests.")

# Goodbye message
print(f"Thanks for chatting with me, {user_name}! Have a fantastic day! 👋")
