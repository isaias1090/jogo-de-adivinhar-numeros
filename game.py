import random 
numero=random.randint(1,50)
tentativas=0
while True:
  palpite= int(input("\nDigite seu palpite! "))
  tentativas+=1
  if numero==palpite:
    print (f"Você acertou em {tentativas} tentativas!")
    break
  elif tentativas==5:
    print(f"Você chegou ao maximo de tentativas! O numero era {numero}")
    break
  elif numero < palpite:
      print("o numero é menor que o seu palpite")
  elif numero > palpite:
      print("o numero é maior que o seu palpite")  
