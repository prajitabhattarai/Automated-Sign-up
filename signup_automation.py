from selenium import webdriver 
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from faker import Faker

fake = Faker()

# ChromeDriver location
service = Service("drivers/chromedriver.exe")

# open chrome browser
driver = webdriver.Chrome(service=service)

#open signup website
driver.get("https://authorized-partner.vercel.app/")

#maximize window
driver.maximize_window()

# Wait for 0.5 seconds
time.sleep(0.5)

# Click Join Us Now
driver.find_element(By.XPATH, "//*[contains(text(), 'Join Us Now')]").click()

# Accept Terms and Conditions
checkbox = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.ID, "remember"))
)

if checkbox.get_attribute("aria-checked") == "false":
    checkbox.click()

# Wait for 0.5 seconds
time.sleep(0.5)

# Click Continue
driver.find_element(By.XPATH, "//button[contains(., 'Continue')]").click()


# Generate random first name
first_name = fake.first_name()

# Enter first name in Chrome
first_name_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "firstName"))
)

first_name_field.send_keys(first_name)

# Generate random last name
last_name = fake.last_name()

# Enter last name
last_name_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "lastName"))
)

last_name_field.send_keys(last_name)

# Generate email
email = "prajitabhattarai+test@kcc.edu.np"

# Enter email
email_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "email"))
)

email_field.send_keys(email)

# Generate phone number
phone_number = "98" + str(fake.random_number(digits=8, fix_len=True))


# Enter phone number
phone_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "phoneNumber"))
)

phone_field.send_keys(phone_number)

# Set password
password = "Test@12345"

# Enter password
password_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "password"))
)

password_field.send_keys(password)

# Enter confirm password
confirm_password_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "confirmPassword"))
)

confirm_password_field.send_keys(password)

# Click Next
driver.find_element(By.XPATH, "//button[@type='submit' and contains(., 'Next')]").click()

# Wait for OTP input field
otp_field = WebDriverWait(driver, 60).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "input[autocomplete='one-time-code']"))
)
# Get OTP from user
otp = input("Enter the 6-digit OTP from Gmail: ")

# Enter OTP automatically
otp_field.send_keys(otp)

# Click Verify Code
driver.find_element(By.XPATH, "//button[contains(., 'Verify Code')]").click()

#Generate agency name
agency_name = fake.company()

# Enter Agency Name
agency_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "agency_name"))
)
agency_field.send_keys(agency_name)

#Role
agency_role = "Owner"
# Enter Role in Agency
role_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "role_in_agency"))
)
role_field.send_keys(agency_role)

#Email
# Enter Agency Email
agency_email_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "agency_email"))
)
agency_email_field.send_keys(email)

#Website
agency_website = "www.test.com"

# Enter Agency Website
website_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "agency_website"))
)
website_field.send_keys(agency_website)

#Address
agency_address = "Kathmandu, Nepal"

# Enter Agency Address
address_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "agency_address"))
)
address_field.send_keys(agency_address)

# Click Region of Operation dropdown
region_dropdown = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[@role='combobox']"))
)
region_dropdown.click()

# Select Australia
driver.find_element(By.XPATH, "//span[text()='Australia']").click()

# Click Next to go to Professional Experience
driver.find_element(By.XPATH, "//button[@type='submit' and contains(., 'Next')]").click()

#Professional Experience

# Click Years of Experience dropdown
experience_dropdown = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "_r_85_-form-item"))
)
experience_dropdown.click()

# Select 4 years of experience
driver.find_element(By.XPATH, "//span[text()='4 years']").click()

# Enter Number of Students Recruited Annually
students_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "number_of_students_recruited_annually"))
)
students_field.send_keys("50")

# Enter Focus Area
focus_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "focus_area"))
)
focus_field.send_keys("Undergraduate admissions")

# Enter Success Metrics
success_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "success_metrics"))
)
success_field.send_keys("90")

# Select Career Counseling
career_checkbox = driver.find_element(By.ID, "_r_8b_-form-item")

if career_checkbox.get_attribute("aria-checked") == "false":
    career_checkbox.click()

# Click Next
driver.find_element(By.XPATH, "//button[@type='submit' and contains(., 'Next')]").click()

#Verification

# Enter Business Registration Number
registration_field = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "business_registration_number"))
)
registration_field.send_keys("REG-2026-001")

# Open Preferred Countries dropdown
country_dropdown = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((
        By.XPATH,
        "//button[@role='combobox'][.//span[contains(text(), 'Select Your Preferred Countries')]]"
    ))
)
country_dropdown.click()

# Select Nepal
nepal_option = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((
        By.XPATH,
        "//div[contains(@class, 'cursor-pointer')]/span[text()='Nepal']"
    ))
)
nepal_option.click()

#Preferred institution type
# Select Universities
university_checkbox = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((
        By.XPATH,
        "//label[normalize-space()='Universities']/preceding-sibling::button[@role='checkbox']"
    ))
)

if university_checkbox.get_attribute("aria-checked") == "false":
    university_checkbox.click()

# Upload Business Documents
upload_fields = driver.find_elements(By.XPATH, "//input[@type='file']")

upload_fields[0].send_keys(
   r"C:\Users\niraj\OneDrive\Desktop\Automated Signup (Vrit)\sample_document.pdf"
)

upload_fields[1].send_keys(
    r"C:\Users\niraj\OneDrive\Desktop\Automated Signup (Vrit)\Educational_certificate.pdf"
)


# Click Submit
submit_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//button[@type='submit' and contains(., 'Submit')]"))
)
submit_button.click()

# Keep browser open
input("Press Enter to close browser ....")

#Close browser
driver.quit()