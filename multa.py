velocidade = float(input("Digite a velocidade em Km/h: "))
limite = 80.0

if velocidade > limite:
    excedeu = velocidade - limite
    multa = excedeu * 50.0
    print(f"Limite = {limite:.0f}Km/h")
    print(f"Excedeu {excedeu:.0f}Km/h")
    print(f"multa = {excedeu:.0f}Km/h * R$ 50,00")
    print(f"Valor da multa: R$ {multa:.2f}".replace('.', ','))
else:
    print("Velocidade dentro do limite permitido.")