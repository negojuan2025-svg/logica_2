entrada = input("Digite um número inteiro: ").strip()

if entrada == "":
    print("Dado inválido")
else:
    try:
        numero = int(entrada)
        print(f"Número digitado: {numero}")
    except ValueError:
        print("Dado inválido (não é um inteiro válido)")