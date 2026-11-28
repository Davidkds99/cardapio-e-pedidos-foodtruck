"""Modelo de pedido do Food Truck, com Strategy para descontos."""
from abc import ABC, abstractmethod


class Desconto(ABC):
    """Estratégia: define como o desconto é aplicado ao subtotal."""

    @abstractmethod
    def aplicar(self, subtotal: float) -> float:
        ...


class SemDesconto(Desconto):
    def aplicar(self, subtotal: float) -> float:
        return subtotal


class DescontoPercentual(Desconto):
    def __init__(self, percentual: float):
        if not 0 <= percentual <= 100:
            raise ValueError("percentual deve estar entre 0 e 100")
        self.percentual = percentual

    def aplicar(self, subtotal: float) -> float:
        return subtotal * (1 - self.percentual / 100)


class Pedido:
    def __init__(self, desconto: Desconto | None = None):
        self.itens: list[tuple[str, float]] = []
        self.desconto = desconto or SemDesconto()

    def adicionar_item(self, nome: str, preco: float) -> None:
        self.itens.append((nome, preco))

    def remover_item(self, nome: str) -> None:
        for i, (n, _) in enumerate(self.itens):
            if n == nome:
                del self.itens[i]
                return

    def total(self) -> float:
        subtotal = sum(preco for _, preco in self.itens)
        return round(self.desconto.aplicar(subtotal), 2)
