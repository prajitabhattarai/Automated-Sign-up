# Signup Automation

## About the Project

This project was created as part of an automation testing assignment. It uses Python and Selenium to automate the signup process on the Authorized Partner website.

The script automatically fills in the registration details, selects options, uploads sample documents, and moves through the signup steps.

## Tools Used

- Python
- Selenium WebDriver
- Faker (for generating sample data)
- Google Chrome and ChromeDriver

## Project Structure

```text
Automated Signup (Vrit)/
│
├── signup_automation.py
├── requirements.txt
├── README.md
├── test_report.pdf
├── sample_document.pdf
├── Educational_certificate.pdf
│
└── drivers/
    └── chromedriver.exe
```

## Requirements

Before running the project, make sure you have:

- Python installed
- Google Chrome installed
- Required packages installed

## How to Run

**1. Clone the repository**

```bash
git clone https://github.com/prajitabhattarai/Automated-Sign-up.git
```

**2. Open the project folder**

```bash
cd "Automated Signup (Vrit)"
```

**3. Install the required packages**

```bash
pip install -r requirements.txt
```

**4. Run the script**

```bash
python signup_automation.py
```

## What the Script Does

The script goes through the signup process step by step:

1. Opens the website.
2. Clicks on Join Us Now.
3. Accepts the terms and conditions.
4. Fills in the account details.
5. Waits for OTP verification.
6. Enters the agency details.
7. Fills in professional experience.
8. Completes the verification and preferences section.
9. Uploads the sample documents.
10. Submits the form.

## OTP Verification

OTP verification is done manually. When the script reaches this step, it asks for the six-digit code sent to the registered email. The user enters the code in the terminal, and the script continues.

## Test Data

Faker is used to generate sample details for the signup form. Two sample PDF documents are also included for testing file uploads.

Please use authorized test accounts and sample information when running the script.

## Notes

- Make sure ChromeDriver is compatible with your Chrome version.
- An internet connection is required.
- Enter the OTP when prompted in the terminal.

## What I Learned

While working on this project, I learned how to use Selenium to interact with website elements and automate a multi-step signup form. I also got practical experience with dropdowns, checkboxes, file uploads, and OTP verification.
