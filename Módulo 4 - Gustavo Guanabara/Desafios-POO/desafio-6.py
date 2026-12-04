from rich import print
from rich.panel import Panel
from time import sleep

class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.totalPaginas = paginas
        self.paginaAtual = 1

        print(Panel(f":open_book: Você abriu o livro {self.titulo} que tem {self.totalPaginas} páginas no total. ", width=80))


    def avancarPaginas(self, quantidade=1):
        contador = 0
        for pg in range(0, quantidade, 1):
            if not self.finalPagina():
                self.paginaAtual += 1
                sleep(0.5)
                print(f"Página :arrow_forward: {self.paginaAtual} ", end='\n')
                contador += 1

        print(Panel(f"[red]Você avançou {contador} páginas Agora está na página: {self.paginaAtual}[/]\n", width=50, title=f'{self.titulo}'))
        if self.finalPagina():
            print(f"Você chegou no final da página de {self.titulo}")


    def finalPagina(self) -> bool:
        if self.paginaAtual == self.totalPaginas:
             return True
        else:
            return False

l1 = Livro("Harry potter", 20)
l1.avancarPaginas(20)
