class Pessoa:
    def __init__(self, nome='', email=''):
        self.nome = nome
        self.email = email

    def apresentar(self):
        print(f"Nome: {self.nome}   |    {self.email}")


#Herança a classe Pessoa
class Clientes(Pessoa):
    def __init__(self, nome, email, limite_credito):
        super().__init__(nome, email)
        self.limite_credito = limite_credito

    def apresentar(self):

        print(f"[Cliente]: {self.nome}  |    [Limite de crédigo]: R$:{self.limite_credito}")
        print(f"Email: {self.nome}{self.email}")




class Funcionario(Pessoa):
    def __init__(self, nome, email, cargo):
        super().__init__(nome, email)
        self.cargo = cargo

    def apresentar(self):
        print("-" * 40)
        print(f"[Funcionário]: {self.nome}   |   [Cargo]: {self.cargo}")
        print(f"Email: {self.nome}{self.email}")
        print("-" * 40)


class Fornecedor(Pessoa):
    def __init__(self, nome, email, cnpj):
        super().__init__(nome, email)
        self.cnpj = cnpj


    def apresentar(self):
        print("-"*40)
        print(f"[Fornecedor]: {self.nome}  | [Cnpj]: {self.cnpj}")
        print(f"Email: {self.nome}{self.email}")
        print("-" * 40)


#---------------------------------------

empresa = {

    Clientes("Claudia", "@gmail", 1500),
    Funcionario("Clevison", "@gmail", "Personal"),
    Fornecedor("Cleiton", "@outlook", 122510)
}

for p in empresa:
    p.apresentar()

