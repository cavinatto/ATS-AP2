from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def test_compra_com_sucesso_no_navegador():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    try:
        driver.get("http://127.0.0.1:8000/")
        driver.find_element(By.ID, "input-produto").send_keys("teclado")
        driver.find_element(By.ID, "input-cartao").send_keys("4111111111111111")
        driver.find_element(By.ID, "input-cupom").send_keys("GEEK20")
        driver.find_element(By.ID, "btn-comprar").click()

        mensagem = WebDriverWait(driver, 10).until(
            EC.text_to_be_present_in_element(
                (By.ID, "mensagem"), "Compra aprovada com sucesso!"
            )
        )
        assert mensagem is True
        assert "R$ 160.00" in driver.find_element(By.ID, "mensagem").text
    finally:
        driver.quit()
