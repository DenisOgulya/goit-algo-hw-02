# Task 2
import random
from collections import deque

def polindrome(word):
    word = word.lower()
    dq = deque()
    for letter in word:
        if letter.isalpha():
            dq.append(letter)

    while len(dq)>1:
        if dq.popleft()!=dq.pop():
            print("The word is not a palindrome.")
            return
    print("The word is a palindrome.")

polindrome("Abaaba")

# Task 2
from queue import Queue 
claims = Queue()
n=1

def generate_request():
    global n
    new_claim = f'claim {n}'
    claims.put(new_claim)
    print('-------------------------------')
    print(f'{new_claim} added to the queue')
    print('-------------------------------')
    n+=1
    
def process_request():
    global n
    if not claims.empty(): 
        claim = claims.get()
        print('-------------------------------')
        print(f'{claim} is in work')
        print('-------------------------------')
    else:
        print('-------------------------------')
        print("No claims to process.")
        print('-------------------------------')
      
      
def main():
    while True:
        print('Chose an action:')
        print("1. Generate a request") 
        print("2. Process requests")
        print("3. Exit")
        choice = input('Enter 1, 2 or 3: ')
        if choice == '1':
            generate_request()
        elif choice == '2':
            process_request()
        elif choice == '3':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
