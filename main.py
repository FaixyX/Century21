import time, json
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException

# --- Chrome options ---
options = uc.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

location = input("Enter a location to search for homes: ").strip()
num_pages = int(input("How many pages do you want to scrape: ").strip())
# Phase 1 – Scrape and save all listing links
driver = uc.Chrome(options=options)
wait = WebDriverWait(driver, 20)

# --- Search ---
driver.get("https://www.century21.com/")
search_box = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@id='homePage-fts-input']")))
search_box.clear()
search_box.send_keys(location)
time.sleep(1)
search_box.send_keys(Keys.RETURN)
print(f"Searching for: {location}")

all_links = []

for page in range(1, num_pages + 1):
    try:
        listings = wait.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//a[contains(@href, '/property/') and not(contains(@href, 'agent'))]")
            )
        )
        page_links = [a.get_attribute("href") for a in listings if a.get_attribute("href")]
        print(f"Page {page}: Found {len(page_links)} listings")
        all_links.extend(page_links)

        if page == num_pages:
            break

        current_url = driver.current_url
        first_link = page_links[0] if page_links else None

        next_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@aria-label='next']")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_button)
        driver.execute_script("arguments[0].click();", next_button)
        print("Moving to next page")

        try:
            wait.until(EC.url_changes(current_url))
        except TimeoutException:
            wait.until(lambda d: d.find_elements(By.XPATH, "//a[contains(@href, '/property/') and not(contains(@href, 'agent'))]")[0]
                       .get_attribute("href") != first_link)

        time.sleep(2)

    except TimeoutException:
        print(f"Timed out loading listings on page {page}.")
        break

print(f"\nTotal links scraped: {len(all_links)}")
driver.quit()

with open("century21_links.json", "w") as f:
    json.dump(all_links, f, indent=2)

print(f"Saved {len(all_links)} links to century21_links.json")

# Phase 2 – Multi-tab fast scraping of saved links

def scrape_property(driver):
    wait = WebDriverWait(driver, 20)

    price = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "h2.property-price strong"))
    ).text.strip()

    specs = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "p.property-specs"))
    ).text.strip()

    try:
        est_payment = driver.find_element(By.CSS_SELECTOR, "div.est-payment h3 strong").text.strip()
    except:
        est_payment = "N/A"

    features = {}
    try:
        feature_items = driver.find_elements(By.CSS_SELECTOR, "#propertyFeaturesTable li")
        for item in feature_items:
            key = item.find_element(By.CSS_SELECTOR, ".cell_1").text.strip()
            value = item.find_element(By.CSS_SELECTOR, ".cell_2").text.strip()
            features[key] = value
    except:
        features = {}

    return {
        "url": driver.current_url,
        "price": price,
        "specs": specs,
        "estimated_payment": est_payment,
        "features": features
    }

# --- Load saved links ---
with open("century21_links.json") as f:
    links_list = json.load(f)

tab_count = 7  

options = uc.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = uc.Chrome(options=options)
results = []

# Open initial blank tabs 
driver.get("about:blank")
for _ in range(tab_count - 1):
    driver.execute_script("window.open('about:blank','_blank');")
tabs = driver.window_handles

url_index = 0

# Preload first URLs 
for handle in tabs:
    if url_index >= len(links_list):
        break
    driver.switch_to.window(handle)
    driver.get(links_list[url_index])
    url_index += 1

# --- Main loop ---
while True:
    for handle in tabs:
        driver.switch_to.window(handle)
        current_url = driver.current_url
        if current_url == "about:blank":
            continue

        try:
            data = scrape_property(driver)
            results.append(data)
            print(f"[{len(results)}/{len(links_list)}] Scraped {current_url}")
        except TimeoutException:
            print(f"Timeout scraping {current_url}")

        if url_index < len(links_list):
            driver.get(links_list[url_index])
            url_index += 1
        else:
            driver.get("about:blank")

        time.sleep(1.5)  # small pause to avoid hammering

    all_blank = True
    for h in tabs:
        driver.switch_to.window(h)
        if driver.current_url != "about:blank":
            all_blank = False
            break
    if all_blank:
        break

with open("century21_data.json", "w") as f:
    json.dump(results, f, indent=2)

print(f"Scraped {len(results)} properties. Data saved to century21_data.json")
driver.quit()
