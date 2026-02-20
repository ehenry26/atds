#!/usr/bin/env python3
""" 
A palindrome is a word or expression that reads the same forwards and backwards. "Eve" is a palindrome, as is "racecar." Typically capitalization, punctuation, and spacing aren't considered part of the expression, so "Madam in Eden, I'm Adam" is also a valid palindrome.

Also: "A man, a plan, a canal: PANAMA!"

Given that a palindrome has to include letters, the empty string "" is not a palindrome, although single letters like "e" are.

Write a program palindrome_checker.py that includes a class definition for PalindromeChecker that includes at least two methods:

a setter method set_strict_mode() that takes a boolean value as input, which turns "strict mode" on and off
a boolean method is_palindrome(phrase) that takes a phrase as a parameter and returns true if the phrase is a palindrome, and false if it isn't. This method should use a Deque object to check the expression, and return True if the expression entered is a valid palindrome.
If "strict mode" is on, a palindrome will only be indicated if the phrase reads exactly the same, forwards and backwards, including spaces, punctuation, and case (upper and lower). If "strict mode" is off, then spaces, punctuation, and different cases are allowed, and the phrase will be identified as a palindrome because their letters all match.

You may wish to write an additional helper method sanitize(phrase) that will produce a new, "sanitized" version of a phrase that doesn't have any spaces, punctuation, or uppercase letters in it. This method can be useful when "strict mode" is off.

The main() function in the palindrome_checker.py can be used to perform a series of tests.

Sample interaction with tester:

Palindrome Checker!
Do you want strict mode 1) on, or 2) off? --> 1
Phrase: Madam in Eden, I'm Adam!
Not a palindrome.

Palindrome Checker!
Do you want strict mode 1) on, or 2) off? --> 2
Phrase: "Madam in Eden, I'm Adam!"
Is a palindrome.

Palindrome Checker!
Do you want strict mode 1) on, or 2) off? --> 1
Phrase: racecar a racecar
Is a palindrome.

"""

__author__ = "Elissa Henry"
__version__ = "2026-02-19"

from atds import Deque
import string

class PalindromeChecker():

    def __init__(self):
        self.mode = 1

    def set_strict_mode(self, user_input): 
        if user_input == 1:
            self.mode = 1
            # 1) on    
        else:
            self.mode = 2
            # 2) off
            
    def clean(self, phrase):
        """Removes the punctuation"""
        clean_phrase = ""
        for char in phrase:
            if ('a' <= char <= 'z') or ('A' <= char <= 'Z'):
                clean_phrase += char.lower()
        ## I had to search for this command
        return clean_phrase
        
    def is_palindrome(self, phrase):
        if self.mode == 2: #this is strict mode on
            phrase = self.clean(phrase)
        
        dq = Deque()

        for char in phrase:
            dq.add_rear(char)

        while dq.size() > 1:
            f = dq.remove_front()
            b = dq.remove_rear()
            if f != b:
                return False

        return True

def main():
    print("Palindrome Checker!")

    my_checker = PalindromeChecker()

    select_mode = int(input("Do you want strict mode 1) on, or 2) off? (input 1 or 2) "))
    my_checker.set_strict_mode(select_mode)

    print("Your mode has been selected, please type a phrase")
    phrase = input("Phrase: ")

    if my_checker.is_palindrome(phrase):
        print("Yes, this is a palindrome!")
    else:
        print("No, this is not a palindrome!")

if __name__ == "__main__":
    main()