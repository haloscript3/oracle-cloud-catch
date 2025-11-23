from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time
import datetime

DEBUG_PORT = "127.0.0.1:9222"
CHECK_INTERVAL = 125

print("Connecting to browser...")

chrome_options = Options()
chrome_options.add_experimental_option("debuggerAddress", DEBUG_PORT)

try:
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    print(f"Connected to Chrome successfully.")
except Exception as e:
    print(f"Error connecting to Chrome. Make sure you started Chrome with the remote debugging port.")
    exit()

js_finder = """
    var targets = [
        "button[aria-label='Create']",
        "button[aria-label='Oluştur']",
        "button[data-test-id='create-button']"
    ];
    
    var btn = null;
    
    for (var i = 0; i < targets.length; i++) {
        btn = document.querySelector(targets[i]);
        if (btn) break;
    }
    
    if (!btn) {
        var all = document.querySelectorAll('button');
        for (var i = 0; i < all.length; i++) {
            if (all[i].innerText.includes('Create') || all[i].innerText.includes('Oluştur')) {
                btn = all[i];
                break;
            }
        }
    }
    
    if (btn) {
        btn.scrollIntoView();
        btn.click();
        return true;
    }
    return false;
"""

def deep_search_and_click():
    driver.switch_to.default_content()
    try:
        if driver.execute_script(js_finder):
            return "MAIN_PAGE"
    except:
        pass

    frames = driver.find_elements(By.TAG_NAME, "iframe")
    
    for index, frame in enumerate(frames):
        try:
            driver.switch_to.default_content()
            driver.switch_to.frame(frame)
            
            if driver.execute_script(js_finder):
                return f"IFRAME_{index}"
                
        except Exception:
            continue
            
    return False

print("Bot started. Scanning all frames for Create button...")

while True:
    timestamp = datetime.datetime.now().strftime('%H:%M:%S')
    
    try:
        result = deep_search_and_click()
        
        if result:
            print(f"[{timestamp}] Button clicked at {result}.")
            time.sleep(5)
            if "provisioning" in driver.current_url.lower():
                print("URL changed. Provisioning might have started.")
        else:
            print(f"[{timestamp}] Button not found.")

    except Exception as e:
        print(f"Error: {e}")

    print(f"Waiting for {CHECK_INTERVAL} seconds...")
    time.sleep(CHECK_INTERVAL)