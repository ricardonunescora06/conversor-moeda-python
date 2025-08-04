def exibir_menu():
    print("=== Conversor de Moeda ===")
    print("1 - Real para Dólar")
    print("2 - Real para Euro")
    print("3 - Real para Bitcoin")
    print("4 - Sair")

def converter(valor, taxa):
    return valor * taxa

def main():
    taxas = {
        "1": 0.19,     # Dólar
        "2": 0.17,     # Euro
        "3": 0.000003  # Bitcoin
    }

    while True:
        exibir_menu()
        opcao = input("Escolha a opção: ")

        if opcao == "4":
            print("Saindo do conversor...")
            break

        if opcao not in taxas:
            print("Opção inválida.")
            continue

        try:
            valor = float(input("Digite o valor em Real: R$ "))
            resultado = converter(valor, taxas[opcao])
            print(f"Valor convertido: {resultado:.2f}")
        except ValueError:
            print("Digite um valor válido!")

if __name__ == "__main__":
    main()
