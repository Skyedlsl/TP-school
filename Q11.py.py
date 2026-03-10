def summ(tab):
    size = len(tab)         #gets tab's lengh to use in the for loop
    somme = 0
    
    for i in range (size):  #sums every number of the array
        somme+=tab[i]
    
    print (somme)
    
summ([3,2,45,11])           #returns 61