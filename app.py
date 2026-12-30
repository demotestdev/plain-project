def greet_user(name):
    return f"Hello, {name}! Welcome to your Python app."

def main():
    # 1. Get user input
    user_name = input("Enter your name: ").strip()
    
    # 2. Call a function and print output
    if user_name:
        print(greet_user(user_name))
    else:
        print(greet_user("Guest"))

    # 3. Simple loop example
    print("\nCounting to 3:")
    for i in range(1, 4):
        print(f"Step {i}")

if __name__ == "__main__":
    main()
