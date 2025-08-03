import random
import hangman_stages

#list of words for generation
word_list=["Apple","python","hangman","program","beauty","cute"]
chosen_word=random.choice(word_list).lower()
print(" Welcome to Hangman!")
print("Guess the word letter by letter.")
print("You have 6 lives. Good luck!")

#for displaying blanks in place of letters 
display=[]
for _ in chosen_word:
    display.append("_")

print("Word: ", " ".join(display))
#lives
lives=6
guessed_letters=[]
while "_" in display and lives!=0:
    guess=input("guess a letter:").lower()

    if guess in guessed_letters:
        print(" You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        for position in range(len(chosen_word)):
            if chosen_word[position] == guess:
                display[position] = guess
        print("Correct guess!")
    else:
        lives -= 1
        print(f"Wrong guess. Lives left: {lives}")
        print(hangman_stages.stages[6-lives])

        print("Word:", " ".join(display))
        print("Guessed letters:", ", ".join(guessed_letters))
         
    if "_" not in display:
        print("You win! The word was:", chosen_word)
    elif lives == 0:
        print("You lose! The word was:", chosen_word)