from random import *		    #imports the entire random library

def somme_hasard(n):
    
    dices=[0]*n                     #creates an array of n size full of 0
    
    for i in range (n):             #launch a 6 faced dice and writes it's value in order in the array
        dices[i]=randint(1,6)
    
    print(dices)                    #returns the results
    
somme_hasard(8)
