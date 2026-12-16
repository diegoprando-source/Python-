# operaçoes de comparaçao
# == , =>, =<, != <, >

print(10 == 10)
print(10 != 10)
print(10 > 11 )
print(10 <= 15 )
print(10 >= 15 )
print("indio" == "indio")

#condicionais
# if,else,elif
print(bool(1))

if 1 : 
    print("entrou no if ") #identação 

elif 10 == 10 :
    print("entrou no elif")


else:
    print("entre no else ")

    #cinema e o filme é para 18 anos 
    #regras se tiver 18 anos , pode entrar
    #se nao tiver 18 anos , somente com acompanhante 
    # nao pode entrar 

idade = 18
acompanhante = False

   
   
if idade >= 18 :
        print("liberado sem acompanhante")
elif acompanhante == True :
        print("consgue chamar o acompamhante")
else :
      print("nao pode entrar ")       











