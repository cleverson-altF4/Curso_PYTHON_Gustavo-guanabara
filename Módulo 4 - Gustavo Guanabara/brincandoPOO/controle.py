from time import  sleep
#import os
from rich.panel import Panel
#from rich import print

class TV:
    volumeMax = 100
    canalMax = 20

    def __init__(self, marca):
        self.marca = marca
        self.volume = 10
        self.ligada = False
        self.canal = 1

    def __str__(self) -> str:

        if not self.ligada:
            return f"{self.marca} | Desligada"
        else:
            return f"{self.marca} | Ligada"


    def ligarTV(self):
        self.ligada = True
        print('''
            Ligando Televisão
                ''')
        sleep(1.5)
        print(f"{self.marca} - Ligada")

    def desligarTV(self):
        self.ligada = False
        print('''
            Desligando Televisão
               ''')
        print(f"{self.marca} - Desligando")
        sleep(1.5)


    def aumentarVolume(self):
        if not self.ligada:
            print("TV desligada")
            return

        if self.volume >= self.volumeMax:
            print(f"Volume está no máximo")
            return
        self.volume += 1


    def diminuirVolume(self):
        if not self.ligada:
            print("TV Ligada")
            return

        if self.volume <= 0:
            print(f"Volume já está no mínimo")
            return
        self.volume -= 1

    def mudarCanal(self, opcao):
        if not self.ligada:
            print("TV desligada")
            return

        if opcao < 1 or opcao > self.canalMax:
            print(f"Selecione o canal existente | {self.canal} até {self.canalMax}")
            return

        self.canal = opcao

        if opcao == 9:
            print("SBT")
        elif opcao == 11:
            print("Globo")
        elif opcao == 13:
            print("Record")
        else:
            print(opcao)

    def barraVolume(self):
        tamanho = 10
        quantidade = self.volume * tamanho // self.volumeMax
        cheio = "█" * quantidade
        vazio = "." * (tamanho - quantidade)
        return f"Volume: [{cheio}{vazio}] [{self.volume}/{self.volumeMax}]"

televisao = TV("Samsung")
#televisao.estrutura()
televisao.ligarTV()
print(televisao.barraVolume())
televisao.desligarTV()
