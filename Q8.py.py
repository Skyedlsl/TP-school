nbr_mouse = 5
week = 1
quota = 1000

while nbr_mouse < quota:                                         				#repeats the evolution for 15 weeks
    nbr_mouse = nbr_mouse*1.5 + 2
    week += 1

print("quota of", quota, "mouses reached on week", week, ". Number of mice :", int(nbr_mouse))  #truncate the number of mice to have an integer instead of a float