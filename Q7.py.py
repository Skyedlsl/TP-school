nbr_mouse = 5							    	 	#initialization
week = 0

for i in range (15):                                                	 	#repeats the evolution for 15 weeks
    nbr_mouse = nbr_mouse*1.5 + 2
    week += 1

print("there are", int(nbr_mouse), "mice after", week, "weeks passed") 	#truncate the number of mice to have an integer instead of a float