import xmlrpc.client

PORTA = 9000
URL = f"http://localhost:{PORTA}/"

menu = """
=== Cliente Python ===
1. Cadastrar carro
2. Listar carros
0. Sair
Escolha: 
"""

if __name__ == "__main__":
    proxy = xmlrpc.client.ServerProxy(URL)
    print(f"Cliente conectado a {URL}")

    while True:
        opcao = input(menu).strip()

        if opcao == "0":
            break
        if opcao == "1":
            placa = input("Placa: ")
            modelo = input("Modelo: ")
            try:
                resposta = proxy.registrar_carro(placa, modelo)
                print(resposta)
            except Exception as erro:
                print(f"Erro ao cadastrar: {erro}")
        elif opcao == "2":
            try:
                resposta = proxy.listar_carros()
                print(resposta)
            except Exception as erro:
                print(f"Erro ao listar: {erro}")
        else:
            print("Opcao invalida.")

    print("Cliente encerrado.")
