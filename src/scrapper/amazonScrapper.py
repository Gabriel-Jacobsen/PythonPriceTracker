from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium import webdriver

class AmazonScraper:

    URL = "https://www.amazon.com.br/dp/B0FG7SRV1T"

    def get_price(self) -> float:
        # options = webdriver.ChromeOptions()
        # options.add_argument("--headless=new")

        driver = webdriver.Chrome()
        
        try:
            driver.get(self.URL)

         
            botao = driver.find_elements(
            By.CSS_SELECTOR,
            "button.a-button-text"
            )
            if botao:
                botao[0].click()

            preco = driver.find_element(
                By.CLASS_NAME,
                "a-price-whole"
            ).text + "." + driver.find_element(
                By.CLASS_NAME,
                "a-price-fraction"
            ).text

            return float(preco)
        
        finally:
            driver.quit()