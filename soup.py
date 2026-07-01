import requests
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium_stealth import stealth
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


def simple_soup(url):   
    
    headers = {
    #'authority': 'www.researchgate.net',
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-encoding': 'gzip, deflate, br, zstd',
    'accept-language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7',
    'cache-control': 'max-age=0',
    #'Cookie': '_gid=GA1.2.1767657379.1711608419; did=XzrlKsG0jMuvSwvtUrz1HVgwHWX5q0L1umTT8sJ3Zq6jtwDgMODN09NJ0DlMtANY; ptc=RG1.9062544823423968620.1711608419; rg_hfp=true; didomi_token=eyJ1c2VyX2lkIjoiMThlODNjZmQtMzM2NS02NTBiLTkzYmItZjE1MmYwYzkxNjIxIiwiY3JlYXRlZCI6IjIwMjQtMDMtMjhUMDY6NDY6NTkuMTI2WiIsInVwZGF0ZWQiOiIyMDI0LTAzLTI4VDA5OjU4OjU5LjgzNFoiLCJ2ZXJzaW9uIjoyLCJwdXJwb3NlcyI6eyJkaXNhYmxlZCI6WyJnZW9sb2NhdGlvbl9kYXRhIiwiZGV2aWNlX2NoYXJhY3RlcmlzdGljcyJdfSwidmVuZG9ycyI6eyJkaXNhYmxlZCI6WyJ0d2l0dGVyIiwiZ29vZ2xlIiwiYzpsaW5rZWRpbi1tYXJrZXRpbmctc29sdXRpb25zIiwiYzpkaWRvbWkiLCJjOm93bmVyaXEiLCJjOm9tbml0dXJlLWFkb2JlLWFuYWx5dGljcyIsImM6dGVjaG5vcmF0aS1tZWRpYSIsImM6aW50ZXJjb20iLCJjOmludGVudC1pcSIsImM6aXByb20iLCJjOmxpbmtlZGluIiwiYzphbWF6b25hZHYtemNYRkxCNlgiLCJjOm1lZGlhbmV0LWNVd2FLRTZ6IiwiYzppbmRleGV4Y2gtTlpDUU02OFAiLCJjOnplb3RhcGdtYi1kN2J3bXRqdyIsImM6dHJpcGxlbGlmLWRkSkgzNHJZIiwiYzpydGJob3VzZS1iOGNkSDh0TSIsImM6bWRwcmltaXMtZWFOMjlXY1AiLCJjOmxvb3BtZWxpLVRkYVl0QlBxIiwiYzptYWduaXRlaW4tOXdUWUxxUkQiLCJjOmJpZHN3aXRjaC1kNjdFdzdXOSIsImM6b3JhY2xlYWR2LXFIZURKbUFMIiwiYzpnb29nbGVhbmEtNFRYbkppZ1IiLCJjOmxvdGFtZXNvbC1ESGk3TFJqTSIsImM6bmV4dG1pbGxlLUdKcmZYOFVjIiwiYzpucmljaHRlYy1xVVZRMlJRcSIsImM6YnJpdGVwb29sLUJXVnlXR3lVIiwiYzp0YXBhZGluYy1xcWNrVTdQVyIsImM6aWQ1dGVjaG4tek5NSjRkd2YiLCJjOm1pY3Jvc29mdCIsImM6cGVybXV0aXZlLUo3aWhyZU1rIiwiYzpwb3N0aG9nLUJqSnhGZEY5Il19LCJ2ZW5kb3JzX2xpIjp7ImRpc2FibGVkIjpbImdvb2dsZSJdfSwiYWMiOiJBQUFBLkFBQUEifQ==; euconsent-v2-didomi=CP8Lv4AP8Lv4AAHABBENAtEgAAAAAAAAAAYgAAAAAAAA.YAAAAAAAAAAA; isInstIp=false; hasPdpNext=false; sid=ndu8svzs51aBgo9ohOhgdP2RwbGTkghjASbgzQXoGdSmcRnrWwt59x9n3NM2skW1iemwL878wuJ3LOphl0uwL1K1X4oz0OQ085tqjYmzRjRJOWKKYxy0bfdYJyfDYc3j; cf_clearance=dLWt56h7T2O91tkVRYdEtvCjWHwwSl6OHVgLv625lBk-1711636300-1.0.1.1-K4Tbe84NjApkbBkHckIMP90sjP.rp9FRTL62OADODUSzqDR_hiTLkWqN3xQxLEoV_QnZiJX373aCnqh4FZrW6Q; __cf_bm=YQEpTrkNmpxNvm1gxcrj8FcqVx8JCm4xc0zq_lJUf9A-1711636378-1.0.1.1-gFGJ3AO4IMcMJAL6RJKnbzeTO107XcLOb9FBqB4zJya2awX4gwhiyVYhDbdd.dRb07VveTM.geGd.mlEY0m6RQ; _cfuvid=xDLpeL93whF4uwOSv1gwgCjE6iBchmj7R341D20b2CE-1711636378641-0.0.1.1-604800000; _ga_4P31SJ70EJ=GS1.1.1711634034.5.1.1711636379.0.0.0; _ga=GA1.2.1732374604.1711608419',
    #'referer': 'https://cse.google.com/',
    'Sec-Ch-Ua': '"Google Chrome";v="123", "Not:A-Brand";v="8", "Chromium";v="123"',
    'Sec-Ch-Ua-Mobile': '?0',
    'Sec-Ch-Ua-Platform': '"Windows"',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'cross-site',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36'
    }
  
    
    response = requests.get(url=url, headers = headers )
    response.raise_for_status()
    soup = BeautifulSoup(response.text, 'lxml')
    
    return soup

def complex_soup(url):
    s=Service(r"C:\Users\OPAL\.cache\selenium\chromedriver\win64\123.0.6312.86\chromedriver.exe")

    options = webdriver.ChromeOptions()
    options.add_argument("start-maximized")

    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    driver = webdriver.Chrome(options = options, service=s)

    stealth(driver, 
        languages=["en-US", "en"],
        vendor="Google Inc.", 
        platform="Win64",
        webgl_vendor="Intel Inc.",
        renderer="Intel Iris OpenGL Engine",
        fix_hairline=True)

    #url = "https://www.researchgate.net/publication/342604226_Learning_How_to_Learn_An_Analysis_Through_Styles_and_Strategies"
    driver.get(url)

    consent_button = driver.find_element(by=By.ID, value="didomi-notice-agree-button")
    consent_button.click()

    time.sleep(30)

    header = driver.find_element(by=By.CLASS_NAME, value="research-detail-header-section__metadata")
    info = header.find_elements(by=By.CLASS_NAME, value="nova-legacy-e-list__item")

    soup = []
    
    for info in info:
      print(info.text)
      soup.append(info.text)

    driver.quit()
    return soup
