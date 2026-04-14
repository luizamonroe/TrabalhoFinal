from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from conftest import pausa

class InventoryPage:
    def __init__(self, navegador):
        self.navegador = navegador
        self.wait = WebDriverWait(navegador, 10)

    def adicionar_produto(self, produto_id):
        self.wait.until(EC.element_to_be_clickable((By.ID, produto_id))).click()
        pausa()

    def abrir_carrinho(self):
        self.navegador.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        pausa()

    def obter_qtd_carrinho(self):
        badge = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "shopping_cart_badge")))
        pausa()
        return badge.text

    def abrir_menu(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn"))).click()
        pausa()

    def logout(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link"))).click()
        pausa()

    def ordenar_por_preco(self):
        select = Select(self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "product_sort_container"))
        ))
        select.select_by_visible_text("Price (low to high)")
        pausa()

    def continuar_compras(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "continue-shopping"))).click()
        pausa()