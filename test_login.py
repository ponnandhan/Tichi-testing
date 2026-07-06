from pages.login_page import LoginPage
import time
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class TestLogin:

    # -------------------------------------------------
    # TC_LOGIN_001
    # -------------------------------------------------

    def test_TC_LOGIN_001_verify_login_page_ui(self, driver):

        login = LoginPage(driver)

        login.open()

        login.click_sign_in()

        # Verify Email Field
        assert login.email_field().is_displayed()

        # Verify Continue Button
        assert login.continue_button().is_displayed()

        # Verify Placeholder
        assert login.email_field().get_attribute(
            "placeholder"
        ) == "Enter your email address"

    # -------------------------------------------------
    # TC_LOGIN_002
    # -------------------------------------------------

    def test_TC_LOGIN_002_verify_input_fields_clickable(self, driver):

        login = LoginPage(driver)

        login.open()

        login.click_sign_in()

        # Email Field
        login.email_field().click()

        assert login.email_has_focus()

        # Enter Email
        login.enter_email("717823i235@kce.ac.in")

        login.click_continue()

        # Password Field
        login.password_field().click()

        assert login.password_has_focus()
    
        # -------------------------------------------------
    # TC_LOGIN_003
    # Verify successful login with valid credentials
    # -------------------------------------------------

    def test_TC_LOGIN_003_valid_login(self, driver):


        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        login.enter_email("717823i235@kce.ac.in")
        login.click_continue()

        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait until redirected to Home page
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        print("Current URL:", driver.current_url)

        assert "/home" in driver.current_url.lower()
        time.sleep(10)
    # -------------------------------------------------
    # TC_LOGIN_004
    # Verify blank Email validation
    # -------------------------------------------------

    def test_TC_LOGIN_004_blank_email(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Leave Email field blank
        login.clear_email()

        # Click Continue
        login.click_continue()

        # Get error message
        error_message = login.email_required_error().text

        # Print error message
        print(f"\nValidation Message: {error_message}")

        # Verify
        assert error_message == "Email is required"
    # -------------------------------------------------
    # TC_LOGIN_005
    # Verify invalid email formats
    # -------------------------------------------------

    def test_TC_LOGIN_005_invalid_email(self, driver):

        invalid_emails = [
        "ponnandhan2006.com",      # Browser validation
        "@gmail.com",              # Browser validation
        "ponnandhan@",             # Browser validation
        "ponnandhan@gmail",        # Custom validation
        "ponnandhan@@gmail.com",   # Browser validation
        "ponnandhan@gmail.",       # Custom validation
        
    ]

        for email in invalid_emails:

            login = LoginPage(driver)

            login.open()
            login.click_sign_in()

            login.enter_email(email)
            login.click_continue()

            # Browser validation
            browser_message = login.email_validation_message()

            # Custom validation
            custom_message = login.invalid_email_error()

            print("\n--------------------------------------")
            print("Testing Email :", email)

            if browser_message:
                print("Browser Validation :", browser_message)
                assert browser_message != ""

            elif custom_message:
                print("Application Validation :", custom_message)
                assert custom_message == "Please enter a valid email"

            else:
                assert False, f"No validation message displayed for '{email}'"
    
    # -------------------------------------------------
    # TC_LOGIN_006
    # Verify login with incorrect password
    # -------------------------------------------------

    def test_TC_LOGIN_006_invalid_password(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Enter valid email
        login.enter_email("717823i235@kce.ac.in")
        login.click_continue()

        # Enter incorrect password
        login.enter_password("Nandhu!@#$1234")

        # Click Login
        login.click_login()

        # Get error message
        error = login.invalid_login_error()

        print("\nInvalid Login Error :", error)

        # Verify error message
        assert error == "Invalid login details"
    
    # -------------------------------------------------
    # TC_LOGIN_007
    # Verify Forgot Password navigation
    # -------------------------------------------------

    def test_TC_LOGIN_007_forgot_password_navigation(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Enter valid email to reach password page
        login.enter_email("717823i235@kce.ac.in")
        login.click_continue()

        # Click Forgot Password
        login.click_forgot_password()

        # Verify Forgot Password page is displayed
        assert login.send_verification_button().is_displayed()

        print("\nSuccessfully navigated to Forgot Password page.")

    # -------------------------------------------------
    # TC_LOGIN_008
    # Verify blank password validation
    # -------------------------------------------------

    def test_TC_LOGIN_008_blank_password(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Enter valid email
        login.enter_email("717823i235@kce.ac.in")

        # Go to password page
        login.click_continue()

        # Leave password blank
        login.click_login()

        # Capture validation message
        error = login.password_required_error()

        print("\nPassword Validation :", error)

        # Verify validation message
        assert error == "Password is required"
    # -------------------------------------------------
    # TC_LOGIN_009
    # Verify unregistered email redirects to Sign Up page
    # -------------------------------------------------

    def test_TC_LOGIN_009_unregistered_email(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Enter an unregistered email
        login.enter_email("newuser123456@gmail.com")

        # Click Continue
        login.click_continue()

        # Verify Sign Up page is displayed
        assert login.sign_up_button().is_displayed()

        print("\nSuccessfully redirected to Sign Up page.")
    
    # -------------------------------------------------
    # TC_LOGIN_010
    # Verify leading spaces in email are trimmed
    # -------------------------------------------------

    def test_TC_LOGIN_010_email_with_leading_spaces(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Email with leading spaces
        email = "   717823i235@kce.ac.in"

        login.enter_email(email)

        # Verify spaces are trimmed
        entered_email = login.email_field().get_attribute("value")

        print("\nEntered Email :", repr(email))
        print("Stored Email  :", repr(entered_email))

        assert entered_email == "717823i235@kce.ac.in"

        # Continue to password page
        login.click_continue()

        # Verify Password field is displayed
        assert login.password_field().is_displayed()

        print("Leading spaces were trimmed successfully.")
    
    # -------------------------------------------------
    # TC_LOGIN_011
    # Verify trailing spaces are trimmed
    # -------------------------------------------------

    def test_TC_LOGIN_011_trailing_spaces_email(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        email = "717823i235@kce.ac.in   "   # Trailing spaces

        login.enter_email(email)

        # Verify spaces are trimmed automatically
        entered_email = login.email_field().get_attribute("value")

        print("\nOriginal Email :", repr(email))
        print("Entered Email  :", repr(entered_email))

        assert entered_email == "717823i235@kce.ac.in"

        # Continue should work
        login.click_continue()

        # Password page should appear
        assert login.password_field().is_displayed()
    # -------------------------------------------------
    # TC_LOGIN_012
    # Verify login works with uppercase email (should be normalized)
    # -------------------------------------------------

    def test_TC_LOGIN_012_uppercase_email_login(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Uppercase email input
        email = "717823I235@KCE.AC.IN"

        login.enter_email(email)
        login.click_continue()

        # Enter password
        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait for successful login (adjust based on your app route)
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        # Debug output
        print("\nCurrent URL:", driver.current_url)

        # Assertion: login should succeed
        assert "/home" in driver.current_url.lower()
    
    # -------------------------------------------------
    # TC_LOGIN_013
    # Verify password is masked while typing
    # -------------------------------------------------

    def test_TC_LOGIN_013_password_masking(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Enter valid email
        login.enter_email("717823i235@kce.ac.in")
        login.click_continue()

        # Enter password
        login.enter_password("Nandhu!@#$1")

        # Get password field type attribute
        password_type = login.password_field().get_attribute("type")

        print("\nPassword field type:", password_type)

        # Assertion: password should be masked
        assert password_type == "password"

    #testcase14
    def test_TC_LOGIN_014_show_hide_password_toggle(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        login.enter_email("717823i235@kce.ac.in")
        login.click_continue()

        login.enter_password("Nandhu!@#$1")

        # Default hidden
        assert login.password_field().get_attribute("type") == "password"

        # Show password
        login.click_eye_icon()
        assert login.password_field().get_attribute("type") == "text"

        # Hide password again
        login.click_eye_icon()
        assert login.password_field().get_attribute("type") == "password"
    
    # -------------------------------------------------
    # TC_LOGIN_016
    # Verify navigation to password page after entering valid email
    # -------------------------------------------------

    def test_TC_LOGIN_016_navigate_to_password_page(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Enter valid email
        login.enter_email("717823i235@kce.ac.in")

        # Click Continue
        login.click_continue()

        # Verify password field is displayed (password page loaded)
        assert login.password_field().is_displayed()

        print("\nSuccessfully navigated to password entry page.")
    # -------------------------------------------------
    # TC_LOGIN_017
    # Verify Google login functionality
    # -------------------------------------------------

    def test_TC_LOGIN_017_google_login(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        parent_window = driver.current_window_handle

        # STEP 1: Click Google login
        login.click_continue_with_google()

        # STEP 2: Switch to Google window
        WebDriverWait(driver, 10).until(
            lambda d: len(d.window_handles) > 1
        )

        for handle in driver.window_handles:
            if handle != parent_window:
                driver.switch_to.window(handle)
                break

        # STEP 3: Enter Google email
        google_email = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((By.ID, "identifierId"))
        )
        google_email.send_keys("yourtestemail@gmail.com")

        driver.find_element(By.ID, "identifierNext").click()

        # STEP 4: Enter password
        google_password = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located((By.NAME, "Passwd"))
        )
        google_password.send_keys("yourpassword")

        driver.find_element(By.ID, "passwordNext").click()

        # STEP 5: Switch back to app
        WebDriverWait(driver, 20).until(
            lambda d: len(d.window_handles) == 1
        )

        driver.switch_to.window(parent_window)

        # STEP 6: Verify login success in app
        home_element = WebDriverWait(driver, 30).until(
            EC.visibility_of_element_located(
                (By.XPATH, "//div[contains(text(),'Home') or contains(text(),'Dashboard')]")
            )
        )

        assert home_element.is_displayed()

        print("\nGoogle login successful")
    def test_TC_LOGIN_018_email_with_special_characters(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Email with valid special characters
        email = "ponnandhan..2006+@gmail.com"

        login.enter_email(email)
        login.click_continue()

        # If email is valid, it should proceed to password page
        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait for successful login
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        # Debug output
        print("\nCurrent URL:", driver.current_url)

        # Assertion: login should succeed
        assert "/home" in driver.current_url.lower()

        print("Email with special characters login successful")
    
    def test_TC_LOGIN_019_paste_email_login(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Simulate copied email (paste action)
        email = "717823i235@kce.ac.in"

        email_field = login.email_field()

        # Clear first (safe practice)
        email_field.clear()

        # Paste email using send_keys (Selenium simulates paste behavior)
        email_field.send_keys(email)

        # Continue login process
        login.click_continue()

        # Enter password
        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait for successful login
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        # Debug output
        print("\nCurrent URL:", driver.current_url)

        # Assertion
        assert "/home" in driver.current_url.lower()

        print("Paste email login successful")
    
    

    def test_TC_LOGIN_020_enter_key_triggers_continue(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Enter valid email
        email_field = login.email_field()
        email_field.clear()
        email_field.send_keys("717823i235@kce.ac.in")

        # Press ENTER instead of clicking Continue
        email_field.send_keys(Keys.ENTER)

        # Verify navigation to password page
        login.password_field().is_displayed()

        # Enter password
        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait for successful login
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        # Debug output
        print("\nCurrent URL:", driver.current_url)

        # Assertion
        assert "/home" in driver.current_url.lower()

        print("Enter key successfully triggered Continue action and login passed")
    # -------------------------------------------------
    # TC_LOGIN_021
    # Verify user session remains active after page refresh
    # -------------------------------------------------

    def test_TC_LOGIN_021_refresh_after_login(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Enter valid email
        login.enter_email("717823i235@kce.ac.in")
        login.click_continue()

        # Enter valid password
        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait until login is successful
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        # Refresh the browser (F5 equivalent)
        driver.refresh()

        # Wait for the page to reload
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        # Print current URL
        print("\nCurrent URL after refresh:", driver.current_url)

        # Verify user is still logged in
        assert "/home" in driver.current_url.lower()

        print("User session remained active after page refresh.")

    # -------------------------------------------------
    # TC_LOGIN_022
    # Verify successful logout
    # -------------------------------------------------

    def test_TC_LOGIN_022_logout(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Login
        login.enter_email("ponnandhan2006@gmail.com")
        login.click_continue()

        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait for successful login
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        # Open profile menu
        login.click_profile()

        # Click Sign Out
        login.click_sign_out()

        # Verify redirected to Login page
        WebDriverWait(driver, 30).until(
            EC.visibility_of_element_located(login.EMAIL)
        )

        assert login.email_field().is_displayed()

        print("Logout successful. User redirected to Login page.")

    # -------------------------------------------------
    # TC_LOGIN_022
    # Verify successful logout
    # -------------------------------------------------

    def test_TC_LOGIN_022_logout(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Login
        login.enter_email("717823i235@kce.ac.in")
        login.click_continue()

        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait until Home page loads
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        # Open Profile menu
        login.click_profile()

        # Click Sign Out from dropdown
        login.click_profile_sign_out()

        # Click Sign Out on confirmation popup
        login.click_confirm_sign_out()

        # Verify redirected to Login page
        WebDriverWait(driver, 30).until(
            EC.visibility_of(login.email_field())
        )

        print("\nCurrent URL:", driver.current_url)

        # Verify Email field is displayed
        assert login.email_field().is_displayed()

        print("Logout successful.")

    # -------------------------------------------------
    # TC_LOGIN_023
    # Verify session timeout after inactivity
    # -------------------------------------------------

    def test_TC_LOGIN_023_session_timeout(self, driver):

        login = LoginPage(driver)

        login.open()
        login.click_sign_in()

        # Login
        login.enter_email("717823i235@kce.ac.in")
        login.click_continue()

        login.enter_password("Nandhu!@#$1")
        login.click_login()

        # Wait for successful login
        WebDriverWait(driver, 30).until(
            EC.url_contains("/home")
        )

        print("Login successful. Waiting for session timeout...")

        # Wait for the configured session timeout
        # Replace 300 with your application's timeout (in seconds)
        time.sleep(100)

        # Perform an action after timeout
        driver.refresh()

        # Verify user is redirected to Login page
        WebDriverWait(driver, 30).until(
            EC.visibility_of(login.email_field())
        )

        assert login.email_field().is_displayed()

        print("Session expired successfully. User redirected to Login page.")

    # -------------------------------------------------
    # TC_LOGIN_024
    # Verify multiple concurrent login sessions
    # -------------------------------------------------

    def test_TC_LOGIN_024_multiple_browser_login(self):

        driver1 = webdriver.Chrome()
        driver2 = webdriver.Chrome()

        driver1.maximize_window()
        driver2.maximize_window()

        try:
            # ---------- Browser A ----------
            login1 = LoginPage(driver1)

            login1.open()
            login1.click_sign_in()

            login1.enter_email("717823i235@kce.ac.in")
            login1.click_continue()

            login1.enter_password("Nandhu!@#$1")
            login1.click_login()

            WebDriverWait(driver1, 30).until(
                EC.url_contains("/home")
            )

            print("Browser A Login Successful")

            # ---------- Browser B ----------
            login2 = LoginPage(driver2)

            login2.open()
            login2.click_sign_in()

            login2.enter_email("717823i235@kce.ac.in")
            login2.click_continue()

            login2.enter_password("Nandhu!@#$1")
            login2.click_login()

            WebDriverWait(driver2, 30).until(
                EC.url_contains("/home")
            )

            print("Browser B Login Successful")

            # Verify Browser A is still logged in
            assert "/home" in driver1.current_url.lower()

            # Verify Browser B is logged in
            assert "/home" in driver2.current_url.lower()

            print("Concurrent login successful in both browsers.")

        finally:
            driver1.quit()
            driver2.quit()