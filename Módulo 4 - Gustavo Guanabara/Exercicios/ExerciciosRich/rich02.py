from pygments.styles.night_owl import blue
from rich import print, color
from rich.panel import Panel

caixa = Panel("Clevison", width=30, title="Caixa", style=blue)
print(caixa)