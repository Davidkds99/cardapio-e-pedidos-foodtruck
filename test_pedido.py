import pytest

from src.pedido import DescontoPercentual, Pedido


def test_total_sem_desconto():
    pedido = Pedido()
    pedido.adicionar_item("X-Burger", 25.00)
    pedido.adicionar_item("Suco", 8.00)
    assert pedido.total() == 33.00


def test_total_com_desconto_percentual():
    pedido = Pedido(DescontoPercentual(10))
    pedido.adicionar_item("X-Burger", 25.00)
    pedido.adicionar_item("Suco", 8.00)
    assert pedido.total() == 29.70


def test_remover_item_atualiza_total():
    pedido = Pedido()
    pedido.adicionar_item("X-Burger", 25.00)
    pedido.adicionar_item("Suco", 8.00)
    pedido.remover_item("Suco")
    assert pedido.total() == 25.00


def test_desconto_invalido():
    with pytest.raises(ValueError):
        DescontoPercentual(150)
