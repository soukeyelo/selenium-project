from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

class LoginTest:
    def __init__(self, driver_path=None):
        # Configuration du navigateur
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        self.driver = webdriver.Chrome(executable_path=driver_path, options=chrome_options) if driver_path else webdriver.Chrome(options=chrome_options)

    def open_login_page(self, url):
        self.driver.get(url)

    def login(self, username, password):
        self.driver.find_element(By.ID, "nom").send_keys(username)
        self.driver.find_element(By.ID, "mot_de_passe").send_keys(password)
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(2)  # Attente pour la redirection

    def check_redirection(self, expected_url_part):
        current_url = self.driver.current_url
        print("URL actuelle :", current_url)
        if expected_url_part in current_url:
            print(f"✅ Connexion réussie et redirection vers {expected_url_part}")
        else:
            print(f"❌ Connexion échouée ou mauvaise redirection, attendu : {expected_url_part}")

    def close(self):
        self.driver.quit()


# --- Exécution du test ---
if __name__ == "__main__":
    login_test = LoginTest()  # ou LoginTest("C:/selenium-drivers/chromedriver.exe") si path custom
    try:
        login_test.open_login_page("http://localhost/red_product/login.php")
        login_test.login("admin", "123456")  # Remplace par ton utilisateur/mot de passe
        login_test.check_redirection("hotels.php")
    finally:
        login_test.close()
