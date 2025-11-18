import json
import os
import time
import random
from datetime import date, timedelta

# -------------------------
# Global variables & files
# -------------------------
USERS_FILE = "users.json"
BAR_LENGTH = 20
TOTAL_LEVELS = 7
SECRET_LEVELS = ["Secret Level 1"]

# Load users data or create empty
if os.path.exists(USERS_FILE):
    try:
        with open(USERS_FILE, "r") as f:
            users_data = json.load(f)
    except:
        print("Error loading users.json, starting fresh.")
        users_data = {}
else:
    users_data = {}

# -------------------------
# Helper Functions
# -------------------------
def save_data():
    try:
        with open(USERS_FILE, "w") as f:
            json.dump(users_data, f, indent=4)
    except:
        print("Error saving data 😭")

def display_progress(user):
    completed = len(users_data[user]["levels_completed"])
    filled = int((completed / TOTAL_LEVELS) * BAR_LENGTH)
    bar = "[" + "#"*filled + "-"*(BAR_LENGTH-filled) + f"] {completed}/{TOTAL_LEVELS} Levels Completed"
    print(bar)

def display_badges(user):
    print("\nYour Badges:")
    badges = users_data[user]["badges"]
    if not badges:
        print("None yet 😭")
    else:
        for b in badges:
            print(f"[{b}] 🏆")

def confetti_animation():
    colors = ['*','+','x','o','.']
    for _ in range(10):
        line = ''.join(random.choice(colors) for _ in range(40))
        print(line)
        time.sleep(0.05)
    print("🎉🎉🎉 Congrats! 🎉🎉🎉")

def update_streak(user):
    today_str = str(date.today())
    last_login = users_data[user].get("last_login", "")
    streak = users_data[user].get("streak", 0)
    
    if last_login == today_str:
        return
    elif last_login == str(date.today() - timedelta(days=1)):
        streak += 1
    else:
        streak = 1
    
    users_data[user]["streak"] = streak
    users_data[user]["last_login"] = today_str
    print(f"🔥 Daily Streak: {streak} day(s) 🔥")

# Random event generator
def random_event(user, level):
    events = [
        f"🌟 Lucky! You found a hidden code snippet at level {level}!",
        f"⚡ Oops! A small bug slows you down at level {level}.",
        f"🎁 Surprise! Secret path unlocked at level {level}.",
        f"💨 Quick! Solve a mini puzzle to get bonus badge at level {level}."
    ]
    chance = random.randint(1,5)  # 20% chance
    if chance == 1:
        print("\n*** RANDOM EVENT ***")
        print(random.choice(events))
        print("*** END EVENT ***\n")
        time.sleep(0.5)
        # Unlock secret mini-level randomly
        if "Secret Level 1" not in users_data[user]["levels_completed"]:
            print("🔓 Secret Level Unlocked! Check dashboard next time!")
            users_data[user]["badges"].append("Secret Explorer Badge")
            # Trigger mini-puzzle
            secret_mini_puzzle(user)

# -------------------------
# Secret Mini-Level Puzzle
# -------------------------
def secret_mini_puzzle(user):
    print("\n💎 SECRET MINI-LEVEL PUZZLE 💎")
    op_list = ["+", "-", "*"]
    a = random.randint(1,10)
    b = random.randint(1,10)
    op = random.choice(op_list)
    answer = None
    if op=="+": answer = a+b
    elif op=="-": answer = a-b
    elif op=="*": answer = a*b
    
    print(f"Solve this to get bonus badge: {a} {op} {b} = ?")
    try:
        user_ans = int(input("Your answer: "))
        if user_ans == answer:
            print("✅ Correct! You got the Secret Puzzle Badge!")
            users_data[user]["badges"].append("Secret Puzzle Badge")
            users_data[user]["levels_completed"].append("Secret Level 1")
        else:
            print(f"❌ Wrong! The correct answer was {answer}. Better luck next time.")
    except:
        print("❌ Invalid input 😭")

# -------------------------
# Login
# -------------------------
def login():
    print("=== StoryCode Duolingo-Style Login ===")
    username = input("Enter username: ").strip()
    if username == "":
        print("Username cannot be empty!")
        return login()
    if username not in users_data:
        users_data[username] = {"badges": [], "levels_completed": [], "choices": {}, "streak": 0, "last_login": ""}
    print(f"Welcome, {username}!\n")
    update_streak(username)
    return username

