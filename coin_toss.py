# FILE NAME - coin_toss.py

# NAME: Michael Martizano
# DATE: 2/28/2026
# BRIEF DESCRIPTION:   Program will pick a random number between 1 and 100
# if the number is > 51 then it will show tails otherwise it will pick tails



# 1. Make sure you fill out the comments above
# 2. Write your code in the proper spot
# 3. Be sure to answer the Reflection Questions and Attestation below
# 4. The Sample Output has been included in this code for your convenience



########## ENTER YER CODE BELOW THIS LINE ##########

# Don't forget to import random!!!!!
import random

def main():
    coin_toss()

def coin_toss():
    print('===== Coin Flipper =====')
    random_number = random.randint(0,100)
    if random_number > 51:
        print('Tails')
    else:
        print("Heads")


main()




########### END YER CODE ABOVE THIS LINE ###########

    



########################################
#          SAMPLE OUTPUT
########################################
'''
===== Coin Flipper =====
Heads
'''



'''
===== Coin Flipper =====
Tails
'''


########################################
#          REFLECTION QUESTIONS
########################################

'''

1. What was the hardest part of completing this lab? 
Remembering to import random







'''
