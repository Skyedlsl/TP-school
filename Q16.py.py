def rota(L):
    
    temp=[0]*(len(L)+1)             #create a temporary array to shuffle the numbers arround
    size = len(L)
    
    for i in range (size):          
        temp[i+1]=L[i]              #copy the numbers of L in temp but shifted by 1 space
        L[i]=temp[i]                #rewrite the original to have the same numbers as temp 
    
    L[0]=temp[i+1]                  #overwrites the first number of the new L (0) by the last number of temp (aka last number of the original L)
    
    print (L)

rota([15, 65, 84 ,123 ,23])         #returns [23, 15, 65, 84, 123]