from rich import print

class Livro:
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.totalPaginas = paginas
        self.paginaAtual = 1

        print(f":open_book: Você abriu o livro {self.titulo} que tem {self.totalPaginas} páginas no total. Você agora está na página {self.paginaAtual}")

    def avancarPaginas(self, pagina=1):
        contador = 0
        for pg in range(0, pagina, 1):
            if not self.finalPagina():
                self.paginaAtual += 1
                print(f"Página: {self.paginaAtual}", end=' ')
                contador += 1

    def finalPagina(self) -> bool:
        if self.paginaAtual == self.totalPaginas:
             return True
        else:
            return False

l1 = Livro("Harry potter", 1)
l1.avancarPaginas(2)
print(l1)