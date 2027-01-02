def reverse(text):
    lenText = len(text) -1
    revText = ""
    while lenText >= 0:
        revText += text[lenText]
        lenText -=1 # Fixed! it was the order of these lines?
    return revText

# correct
def  count_vowels(text):
    # use toLowercase
    ttext = text.lower()
    count = 0
    vowels = ["a", "e", "i", "o", "u"]
    for i in ttext:
        if i in vowels:
            count += 1
    return count

def fizz_buzz(num):
    for i in range (1, num):
        fizz = i % 3
        buzz = i % 5
        if fizz == 0 and buzz == 0:
            print("FizzBuzz")
        elif fizz == 0:
            print("Fizz")
        elif buzz == 0:
            print("Buzz")
        else:
            print(i)

fizz_buzz(20)

#correct
def largest(numbers):
    if numbers == []:
        return
    lNum = numbers[0]
    for i in numbers:
        if lNum < i:
            lNum = i
    return lNum

def word_lengths(words):
    if words == []:
        return {}
    wordDict = {}
    for i in words:
        wordDict[i] = len(i)
    return wordDict

    