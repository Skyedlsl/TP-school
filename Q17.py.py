def rotate(L,n):
    
    temp=[0]*(len(L)+n)             #create a temporary array to shuffle the numbers arround
    size = len(L)                   
    
    for i in range (size):          
        temp[i+n]=L[i]              #copy the numbers of L in temp but shifted by 1 space
        L[i]=temp[i]                #rewrite the original to have the same numbers as temp
        
    for j in range (n):             #replace the remaining 0 (the first n cases of the new L are 0) with the last numbers of temps in order
        L[j]=temp[size+j]
        
    print (L)                       

rotate([1, 2, 3 ,4 ,5, 6, 7],2)     #returns [6, 7, 1, 2, 3, 4, 5]