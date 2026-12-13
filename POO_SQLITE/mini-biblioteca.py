from abc import ABC, abstractclassmethod

class Item(ABC):
    def __init__(self, titulo, codigo):
        self.titulo = titulo
        self.codigo = codigo

    def calcular_multa(self, valor_atraso):
        if valor_atraso < 0:
            return 0

        return valor_atraso * self.multa_por_dia()

    @abstractclassmethod
    def prazo_dias(self):
        pass

    @abstractclassmethod
    def multa_por_dia(self):
        pass

    def apresentar(self):
        print(f"[{type(self).__name__}] {self.titulo} | {self.codigo}")


class Livro(Item):
    def __init__(self, titulo, codigo, autor):
        super().__init__(titulo, codigo)
        self.autor = autor

    def prazo_dias(self):
        return 14

    def multa_por_dia(self):
        return 4

    def apresentar(self):
        print(f"[{type(self).__name__}] {self.titulo} | {self.codigo} | {self.autor}")

class Revista(Item):
    def prazo_dias(self):
        return 14

    def multa_por_dia(self):
        return 3


class DVD(Item):
    def __init__(self, titulo, codigo, duracao_min):
        super().__init__(titulo, codigo)
        self.duracao_min = duracao_min
    def prazo_dias(self):
        return 6

    def multa_por_dia(self):
        return 6


lista = [
    Livro("Harry", 101, "JJW"),
    Revista("Ciencias", 202),
    DVD("Rambo", 303, 20)]


for item in lista:
    item.apresentar()
    print("Multa para 4 dias de atraso: R$", item.calcular_multa(4))