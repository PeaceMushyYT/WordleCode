import random

class style():					#This code was made freely available at: https://stackoverflow.com/a/54955094
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'

file = open('wordle-nyt-words-14855.csv','r')    #This file was made freely available at: https://gist.github.com/cfreshman/d97dbe7004522f7bc52ed2a6e22e2c04
wordList = []
for i in range (14855):
  wordList.append(file.readline().strip())

def wordchecker(word, wordList, history, hintleft, listofRequiredLetters):           #This procedure checks if the guess is valid
    while True:
        if word.lower() == 'h' and hintleft == 0:							 #Checks if the guess is a hint and if there are hints left
            print("You have no more hints left.")
        elif word.lower() == 'h':											 #Returns that the guess is a hint if there are hints left
            return word
        elif word in history:												 #Checks if the word was previously guessed
            print("This word was guessed previously.")
        elif len(word) != 5:												 #Checks if the length of the word is 5
            print("This word is not 5 letters long.")
        elif word not in wordList:											 #Checks if the word is in the word list of available guesses
            print("This word is not in the word list.")
        elif not all(letter in word for letter in listofRequiredLetters):    #Checks if user used previously guessed letters in the guess; This code was generated using ChatGPT
        	print("You must include these letters in your guess:", ','.join(listofRequiredLetters))
        else:
            return word
        if hintleft != 0:
        	word = input("Please enter another word or type 'h' for a hint: ")
        else:
        	word = input("Please enter another word: ")

def displayString(word, answer):											 #This procedure checks which color to assign each letter in the guess
	coloredCharacterList = []
	for i in range(5):
		if word[i] == answer[i]:
			coloredCharacterList.append(style.GREEN + word[i] + style.RESET)
			usedLetterCount[word[i]] += 1
			newRequiredLetters.append(word[i])
		elif word[i] in answer and usedLetterCount[word[i]] < finalWordLetterCount[word[i]]:
			coloredCharacterList.append(style.YELLOW + word[i] + style.RESET)
			usedLetterCount[word[i]] += 1
			newRequiredLetters.append(word[i])
		else:
			coloredCharacterList.append(word[i])
	return coloredCharacterList

print('Welcome to Wordle!')													#Introductions
name = input('What is your name?: ')
print()
print('Hello', name +'!')
gamecontinue = 0
win = 0
lose = 0
rulecount = 0

while gamecontinue == 0:													#Continues the game while you still want to play

	if rulecount > 0:														#Prints rules depending on if it is the first time playing or if you have already played more than once					
		print("""
Here is a refresher on the rules of the game:
  Green Text - The letter is in the word and in the right spot.
  Yellow Text - The letter is in the word but in the wrong spot.
  Normal Text - The letter is not in the word.
  The word you guess must be 5 letters.
  If a letter is yellow or green in a previous guess, you must use it in the next guess.
  You get two hints but each hint takes a guess away.
  You have 6 guesses to guess the word.""")

	else:
		print("""Here are the rules for the game:
  Green Text - The letter is in the word and in the right spot.
  Yellow Text - The letter is in the word but in the wrong spot.
  Normal Text - The letter is not in the word.
  The word you guess must be 5 letters.
  If a letter is yellow or green in a previous guess, you must use it in the next guess.
  You get two hints but each hint takes a guess away.
  You have 6 guesses to guess the word.""")
	rulecontinue = input("Type 'y' to continue and 'n' to quit: ")
	rulecount += 1

	guessHistory = []
	nonColoredHistory = []
	numguesses = 6
	guessornot = False
	finalword = random.choice(wordList)
	previoushint = []
	hintammount = 2
	requiredLetters = []
	latestword = ''

	if rulecontinue.lower() == 'y':											#Checks if you want to continue to play the game after the rules
		print()
		print('Lets get started!')

		while numguesses > 0:												#Continues asking for words while you still have guesses
			print('You have', numguesses,'guesses left')
			if hintammount == 0:											#Prints prompt to enter word depending on if you have hints left
				wordguess = input("Type a word to guess: ")
			else:
				wordguess = input("Type 'h' for a hint or type a word to guess: ")
			wordguess = wordchecker(wordguess, wordList, nonColoredHistory, hintammount, requiredLetters)

			if wordguess.lower() != 'h':									#Defines varibles that are not colored so you can compare them
				latestword = wordguess
				nonColoredHistory.append(wordguess)

			if wordguess.lower() == 'h':									#If the player asks for a hint, it gives the soonest non green letter from the start of the word
				if len(latestword) == 0 and numguesses == 6:
					print('Letter 1 of the word is',finalword[0])
				elif len(latestword) == 0 and numguesses == 5:
					print('Letter 2 of the word is',finalword[1])
				else:
					for i in range(5):
						if finalword[i] not in previoushint and finalword[i] != latestword[i]:
							print('Letter',i+1,'of the word is',finalword[i])
							previoushint.append(finalword[i])
							if finalword[i] not in requiredLetters:
								requiredLetters.append(finalword[i])
							break
					hintammount -= 1
					numguesses -= 1
					continue

			elif wordguess == finalword:									#If the player guesses the word then it congradulates them and asks if they want to play again
				win += 1
				print()
				print('Good job! You guessed the word in', (6-numguesses),'guesses.')
				print('Your current wins are', str(win) ,'and current loses are',str(lose) +'.')
				numguesses = 0
				endgamecont = input("Type 'y' to play again and 'n' to quit: ")
				if endgamecont.lower() == 'n':
					gamecontinue = 1
				guessornot = True

			else:															#If the player does not ask for a hint or guesses the word, then we save each letter in color to the list
				finalWordLetterCount = {letter: finalword.count(letter) for letter in finalword}   #This code was generated using ChatGPT
				usedLetterCount = {letter: 0 for letter in finalword}                              #This code was generated using ChatGPT
				newRequiredLetters = []
				displayList = displayString(wordguess, finalword)

			for i in range(len(newRequiredLetters)):						#Appends the new letters that have been guessed (yellow or green) to a list so that it can be
				if newRequiredLetters[i] not in requiredLetters:			#checked that it has been guessed in the next guess.
					requiredLetters.append(newRequiredLetters[i])

			numguesses -= 1
			guessHistory.append(''.join(displayList))						#Joins the list of colored letters of the word and appends it to a list that contains all of the previous guesses to be printed
			print()
			if not(guessornot):												#Prints all of the words that have been guessed
				for i in range(len(guessHistory)):
					print(guessHistory[i])

		if not(guessornot):													#Checks if the player lost, prints the answer, and asks if player wants to play again
			lose += 1
			print()
			print('Sorry. You were not able to guess the word.')
			print('The word was',finalword +'!')
			print('Your current wins are', str(win) ,'and current loses are',str(lose) +'.')
			endgamecont = input("Type 'y' to play again and 'n' to quit: ")
			if endgamecont.lower() == 'n':
				gamecontinue = 1

	else:																	#If player does not want to continue after reading the rules this ends the game
		gamecontinue = 1
print()
print('Thank You For Playing Wordle', name + '!')							#Prints thank you message and wins and loses
print('Your wins for the session are', str(win),'and loses for the session are',str(lose) +'.')

if win>lose:																#Prints different messages depending on the wins and loses
	print('Your skills are excellent. See you again soon!')
else:
	print("Better luck next time!")