# -------------------------
# Level / Branching Story
# -------------------------
def run_level(user, level):
    print(f"\n--- Level {level} ---")
    time.sleep(0.3)
    
    try:
        lvl_key = f"Level {level}"
        choices = users_data[user].get("choices", {})
        
        # Random event chance
        random_event(user, level)
        
        if level == 1:
            print("Topic: Variables")
            print("Story: You find 3 apples on a tree. You see a basket with 2 more apples.")
            choice = input("Do you pick from the basket? (yes/no): ").strip().lower()
            total = 5 if choice == "yes" else 3
            print(f"Python Output: Total apples = {total}")
            choices["level1"] = choice
            
        elif level == 2:
            apples = 5 if choices.get("level1") == "no" else 6
            choice = input("Will you share apples? (yes/no): ").strip().lower()
            print("✅ Correct!" if (apples>5 and choice=="yes") or (apples<=5 and choice=="no") else "❌ Wrong logic 😭")
            choices["level2"] = choice
        
        elif level == 3:
            times = input("How many times will you brush your teeth today? (1/3): ").strip()
            print("Python Output:", "Excellent!" if times=="3" else "Not perfect, but ok.")
            choices["level3"] = times
        
        elif level == 4:
            fruits = ["apple","banana","orange"]
            choice = input("Add grape to basket? (yes/no): ").strip().lower()
            if choice=="yes": fruits.append("grape")
            print("Python Output:", fruits)
            choices["level4"] = choice
        
        elif level == 5:
            l = int(input("Length of rectangle: "))
            w = int(input("Width of rectangle: "))
            def area(x,y): return x*y
            print("Python Output:", area(l,w))
            choices["level5"] = (l,w)
        
        elif level == 6:
            points = [3,7,2,9]
            for p in points: print(f"{p} points = {'Good' if p>5 else 'Keep trying'}")
            choices["level6"] = "completed"
        
        elif level == 7:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            op = input("Operation (+,-,*,/): ").strip()
            if op=="+": result=a+b
            elif op=="-": result=a-b
            elif op=="*": result=a*b
            elif op=="/": result=a/b if b!=0 else "Cannot divide by 0 😭"
            else: result="Invalid operation 😭"
            print("Python Output:", result)
            choices["level7"] = (a,b,op)
        
        users_data[user]["choices"] = choices
        
        if lvl_key not in users_data[user]["levels_completed"]:
            users_data[user]["levels_completed"].append(lvl_key)
            users_data[user]["badges"].append(f"Badge {level}")
            confetti_animation()
        else:
            print("\nLevel already completed.")
        
        display_progress(user)
        display_badges(user)
        input("\nPress Enter to return to Dashboard...")
        
        if level == TOTAL_LEVELS:
            show_ending(user)
            
    except Exception as e:
        print("Something went wrong 😭")
        print("Error:", e)
        input("\nPress Enter to return to Dashboard...")

# -------------------------
# Ending based on choices + secrets
# -------------------------
def show_ending(user):
    choices = users_data[user].get("choices", {})
    print("\n=== Game Ending ===")
    score = 0
    if choices.get("level1")=="yes": score+=1
    if choices.get("level2")=="yes": score+=1
    if choices.get("level3")=="3": score+=1
    if choices.get("level4")=="yes": score+=1
    
    if "Secret Level 1" in users_data[user]["levels_completed"]:
        print("💎 Secret Ending: You discovered hidden wisdom and bonus badges!")
    elif score>=3:
        print("🌟 Ending A: Thoughtful and diligent coder!")
    else:
        print("🌙 Ending B: Learning step by step, keep going!")
    
    print("Thanks for playing StoryCode CLI 🎉")

# -------------------------
# Dashboard
# -------------------------
def dashboard(user):
    while True:
        print("\n=== Dashboard ===")
        display_progress(user)
        display_badges(user)
        print(f"🔥 Daily Streak: {users_data[user].get('streak',0)} day(s) 🔥")
        print("\nOptions:")
        for i in range(1,TOTAL_LEVELS+1):
            print(f"{i}. Level {i}")
        print(f"{TOTAL_LEVELS+1}. Exit")
        choice = input("Select an option: ").strip()
        
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= TOTAL_LEVELS:
                run_level(user, choice)
            elif choice == TOTAL_LEVELS+1:
                save_data()
                print("Progress saved. Goodbye!")
                break
            else:
                print("Invalid option 😭")
        else:
            print("Invalid input 😭")

# -------------------------
# Main
# -------------------------
def main():
    current_user = login()
    dashboard(current_user)

if __name__ == "__main__":
    main()