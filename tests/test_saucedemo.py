from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

# 1
def test_login(navegador):
    login = LoginPage(navegador)
    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")
    assert login.validar_login()

# 2
def test_login_invalido(navegador):
    login = LoginPage(navegador)
    login.abrir()
    login.fazer_login("errado", "errado")
    assert "epic sadface" in login.validar_erro().lower()

# 3
def test_adicionar_produto(navegador):
    login = LoginPage(navegador)
    inventory = InventoryPage(navegador)

    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")

    inventory.adicionar_produto("add-to-cart-sauce-labs-backpack")
    assert inventory.obter_qtd_carrinho() == "1"

# 4
def test_ir_carrinho(navegador):
    login = LoginPage(navegador)
    inventory = InventoryPage(navegador)
    cart = CartPage(navegador)

    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")

    inventory.adicionar_produto("add-to-cart-sauce-labs-bike-light")
    inventory.abrir_carrinho()

    assert cart.validar_pagina()

# 5
def test_checkout(navegador):
    login = LoginPage(navegador)
    inventory = InventoryPage(navegador)
    cart = CartPage(navegador)

    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")

    inventory.adicionar_produto("add-to-cart-sauce-labs-backpack")
    inventory.abrir_carrinho()

    cart.ir_checkout()
    cart.preencher_checkout()
    cart.continuar()
    cart.finalizar()

    assert cart.validar_sucesso()

# 6
def test_logout(navegador):
    login = LoginPage(navegador)
    inventory = InventoryPage(navegador)

    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")

    inventory.abrir_menu()
    inventory.logout()

    assert "saucedemo" in navegador.current_url

# 7
def test_multiplos_produtos(navegador):
    login = LoginPage(navegador)
    inventory = InventoryPage(navegador)

    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")

    inventory.adicionar_produto("add-to-cart-sauce-labs-backpack")
    inventory.adicionar_produto("add-to-cart-sauce-labs-bike-light")

    assert inventory.obter_qtd_carrinho() == "2"

# 8
def test_remover_produto(navegador):
    login = LoginPage(navegador)
    inventory = InventoryPage(navegador)
    cart = CartPage(navegador)

    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")

    inventory.adicionar_produto("add-to-cart-sauce-labs-backpack")
    inventory.abrir_carrinho()

    cart.remover_produto("remove-sauce-labs-backpack")

    assert "shopping_cart_badge" not in navegador.page_source

# 9
def test_ordenar_produtos(navegador):
    login = LoginPage(navegador)
    inventory = InventoryPage(navegador)

    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")

    inventory.ordenar_por_preco()

    assert "inventory" in navegador.current_url

# 10
def test_voltar_para_home(navegador):
    login = LoginPage(navegador)
    inventory = InventoryPage(navegador)

    login.abrir()
    login.fazer_login("standard_user", "secret_sauce")

    inventory.abrir_carrinho()
    inventory.continuar_compras()

    assert "inventory" in navegador.current_url