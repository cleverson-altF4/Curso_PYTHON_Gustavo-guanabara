from rich import print
from rich.panel import Panel

class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.totalPaginas = paginas
        self.paginaAtual = 1

        print(f":open_book: Você abriu o livro {self.titulo} que tem {self.totalPaginas} páginas no total. ")


    def avancarPaginas(self, quantidade=1):
        contador = 0
        for pg in range(0, quantidade, 1):
            if not self.finalPagina():
                self.paginaAtual += 1
                print(f"Página: {self.paginaAtual} :arrow_forward:", end=' ')
                contador += 1
        print(Panel(f"\n\n[red]Você avançou {contador} páginas e agora está na página: {self.paginaAtual}[/]"))

    def finalPagina(self) -> bool:
        if self.paginaAtual == self.totalPaginas:
             return True
        else:
            return False

l1 = Livro("Harry potter", 85)
l1.avancarPaginas(5)
