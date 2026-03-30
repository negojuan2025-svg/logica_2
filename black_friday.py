preco_total = float(input("Informe o preço total da venda: R$ "))
print("\nCódigos de Pagamento:")
print("1 - À vista (em espécie) (-10%)")
print("2 - Cartão de débito (-5%)")
print("3 - Cartão de crédito (-3%)")
print("4 - PIX (-7.5%)")
condicao = input("\nInforme o código da condição de pagamento: ")

desconto = 0
if condicao == '1':
    desconto = 0.10
elif condicao == '2':
    desconto = 0.05
elif condicao == '3':
    desconto = 0.03
elif condicao == '4':
    desconto = 0.075
else:
    print("Código inválido! Nenhum desconto será aplicado.")

valor_final = preco_total - (preco_total * desconto)
print(f"Valor final a ser pago: R$ {valor_final:.2f}".replace('.', ','))