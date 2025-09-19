from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

class DashboardTest:
    def __init__(self, driver_path, url):
        self.url = url
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        service = Service(driver_path)
        self.driver = webdriver.Chrome(service=service, options=chrome_options)

    def open_page(self):
        self.driver.get(self.url)

    def check_welcome_message(self):
        if "Bienvenue sur RED Product" in self.driver.page_source:
            print("✅ Dashboard chargé correctement.")
        else:
            print("❌ Dashboard non chargé ou message introuvable.")

    def close(self):
        self.driver.quit()


# --- Utilisation de la classe ---
if __name__ == "__main__":
    CHROMEDRIVER_PATH = "C:/selenium-drivers/chromedriver.exe"
    DASHBOARD_URL = "http://localhost/red_product/Tbord.php"

    test = DashboardTest(CHROMEDRIVER_PATH, DASHBOARD_URL)
    try:
        test.open_page()
        test.check_welcome_message()
    finally:
        test.close()
