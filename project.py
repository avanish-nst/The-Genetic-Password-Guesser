import random

target = list(input())   # Starting guess
current=[]
for i in range(len(target)): # String of same length
    current.append("0") 

alphabet = "abcdefghijklmnopqrstuvwxyz"    #alphabets

attempts = 0

def get_random_char():

    return random.choice(alphabet)      # Generating a random letter

while current!=target:
    for i in range(len(target)):
        if current[i]!=target[i]:
            current[i]=get_random_char()
    attempts+=1
    print("".join(current))
    
print("Attempts:",attempts)
