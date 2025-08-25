import unittest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select


class SaucedemoLoginTest(unittest.TestCase):

    def pause(self, seconds=1):
        """Delay helper untuk presentasi."""
        time.sleep(seconds)

    def setUp_browser(self, browser_choice):
        """Initialize browser based on choice."""
        if browser_choice == "chrome":
            options = ChromeOptions()
            # options.add_argument("--headless")  # hapus komentar kalau mau headless
            self.browser = webdriver.Chrome(options=options)

        elif browser_choice == "firefox":
            options = FirefoxOptions()
            # options.add_argument("--headless")  # hapus komentar kalau mau headless
            self.browser = webdriver.Firefox(options=options)

        else:
            raise ValueError("Browser tidak dikenali")

        self.browser.maximize_window()
        self.browser.implicitly_wait(10)
        self.browser.get("https://www.saucedemo.com")
        self.assertIn("Swag Labs", self.browser.title)
        self.wait = WebDriverWait(self.browser, 20)
        self.pause(1)

    def run_in_browsers(self, test_func):
        """Run given test scenario in multiple browsers."""
        for browser_choice in ["chrome", "firefox"]:
            with self.subTest(browser=browser_choice):
                self.setUp_browser(browser_choice)
                test_func()
                self.pause(1)
                self.browser.quit()

    def _login(self, username="standard_user", password="secret_sauce"):
        """Helper method to perform login with given credentials."""
        self.wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys(username)
        self.pause(1)
        self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="password"]'))).send_keys(password)
        self.pause(1)
        self.wait.until(EC.element_to_be_clickable((By.ID, "login-button"))).click()
        self.pause(2)

    # ---------------------- TEST CASES ----------------------

    def test_01_success_login(self):
        """Test successful login redirects to inventory page."""
        def scenario():
            self._login()
            self.wait.until(EC.url_contains("/inventory.html"))
            self.assertIn("/inventory.html", self.browser.current_url)
            self.pause(2)
        self.run_in_browsers(scenario)

    def test_02_add_to_cart(self):
        """Test adding an item to cart and navigating to cart page."""
        def scenario():
            self._login()
            self.wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
            self.pause(1)
            self.wait.until(EC.element_to_be_clickable((By.ID, "shopping_cart_container"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/cart.html"))
            self.assertIn("/cart.html", self.browser.current_url)
            self.pause(2)
        self.run_in_browsers(scenario)

    def test_03_checkout(self):
        """Test complete checkout process."""
        def scenario():
            self._login()
            self.wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
            self.pause(1)
            self.wait.until(EC.element_to_be_clickable((By.ID, "shopping_cart_container"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/cart.html"))
            self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/checkout-step-one.html"))
            self.wait.until(EC.presence_of_element_located((By.ID, "first-name"))).send_keys("Akbar Jamal")
            self.pause(1)
            self.browser.find_element(By.ID, "last-name").send_keys("El Afif")
            self.pause(1)
            self.browser.find_element(By.ID, "postal-code").send_keys("123456")
            self.pause(1)
            self.wait.until(EC.element_to_be_clickable((By.ID, "continue"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/checkout-step-two.html"))
            self.wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()
            self.pause(2)
            self.wait.until(EC.url_contains("/checkout-complete.html"))
            self.assertIn("/checkout-complete.html", self.browser.current_url)
            self.pause(2)
        self.run_in_browsers(scenario)

    def test_04_multi_add_cart(self):
        """Test adding multiple items to cart and completing checkout."""
        def scenario():
            self._login()
            items = [
                "add-to-cart-sauce-labs-backpack",
                "add-to-cart-sauce-labs-bike-light",
                "add-to-cart-sauce-labs-bolt-t-shirt",
                "add-to-cart-sauce-labs-fleece-jacket",
                "add-to-cart-sauce-labs-onesie",
                "add-to-cart-test.allthethings()-t-shirt-(red)"
            ]
            for item in items:
                self.wait.until(EC.element_to_be_clickable((By.ID, item))).click()
                self.pause(0.5)
            self.wait.until(EC.element_to_be_clickable((By.ID, "shopping_cart_container"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/cart.html"))
            self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/checkout-step-one.html"))
            self.wait.until(EC.presence_of_element_located((By.ID, "first-name"))).send_keys("Akbar Jamal")
            self.pause(1)
            self.browser.find_element(By.ID, "last-name").send_keys("El Afif")
            self.pause(1)
            self.browser.find_element(By.ID, "postal-code").send_keys("123456")
            self.pause(1)
            self.wait.until(EC.element_to_be_clickable((By.ID, "continue"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/checkout-step-two.html"))
            self.wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()
            self.pause(2)
            self.wait.until(EC.url_contains("/checkout-complete.html"))
            self.assertIn("/checkout-complete.html", self.browser.current_url)
            self.pause(2)
        self.run_in_browsers(scenario)

    def test_05_continue_shopping(self):
        """Test adding items, continuing shopping, and completing checkout."""
        def scenario():
            self._login()
            initial_items = [
                "add-to-cart-sauce-labs-backpack",
                "add-to-cart-sauce-labs-bike-light",
                "add-to-cart-sauce-labs-bolt-t-shirt"
            ]
            for item in initial_items:
                self.wait.until(EC.element_to_be_clickable((By.ID, item))).click()
                self.pause(0.5)
            self.wait.until(EC.element_to_be_clickable((By.ID, "shopping_cart_container"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/cart.html"))
            self.wait.until(EC.element_to_be_clickable((By.ID, "continue-shopping"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/inventory.html"))
            additional_items = [
                "add-to-cart-sauce-labs-fleece-jacket",
                "add-to-cart-sauce-labs-onesie",
                "add-to-cart-test.allthethings()-t-shirt-(red)"
            ]
            for item in additional_items:
                self.wait.until(EC.element_to_be_clickable((By.ID, item))).click()
                self.pause(0.5)
            self.wait.until(EC.element_to_be_clickable((By.ID, "shopping_cart_container"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/cart.html"))
            self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/checkout-step-one.html"))
            self.wait.until(EC.presence_of_element_located((By.ID, "first-name"))).send_keys("Akbar Jamal")
            self.pause(1)
            self.browser.find_element(By.ID, "last-name").send_keys("El Afif")
            self.pause(1)
            self.browser.find_element(By.ID, "postal-code").send_keys("123456")
            self.pause(1)
            self.wait.until(EC.element_to_be_clickable((By.ID, "continue"))).click()
            self.pause(1)
            self.wait.until(EC.url_contains("/checkout-step-two.html"))
            self.wait.until(EC.element_to_be_clickable((By.ID, "finish"))).click()
            self.pause(2)
            self.wait.until(EC.url_contains("/checkout-complete.html"))
            self.assertIn("/checkout-complete.html", self.browser.current_url)
            self.pause(2)
        self.run_in_browsers(scenario)

    def test_06_sort_product_by_name(self):
        """Test sorting products by different criteria."""
        def scenario():
            self._login()
            sort_options = [
                ("az", "Name (A to Z)"),
                ("za", "Name (Z to A)"),
                ("lohi", "Price (low to high)"),
                ("hilo", "Price (high to low)")
            ]
            for value, description in sort_options:
                select_element = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="product-sort-container"]'))
                )
                Select(select_element).select_by_value(value)
                print(f"Sorting by: {description}")
                self.pause(1.5)
        self.run_in_browsers(scenario)

    def test_07_failed_login(self):
        """Negative case: Login dengan password salah."""
        def scenario():
            try:
                self._login(username="standard_user", password="wrong_password")
                error_message = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="error"]'))
                ).text
                self.assertIn("Username and password do not match", error_message)
                self.pause(2)
            except Exception as e:
                self.fail(f"Test gagal karena exception: {e}")
        self.run_in_browsers(scenario)

    def test_08_checkout_with_empty_form(self):
        """Negative case: Checkout tanpa isi form."""
        def scenario():
            try:
                self._login()
                self.wait.until(EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))).click()
                self.pause(1)
                self.wait.until(EC.element_to_be_clickable((By.ID, "shopping_cart_container"))).click()
                self.pause(1)
                self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
                self.pause(1)
                self.wait.until(EC.url_contains("/checkout-step-one.html"))
                self.wait.until(EC.element_to_be_clickable((By.ID, "continue"))).click()
                self.pause(1)
                error_message = self.wait.until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, '[data-test="error"]'))
                ).text
                self.assertIn("Error: First Name is required", error_message)
                self.pause(2)
            except Exception as e:
                self.fail(f"Test gagal karena exception: {e}")
        self.run_in_browsers(scenario)


if __name__ == "__main__":
    unittest.main(verbosity=2)
