def fact_div5(n):
    
    fact = 0			#initialization
    i=1
    
    for i in range (n+1):       #checks every number from 0 to n included (thuss the n+1)
        if ((i%5) == 0) :       #checks for divisibility by 5
            fact += i           #adds the accepted numbers to the factorial
    
    print(fact)
            
