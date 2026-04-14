from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import pausa

class CartPage:
    def __init__(self, navegador):
        self.navegador = navegador
        self.wait = WebDriverWait(navegador, 10)

    def validar_pagina(self):
        self.wait.until(EC.url_contains("cart"))
        pausa()
        return "cart" in self.navegador.current_url

    def remover_produto(self, produto_id):
        self.wait.until(EC.element_to_be_clickable((By.ID, produto_id))).click()
        pausa()

    def ir_checkout(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
        pausa()

    def preencher_checkout(self):
        self.navegador.find_element(By.ID, "first-name").send_keys("Luiza")
        pausa()
        self.navegador.find_element(By.ID, "last-name").send_keys("Teste")
        pausa()
        self.navegador.find_element(By.ID, "postal-code").send_keys("12345")
        pausa()

    def continuar(self):
        self.navegador.find_element(By.ID, "continue").click()
        pausa()

    def finalizar(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()
        pausa()

    def validar_sucesso(self):
        pausa()
        return "thank you" in self.navegador.page_source.lower()