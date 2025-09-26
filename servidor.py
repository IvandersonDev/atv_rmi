from xmlrpc.server import SimpleXMLRPCServer
from typing import List

PORTA = 9000

class ServicoCarros:
    def __init__(self) -> None:
        self._carros: List[str] = []

    def registrar_carro(self, placa: str, modelo: str) -> str:
        descricao = f"{placa.strip().upper() or 'SEM-PLACA'} - {modelo.strip() or 'SEM-MODELO'}"
        self._carros.append(descricao)
        print(f"[SERVIDOR] Cadastro recebido: {descricao}")
        return f"Carro cadastrado: {descricao}"

    def listar_carros(self) -> str:
        print("[SERVIDOR] Listagem solicitada")
        if not self._carros:
            return "Nenhum carro cadastrado."
        linhas = ["Carros cadastrados:"]
        for indice, carro in enumerate(self._carros, start=1):
            linhas.append(f"{indice}. {carro}")
        return "\n".join(linhas)

if __name__ == "__main__":
    with SimpleXMLRPCServer(("localhost", PORTA)) as servidor:
        servico = ServicoCarros()
        servidor.register_instance(servico)
        print(f"Servidor XML-RPC ouvindo na porta {PORTA}...")
        servidor.serve_forever()
