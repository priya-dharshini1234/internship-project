import time
import re
from datetime import datetime
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# ================= CONFIG =================
OUTPUT_CSV = "amazon_products.csv"
MAX_PAGES = 3
# ==========================================


# ---------- Selenium Setup ----------
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")

# Real user agent
chrome_options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=chrome_options
)

wait = WebDriverWait(driver, 60)

# ----------- Open Homepage -----------
driver.get("https://www.amazon.in")
print("Amazon Homepage Opened ✅")

time.sleep(5)  # Solve CAPTCHA manually if shown

# ----------- Wait For User Search -----------
print("\n👉 Please type product in Amazon search box and press Enter")
print("👉 After search results appear, scraping will start automatically\n")

# Wait until search results container appears
wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "div.s-main-slot"))
)

print("Search detected ✅ Starting Scraping...\n")

all_data = []

# ============ SCRAPING ============
for page in range(1, MAX_PAGES + 1):

    print(f"Scraping Page {page}...")

    wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.s-main-slot"))
    )

    products = driver.find_elements(
        By.CSS_SELECTOR,
        "div.s-result-item[data-component-type='s-search-result']"
    )

    for product in products:
        try:
            name = product.find_element(By.CSS_SELECTOR, "h2 span").text.strip()
        except:
            continue

        try:
            price = product.find_element(By.CSS_SELECTOR, "span.a-price-whole").text
            price = price.replace(",", "")
        except:
            price = None

        try:
            rating_text = product.find_element(By.CSS_SELECTOR, "span.a-icon-alt").text
            rating = re.search(r"\d+\.?\d*", rating_text).group()
        except:
            rating = None

        try:
            link = product.find_element(By.CSS_SELECTOR, "h2 a").get_attribute("href")
        except:
            link = None

        all_data.append({
            "Scraped At": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Product Name": name,
            "Price": price,
            "Rating": rating,
            "Product URL": link,
            "Page": page
        })

    # ----------- Next Page -----------
    try:
        next_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a.s-pagination-next"))
        )
        driver.execute_script("arguments[0].click();", next_button)
        time.sleep(4)
    except:
        print("No more pages.")
        break


# ----------- Save CSV -----------
df = pd.DataFrame(all_data)
df.drop_duplicates(subset=["Product Name", "Product URL"], inplace=True)
df.to_csv(OUTPUT_CSV, index=False, encoding="utf-8-sig")

print("\nScraping Completed ✅")
print(f"Total Products Scraped: {len(df)}")
driver.quit()