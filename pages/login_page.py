from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from conftest import pausa

class LoginPage:
    def __init__(self, navegador):
        self.navegador = navegador
        self.wait = WebDriverWait(navegador, 10)

    def abrir(self):
        self.navegador.get("https://www.saucedemo.com/")
        pausa()

    def fazer_login(self, usuario, senha):
        self.wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(usuario)
        pausa()
        self.navegador.find_element(By.ID, "password").send_keys(senha)
        pausa()
        self.navegador.find_element(By.ID, "login-button").click()
        pausa()

    def validar_login(self):
        self.wait.until(EC.url_contains("inventory"))
        pausa()
        return "inventory" in self.navegador.current_url

    def validar_erro(self):
        erro = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "error-message-container")))
        pausa()
        return erro.text