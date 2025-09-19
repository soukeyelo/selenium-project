# tests/test_navigation.py
import unittest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestNavigation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Lancer le navigateur Chrome
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()
        cls.driver.get("http://localhost/red_product/login.php")  # URL de login

        # Attendre que les champs nom et mot_de_passe soient présents
        wait = WebDriverWait(cls.driver, 10)
        wait.until(EC.presence_of_element_located((By.ID, "nom"))).send_keys("admin")
        cls.driver.find_element(By.ID, "mot_de_passe").send_keys("123456")

        # Cliquer sur le bouton de connexion
        cls.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    def test_sidebar_links(self):
        driver = self.driver
        wait = WebDriverWait(driver, 10)

        # Attendre que le lien Hotels soit cliquable (ou Tbord selon ton sidebar)
        dashboard_link = wait.until(
            EC.element_to_be_clickable((By.LINK_TEXT, "Dashboard"))  # Modifier si le lien est "Tbord"
        )
        dashboard_link.click()

        # Vérifier que l'URL contient "Tbord.php" ou "hotels.php"
        self.assertIn("Tbord.php", driver.current_url)

    @classmethod
    def tearDownClass(cls):
        # Attendre quelques secondes pour vérification
        time.sleep(3)
        cls.driver.quit()

if __name__ == "__main__":
    unittest.main()
