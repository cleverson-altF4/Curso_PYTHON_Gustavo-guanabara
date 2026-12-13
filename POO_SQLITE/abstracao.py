from abc import ABC, abstractclassmethod

class Pessoa(ABC):
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    @abstractclassmethod
    def tipo(self):
        """ Modo abstrato"""
        pass

    def apresentar(self):
        print(f"[{self.tipo()}] -> {self.nome}| {self.email}")

class Funcionario(Pessoa):
    def tipo(self):
        return "Funcionario"


class Cliente(Pessoa):
    def tipo(self):
        return "Cliente"


p1 = Funcionario("Clevison", "clevison@gmail").apresentar()
p2 = Cliente("Claudia", "Claudia@outlook").apresentar()