from rich import print
from rich.panel import Panel

#Resultado da forma do Guanabara
class Churrasco:
    consumo_padrao:float = 0.400
    preco:float = 82.40


    def __init__(self,  titulo, quantidade):
        self.titulo = titulo
        self.participantes = quantidade


    def __str__(self) -> str:
        return f"{self.titulo} com {self.participantes}"

    def calculoCustoCarne(self) -> float:
        return self.participantes * Churrasco.consumo_padrao  #uso da classe Churrasco

    def calcularCustoTotal(self) -> float:
        return self.calculoCustoCarne() * self.__class__.preco # o Uso do self.__class__

    def calcularCustoIndividual(self) -> float:
        return self.calcularCustoTotal() / self.participantes

    def analisar(self):
        conteudo = f"Analisando [red]{self.titulo}[/] com os [blue]{self.participantes}[/] participantes\n"
        conteudo += f"Cada participante comerá {Churrasco.consumo_padrao} KG e cada kg de carne custa R${Churrasco.preco:,.2f}" #O uso da classe Churrasco.
        conteudo += f'\nA recomendação é comprar R${self.calculoCustoCarne():,.2f} kg de carne'
        conteudo += f"\nCada pessoa irá consumir {self.calcularCustoIndividual()} gramas de carne"
        conteudo += f"\nO custo total de carne R${self.calcularCustoTotal():,.2f}"
        painel = Panel(conteudo, title=f"{self.titulo}", width=80)
        print(painel)

c1 = Churrasco("Churrasco do Zoi", 15)
c1.analisar()
