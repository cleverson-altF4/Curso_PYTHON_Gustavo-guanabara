class Pessoa:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def apresentar(self):
        print(f"Nome: {self.nome}   |    {self.email}")

#Herança a classe Pessoa
class Clientes(Pessoa):
    def __init__(self, nome, email, limite_credito):
        super().__init__(nome, email)
        self.limite_credito = limite_credito


class Funcionario(Pessoa):
    def __init__(self, nome, email, cargo):
        super().__init__(nome, email)
        self.cargo = cargo


class Fornecedor(Pessoa):
    def __init__(self, nome, email, cnpj):
        super().__init__(nome, email)
        self.cnpj = cnpj



p1 = Pessoa("Clevison", "clevison@gmail.com")
p2 = Clientes("Claudia", "Claudia@gmail", 200)
p3 = Funcionario("Cleiton", "cleiton@hotmail", "Funileiro")
p4 = Fornecedor("Luana", "Luana@outlook", 154515)

p1.apresentar()
p2.apresentar()
p3.apresentar()
p4.apresentar()