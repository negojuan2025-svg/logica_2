litros = float(input("Informe o número de litros vendidos: "))
tipo = input("Informe o tipo de combustível (A - Álcool / G - Gasolina): ").upper()

preco_gasolina = 4.95
preco_alcool = 2.89
valor_a_pagar = 0.0

if tipo == 'A':
    if litros <= 20:
        desconto = 0.03
    else:
        desconto = 0.05
    preco_final_litro = preco_alcool * (1 - desconto)
    valor_a_pagar = litros * preco_final_litro
elif tipo == 'G':
    if litros <= 20:
        desconto = 0.04
    else:
        desconto = 0.06
    preco_final_litro = preco_gasolina * (1 - desconto)
    valor_a_pagar = litros * preco_final_litro
else:
    print("Tipo de combustível inválido!")

if valor_a_pagar > 0:
    print(f"Valor a ser pago: R$ {valor_a_pagar:.2f}".replace('.', ','))