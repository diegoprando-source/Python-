temperatura = int(input("qual a temperatura atual em  graus celcius "))

if temperatura >=80 :
    print("alerta de  temperatura ")

else:
  print("temperatura normal")


temperatura = int(input("qual a temperatura  da maquina  "))

while temperatura < 80 :
   print("monitoramento de equipamento")
   temperatura = temperatura + 5 
   if temperatura >= 80 :
      print("alerta de temperatura elevada ")
      