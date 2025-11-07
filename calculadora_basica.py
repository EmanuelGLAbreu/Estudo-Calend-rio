numero1=input("Insira o seu numero 1: ")
numero1=int(numero1)
numero2=input("Insira o seu numero 2: ")
numero2=int(numero2)
operacao = input("Insira a operacao ")
resultado=0

if operacao=='+':
    resultado=numero1+numero2
elif operacao=='-':
    resultado=numero1-numero2
elif operacao=='*':
    resultado=numero1*numero2
elif operacao=='/':
    resultado=numero1/numero2
else:
    print("Insira uma operacao valida")

print(f"O resultado {numero1} {operacao} {numero2} da o {resultado}")