#Coin flip: print Heads or Tails randomly, 10 times using a for loop. Count how many of each you got.
import random
coins=["heads", "tails"]
for flip in range(10):
    print(random.choice(coins))
    


