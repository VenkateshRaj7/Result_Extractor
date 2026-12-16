# SMVEC Exam Result Extractor

A semi-automated Python script using Selenium (`undetected-chromedriver`) and Pandas to extract student exam result screenshots in bulk from the SMVEC result portal.

## Features
- Reads student Register Numbers and Dates of Birth directly from an Excel (`.xlsx`) file.
- Automatically converts date formats to `DD/MM/YYYY`.
- Uses `undetected-chromedriver` to bypass bot detection and avoid Captcha refresh loops.
- Semi-automated workflow: auto-fills form data, waits 15 seconds for manual Captcha entry (for 100% accuracy), and saves result screenshots automatically.
- Generates a `Results_Summary.csv` log tracking Success/Failed status for each student.

## Tech Stack
- **Python 3**
- **Selenium** & **undetected-chromedriver**
- **Pandas** & **openpyxl**

## Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/VenkateshRaj7/Result_Extractor.git](https://github.com/VenkateshRaj7/Result_Extractor.git)
   cd Result_Extractor
