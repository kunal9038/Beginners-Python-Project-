
print("🦸 Welcome to the 'which avenger are you?. Quiz! 🦸 ")
print("Answer the followng questions to find out who you are...\n")

scores = {
    "Iron Man": 0,
    "Captain America": 0,
    "Thor": 0,
    "Hulk": 0,
    "Black Widow": 0

}

print("1️⃣ What is your greatest strength?: ")
print("a) Intelligence")
print("b) Bravery")
print("c) Power")
print("d) Anger")
print("e) Stealth")
answer = input("Your Choice (a/b/c/d/e): ").lower()

if answer == "a":
    scores["Iron Man"] += 1
elif answer == "b":
    scores["Captain America"] += 1
elif answer == "c":
    scores["Thor"] += 1 
elif answer == "d":
    scores["Hulk"] += 1
elif answer == "e":
    scores["Black Widow"] +=1

# Question 2
print("\n2️⃣ What’s your favorite hobby?")
print("a) Building gadgets")
print("b) Training or exercising")
print("c) Exploring new worlds")
print("d) Smashing things")
print("e) Spying and investigating")
answer = input("Your choice (a/b/c/d/e): ").lower()

if answer == "a":
    scores["Iron Man"] += 1
elif answer == "b":
    scores["Captain America"] += 1
elif answer == "c":
    scores["Thor"] += 1
elif answer == "d":
    scores["Hulk"] += 1
elif answer == "e":
    scores["Black Widow"] += 1

# Question 3
print("\n3️⃣ What’s your favorite color?")
print("a) Red")
print("b) Blue")
print("c) Silver")
print("d) Green")
print("e) Black")
answer = input("Your choice (a/b/c/d/e): ").lower()

if answer == "a":
    scores["Iron Man"] += 1
elif answer == "b":
    scores["Captain America"] += 1
elif answer == "c":
    scores["Thor"] += 1
elif answer == "d":
    scores["Hulk"] += 1
elif answer == "e":
    scores["Black Widow"] += 1

result = max(scores, key=scores.get)

print("\n✨ You are most like... ✨")
print(f"💥 {result}! 💥")

# Optional: add a short personality line
if result == "Iron Man":
    print("You’re smart, confident, and love technology. Genius, billionaire, playboy, philanthropist!")
elif result == "Captain America":
    print("You’re brave, loyal, and always do what’s right.")
elif result == "Thor":
    print("You’re powerful, charming, and maybe a bit dramatic!")
elif result == "Hulk":
    print("You’re calm... until you’re not. Don’t make yourself angry!")
elif result == "Black Widow":
    print("You’re clever, stealthy, and always one step ahead.")

