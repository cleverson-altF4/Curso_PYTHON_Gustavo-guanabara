
class ContaBancaria:
    """
    Cria uma conta bancária que faz saques e depósitos.
    """

    def __init__(self, id, nome="", saldo=0):
        self.id = id
        self.nome = nome
        self.saldo = saldo
        self.valoresSacados = []
        self.valoresDepositados = []

    def __str__(self):
        return f"""
    Conta: {self.id}
    Titular: {self.nome}
    Saldo: ${self.saldo:.2f}
    """

    def depositar(self, valor):
        if valor <= 0:
            return "Informe um valor válido para depósito"

        self.saldo += valor
        self.valoresDepositados.append(valor)
        return f"{self.nome} depositou ${valor:.2f}"

    def sacar(self, valor):

        if valor <= 0:
            return "Informe um valor válido para saque"

        if valor <= self.saldo:
            self.saldo -= valor
            self.valoresSacados.append(valor)

            return f"O valor sacado foi de ${valor:.2f}"

        else:
            return "Saldo insuficiente"

    def extrato(self):
        return f"""
{self.id} - Nome: {self.nome}
    Saldo: ${self.saldo:.2f}
    Valores depositados = {self.valoresDepositados}
    Valores Sacados: {self.valoresSacados}
"""


conta1 = ContaBancaria(1, "Clevison", 3000)

print(conta1.depositar(3000))
print(conta1.sacar(20))
print(conta1.sacar(40))
print(conta1.depositar(1000))
print(conta1.extrato())
print(conta1.sacar(4500))
print(conta1.extrato())

