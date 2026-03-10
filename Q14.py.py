from random import *			#imports the entire random library

def hasard8 ():
    
    dice1 = randint(1,8)		#rolls both dices
    dice2 = randint(1,8)
    
    if dice1 + dice2 > 8 :		#check the sum of both to give each output
        print("Plus que 8")
    
    elif dice1 + dice2 == 8 :
        print("Somme est 8")
    
    else :
        print("Moins que 8")
        
hasard8()