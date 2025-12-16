import random 
import hangascii


hang = hangascii.STAGES
words = ['doraemon', 'bayblade', 'pokemon', 'shinchan', 'perman']

taken_word = random.choice(words)
word_list = list(taken_word)
count = 0
output = list("_" * len(taken_word))
guessed = set()
print(hangascii.LOGO)
print('\nLet\'s start the game!')

while "".join(output) != taken_word and count < len(hang) - 1:
    
    print(hangascii.lives(len(hang) - 1 - count, len(hang) - 1))
    print(hang[count])
    print('Guess a letter for this word:')
    print(f'{" ".join(output)}\n')    
    
    guess = input('Choose a letter: ').lower()
    
    if guess == '' or not guess.isalpha() or len(guess) > 1:
        print("Please enter a valid single letter.")
        continue
    else:
        if guess in guessed:
            print('Already guessed. Please try a different lette.')
            continue
        else:
            guessed.add(guess)
            if guess in word_list:
                for i in range(taken_word.count(guess)):
                    output[word_list.index(guess)] = guess
                    # Remove all occurrences of guessed letter from mutable copy
                    word_list[word_list.index(guess)] = "_"
                print('Yay! Correct guess.\n')
            
            else:
                print('Oh-Ho! Incorrect guess.')
                count += 1
    
if count >= len(hang) - 1:
    print('Sorry, but the man is hanged. You lost!')
    print(hangascii.lives(0, len(hang) - 1))
    print(hang[-1])
    
elif "".join(output) == taken_word:
    print('Congratulations!! You won.')
    print(hangascii.WIN_ART)
    print(f'Your guesses:\n{guessed}')
