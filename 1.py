chuqurli = float(input("Quduq chukurligii kiriting:"))
tepaga = int(input("Bir kunda necha metr tepaga kotarlidi: "))
pastga = int(input("Kechasi sirganishi: "))
yurgani = 0
kun = 0
if tepaga > pastga:
    while chuqurli > yurgani:
        kun+=1
        yurgani = tepaga + yurgani 
        if chuqurli != yurgani:
            yurgani-=pastga
   
        
else : 
    print("tepaga > pastga bolish kerak!")
        
print(kun)