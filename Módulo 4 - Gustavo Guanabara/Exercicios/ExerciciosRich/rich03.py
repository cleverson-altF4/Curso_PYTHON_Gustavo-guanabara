from rich import print
from rich.table import Table

tabela = Table(title="Conta Bancária")
tabela.add_column("ID:")
tabela.add_column("Nome:", style="blue", justify="center")
tabela.add_column("Preço")
tabela.add_column("Total", style="red")
tabela.add_row("1", "Clevison", "150", "150",)
tabela.add_row("2", "Claudia", "250", "250")
tabela.add_row("3", "Cleiton", "350", "350")


print(tabela)