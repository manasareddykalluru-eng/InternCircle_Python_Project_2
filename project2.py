
import random
from collections import Counter

# Number Guessing Game
print("===== NUMBER GUESSING GAME =====")
secret_number = random.randint(1, 100)
for i in range(3):
    guess = int(input("Enter your guess: "))
    if guess == secret_number:
        print("Congratulations! You Won!")
        print("Attempts:", i + 1)
        break
    elif guess < secret_number:
        print("Too Low!")
    else:
        print("Too High!")
else:
    print("Game Over!")
    print("Correct Number:", secret_number)
# Word Counter
print("\n===== WORD COUNTER =====")
text = input("Enter a sentence: ")
words = text.split()
print("Total Words:", len(words))
print("Total Characters:", len(text))
word_count = Counter(words)
print("Word Frequency:")
for word, count in word_count.items():
    print(word, ":", count)
