class Pessoa:
    """
        Documentação do estudo
    """
    def __init__(self, nome="", idade=0):
        self.nome = nome
        self.idade = idade


    def __str__(self) -> str: #Dunder method
        return f"Nome: {self.nome} | Idade: {self.idade}"


    def __getstate__(self):
        return f"[Nome: {self.nome} | [Idade: {self.idade}]]"


objeto = Pessoa()
print(objeto.__dict__)
print(objeto.__getstate__())
print(objeto.__class__)
print(objeto.__doc__)

