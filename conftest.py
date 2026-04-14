import pytest
import time
from selenium import webdriver

# 🔥 controle de velocidade
SLOW = True

def pausa():
    if SLOW:
        time.sleep(1)

@pytest.fixture
def navegador():
    options = webdriver.ChromeOptions()

    options.add_argument("--disable-notifications")
    options.add_argument("--disable-features=PasswordLeakDetection")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    yield driver
    driver.quit()