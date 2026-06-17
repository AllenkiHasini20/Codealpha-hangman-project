import random
animals = ["tiger", "elephant", "rabbit", "giraffe"]
countries = ["india", "canada", "japan", "brazil"]
technology = ["python", "keyboard", "network", "computer"]

print("===== HANGMAN GAME =====")
name = input("Enter your name: ")
score = 0
wins = 0
losses = 0
streak = 0
print("\nGAME RULES")
print("1. Guess letters to find the hidden word.")

print("2. You can use one hint per game.")
print("3. Wrong guesses reduce lives.")
print("4. Guessing the whole word gives bonus points.")

play_again = "yes"

while play_again == "yes":
    print("\nChoose Category")
    print("1. Animals")
    print("2. Countries")
    print("3. Technology")

    category = input("Enter choice: ")

    if category == "1":
        word = random.choice(animals)
        category_name = "Animals"
    elif category == "2":
        word = random.choice(countries)         
        category_name = "Countries"
    else:
        word = random.choice(technology)
        category_name = "Technology"

    print("\nChoose Difficulty")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty = input("Enter choice: ")

    if difficulty == "1":
        lives = 8
        win_points = 5
    elif difficulty == "2":
        lives = 6
        win_points = 10
    else:
        lives = 4
        win_points = 15

    guessed_letters = []
    wrong_letters = []
    hint_used = False

    print("\nCategory:", category_name)

    while lives > 0:

        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        remaining = 0
        for letter in word:
            if letter not in guessed_letters:
                remaining += 1

        print("\nWord:", display_word)
        print("Lives:", lives)
        print("Score:", score)
        print("Streak:", streak)
        print("Wrong Letters:", wrong_letters)
        print("Guessed Letters:", guessed_letters)
        print("Letters Remaining:", remaining)

        if "_" not in display_word:
            print("\n🎉 Congratulations", name)
            print("You guessed:", word)

            score += win_points
            wins += 1
            streak += 1
            break

        print("\n1. Guess Letter")
        print("2. Guess Whole Word")
        print("3. Use Hint")

        choice = input("Enter option: ")

        if choice == "1":

            guess = input("Enter a letter: ").lower()

            if len(guess) != 1:
                print("Enter only one letter.")
                continue

            if guess in guessed_letters or guess in wrong_letters:
                print("Already guessed.")
                continue

            if guess in word:
                guessed_letters.append(guess)
                print("Correct!")
                score += 2
            else:
                wrong_letters.append(guess)
                lives -= 1
                print("Wrong Guess!")

        elif choice == "2":

            word_guess = input("Enter the word: ").lower()

            if word_guess == word:
                print("Excellent! Correct Word")
                score += win_points + 5
                wins += 1
                streak += 1
                break
            else:
                lives -= 2
                print("Wrong Word!")

        elif choice == "3":

            if hint_used:
                print("Hint already used.")
            else:
                for letter in word:
                    if letter not in guessed_letters:
                        guessed_letters.append(letter)
                        print("Hint Letter:", letter)
                        hint_used = True
                        score -= 1
                        break

        else:
            print("Invalid Choice")

    if lives <= 0:
        print("\nGame Over!")
        print("Correct Word:", word)

        losses += 1
        streak = 0

    print("\n===== PLAYER STATS =====")
    print("Player:", name)
    print("Wins:", wins)
    print("Losses:", losses)
    print("Current Score:", score)

    if score <= 20:
        rank = "Beginner"
    elif score <= 50:
        rank = "Intermediate"
    else:
        rank = "Expert"

    print("Rank:", rank)

    play_again = input("\nPlay Again? (yes/no): ").lower()

print("\n===== FINAL RESULT =====")
print("Player:", name)
print("Wins:", wins)
print("Losses:", losses)
print("Final Score:", score)
print("Thanks for Playing!")