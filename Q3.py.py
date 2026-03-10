une_chaine = "hello"
un_float = None
un_int = None

if type(une_chaine) == str:		# checks for a string
    print("String :", une_chaine)

if type(un_float) == float:		#checks for a float
    print("Float :", un_float)

if type(un_int) == int:			#checks for an int
    print("int :", un_int)


#On ne voit que "String : hello" car c'est la seule variable à vérifier sa condition (être une chaine de caractère)  
#un_float et un_int sont None (Rien) et donc ne peuvent pas vérifier leurs checks de type et ne sont donc pas affichés