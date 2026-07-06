from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class LoginPage:

    URL = "https://tichi-app-webapp-stage.web.app/"

    # Landing Page
    SIGN_IN_BUTTON = (By.XPATH, "/html/body/div[1]/nav/div/div/a/button")

    # Login Page
    EMAIL = (By.ID, "email")
    CONTINUE_BUTTON = (By.XPATH, "/html/body/div[1]/div[2]/div/form/button")

    # Password Page
    PASSWORD = (By.ID, "password")      # Replace if needed
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")   # Replace if needed
    EMAIL_REQUIRED_ERROR = (
    By.XPATH,
    "//p[text()='Email is required']"
    )
    INVALID_EMAIL_ERROR = (
    By.XPATH,
    "//p[text()='Please enter a valid email']"
    )
    # Invalid Login Error
    INVALID_LOGIN_ERROR = (
        By.XPATH,
        "//div[contains(@class,'text-red-500') and contains(text(),'Invalid login details')]"
    )
    # Forgot Password
    FORGOT_PASSWORD = (
    By.XPATH,
    "//button[contains(text(),'Forgot Password')]"
    )
    # Forgot Password Page
    SEND_VERIFICATION_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Send Verification']"
    )
    # Password Required Validation
    PASSWORD_REQUIRED_ERROR = (
        By.XPATH,
        "//p[contains(text(),'Password is required')]"
    )
    # ---------------- Sign Up Page ----------------

    SIGN_UP_BUTTON = (
        By.XPATH,
        "//button[normalize-space()='Sign Up']"
    )
    PASSWORD_EYE_ICON = (
    By.XPATH,
     "//input[@id='password']/following-sibling::button")
    
   
    GOOGLE_LOGIN_BUTTON = (
    By.XPATH,
    "//div[@role='button' and .//span[contains(text(),'Google')]]"
    )
    # ---------------- Profile ----------------

    # ---------------- Profile ----------------

    PROFILE_BUTTON = (
        By.XPATH,
        "//button[.//img[@alt='Profile']]"
    )

    # Sign Out in Profile Dropdown
    PROFILE_SIGN_OUT = (
        By.XPATH,
        "//button[contains(@class,'text-red-600') and contains(.,'Sign Out')]"
    )

    # Confirm Sign Out button in popup
    CONFIRM_SIGN_OUT = (
        By.XPATH,
        "//button[contains(@class,'bg-red-600') and contains(.,'Sign Out')]"
    )
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ---------------- Navigation ----------------

    def open(self):
        self.driver.get(self.URL)

    def click_sign_in(self):
        self.wait.until(
            EC.element_to_be_clickable(self.SIGN_IN_BUTTON)
        ).click()

    # ---------------- Email ----------------

    def email_field(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.EMAIL)
        )

    def enter_email(self, email):
        self.email_field().clear()
        self.email_field().send_keys(email)

    # ---------------- Continue ----------------

    def continue_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        )

    def click_continue(self):
        self.continue_button().click()

    # ---------------- Password ----------------

    def password_field(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD)
        )

    def enter_password(self, password):
        self.password_field().clear()
        self.password_field().send_keys(password)

    # ---------------- Login ----------------

    def login_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.LOGIN_BUTTON)
        )

    def click_login(self):
        self.login_button().click()

    # ---------------- Focus Verification ----------------

    def email_has_focus(self):
        return self.driver.switch_to.active_element == self.email_field()

    def password_has_focus(self):
        return self.driver.switch_to.active_element == self.password_field()

    # ---------------- Complete Login ----------------

    def login(self, email, password):

        self.click_sign_in()

        self.enter_email(email)

        self.click_continue()

        self.enter_password(password)

        self.click_login()
    # ---------------- Email Validation ----------------

    def clear_email(self):
        self.email_field().clear()


    def email_required_error(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.EMAIL_REQUIRED_ERROR)
        )
    # ---------------- Browser Validation ----------------

    def email_validation_message(self):
        return self.email_field().get_attribute("validationMessage")

    from selenium.common.exceptions import TimeoutException

    def invalid_email_error(self):
        try:
            return WebDriverWait(self.driver, 3).until(
                EC.visibility_of_element_located(self.INVALID_EMAIL_ERROR)
            ).text
        except TimeoutException:
            return None
    
    def invalid_login_error(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.INVALID_LOGIN_ERROR)
        ).text

    # ---------------- Forgot Password ----------------

    def forgot_password_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.FORGOT_PASSWORD)
        )

    def click_forgot_password(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.FORGOT_PASSWORD)
        )
        button.click()
    
    def send_verification_button(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SEND_VERIFICATION_BUTTON)
        )
    
    def password_required_error(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.PASSWORD_REQUIRED_ERROR)
        ).text
    def sign_up_button(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.SIGN_UP_BUTTON)
        )
    def click_eye_icon(self):
        self.wait.until(
            EC.element_to_be_clickable(self.PASSWORD_EYE_ICON)
        ).click()
    
    def click_continue_with_google(self):

        google_btn = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(self.GOOGLE_LOGIN_BUTTON)
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            google_btn
        )

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.GOOGLE_LOGIN_BUTTON)
        )

        self.driver.execute_script("arguments[0].click();", google_btn)
    
    # ---------------- Profile ----------------
    # ---------------- Logout ----------------

    def click_profile(self):
        self.wait.until(
            EC.element_to_be_clickable(self.PROFILE_BUTTON)
        ).click()


    def click_profile_sign_out(self):
        self.wait.until(
            EC.element_to_be_clickable(self.PROFILE_SIGN_OUT)
        ).click()


    def click_confirm_sign_out(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONFIRM_SIGN_OUT)
        ).click()