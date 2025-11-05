# Leia um inteiro e informe:
# se é par ou ímpar;
# se é positivo, negativo ou zero;
# se é múltiplo de 5.
# Ex.: -10 → “Par, Negativo, Múltiplo de 5”.

pedirnumero = int(input("Digite um número: "))
verificarpar = ""
verificarnegativo = ""
verificarmulti = ""

if pedirnumero % 2:
    verificarpar = "Par"
else:
    verificarpar = "Impar"

if pedirnumero < 0:
    verificarnegativo = "Negativo"
elif pedirnumero == 0:
    verificarnegativo = "Zero"
else:
    verificarnegativo = "Positivo"

if pedirnumero % 5 == 0:
    verificarmulti = "Múltiplo de 5"
else:
    verificarmulti = "Não é múltiplo de 5"

print(f"{pedirnumero} -> {verificarpar}, {verificarnegativo}, {verificarmulti}.")