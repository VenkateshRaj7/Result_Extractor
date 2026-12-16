import pandas as pd

import os

import time

import undetected_chromedriver as uc

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC



# 1. File Settings (Exact name of your new Excel file)

file_name = "24 - 28 IT A SEC.xlsx"

df = pd.read_excel(file_name)



# Create a folder to save screenshots if it doesn't exist

if not os.path.exists("Result_Images"):

    os.makedirs("Result_Images")



# 2. Start Undetected Chrome (Bypasses the Bot Detection / Captcha loops)

options = uc.ChromeOptions()

driver = uc.Chrome(options=options)

url = "https://exam.smvec.ac.in/exam_result_ug_pg_apr2026_regular/"



results_summary = []



print("Starting Result Extraction Process...")



# 3. Loop through each student in the Excel file

for index, row in df.iterrows():

    # Read exact columns from your file: "REGISTER NO" and " DATE OF BIRTH" (with the space)

    reg_no = str(row["REGISTER NO"]).strip()

    raw_dob = str(row[" DATE OF BIRTH"]).strip()

    

    # Format the Date of Birth to 'DD/MM/YYYY' for the website

    try:

        clean_dob = raw_dob.replace('.', '/')

        dob = pd.to_datetime(clean_dob, dayfirst=True).strftime('%d/%m/%Y')

    except Exception:

        dob = clean_dob 

        

    driver.get(url)

    time.sleep(2) # Give the page a moment to load

    

    try:

        # Wait until the input boxes are available on the screen

        reg_input = WebDriverWait(driver, 10).until(

            EC.presence_of_element_located((By.ID, "txtRollNo")) 

        )

        dob_input = driver.find_element(By.ID, "txtDoB")       

        

        # Type the Register Number and DOB into the form

        reg_input.clear()

        reg_input.send_keys(reg_no)

        

        dob_input.clear()

        dob_input.send_keys(dob)

        

        print(f"[{reg_no}] Data entered (DOB: {dob}).")

        print(">>> Please type the Captcha and click 'Get Result' manually. Waiting 15 seconds...")

        

        # Wait for 15 seconds so YOU can type the Captcha and submit

        time.sleep(15) 

        

        # Wait 3 seconds for the result page to fully load after clicking submit

        time.sleep(3)

        

        # Save a screenshot of the result page

        image_path = f"Result_Images/{reg_no}.png"

        driver.save_screenshot(image_path)

        

        results_summary.append({"Register Number": reg_no, "Status": "Success", "File": image_path})

        print(f"Success -> Screenshot Saved: {image_path}\n")

        

    except Exception as e:

        print(f"Failed for {reg_no}. Error: Element not found or page took too long.\n")

        results_summary.append({"Register Number": reg_no, "Status": "Failed", "File": "N/A"})



# 4. Close the browser and save a summary report

driver.quit()

pd.DataFrame(results_summary).to_csv("Results_Summary.csv", index=False)

print("Process Complete! All available results have been processed and saved in the 'Result_Images' folder.")
