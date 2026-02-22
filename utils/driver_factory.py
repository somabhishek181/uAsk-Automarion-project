from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException
import importlib


def get_driver(headless: bool = False, implicit_wait: int = 5):
    """Create and return a Chrome WebDriver.

    - Uses webdriver-manager to auto-download a matching chromedriver if available.
    - Falls back to a chromedriver on PATH if webdriver-manager is not installed.
    - Raises RuntimeError with actionable guidance when startup fails.
    """
    options = Options()

    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")

    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--remote-allow-origins=*")

    service = None

    # Preferred: webdriver-manager
    if importlib.util.find_spec("webdriver_manager") is not None:
        try:
            from webdriver_manager.chrome import ChromeDriverManager

            service = Service(ChromeDriverManager().install())
        except Exception as exc:
            # If webdriver-manager fails, we'll try fallback below but include the original error
            webdriver_manager_error = exc
            service = None
    else:
        webdriver_manager_error = None

    try:
        if service is not None:
            driver = webdriver.Chrome(service=service, options=options)
        else:
            # Fallback: expect chromedriver on PATH
            driver = webdriver.Chrome(options=options)
    except WebDriverException as exc:
        # Provide actionable guidance
        msg = (
            "Could not start Chrome WebDriver. Make sure Google Chrome is installed and either:\n"
            "  1) install webdriver-manager (pip install webdriver-manager) so a matching chromedriver is downloaded automatically,\n"
            "  or 2) place chromedriver on your PATH (download from https://chromedriver.chromium.org/).\n"
            "Original error: {}"
        ).format(exc)
        # If there was an earlier webdriver-manager-specific error, include it
        if webdriver_manager_error:
            msg += "\nwebdriver-manager error: {}".format(webdriver_manager_error)
        raise RuntimeError(msg) from exc

    driver.implicitly_wait(implicit_wait)
    return driver