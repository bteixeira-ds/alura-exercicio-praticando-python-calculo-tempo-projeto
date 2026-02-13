a = int(input("Informe os dias para atividade A: "))
b = int(input("Informe os dias para atividade B: "))
c = int(input("Informe os dias para atividade C: "))

soma = a+b+c

if a or b or c < 0:
    print("Erro: os dias não podem ser negativos")  
else:
    print(f"{soma}")