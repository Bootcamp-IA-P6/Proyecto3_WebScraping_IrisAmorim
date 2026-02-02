from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Para Chrome
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

def scrape_website():
    # Configurar Selenium
    options = Options()
    options.add_argument('--headless')  # Ejecutar en modo headless
    options.add_argument('--no-sandbox')  # Requerido para algunos servidores
    options.add_argument('--disable-dev-shm-usage')  # Para evitar errores de memoria

# ----- config para Chrome ----- 
    # 🔹 Aquí inicializamos correctamente `service`
    #service = Service(ChromeDriverManager().install())

    # Para Chrome
    # Selenium Manager se encargará de descargar y gestionar el WebDriver
    #service = Service()  # No es necesario especificar el ejecutable
    #driver = webdriver.Chrome(service=service, options=options)
# -----------------------------

# ----- Config para Firefox ----- 
   # Configurar el servicio de GeckoDriver
    service = Service("/usr/local/bin/geckodriver")
    # Crear el WebDriver de Firefox
    driver = webdriver.Firefox(service=service, options=options)

#----------------------------------
    # Navegar al sitio web
    url = "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"
    driver.get(url)
    print(driver.title)  
# Esperar a que los elementos estén presentes
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "article.product_pod"))
        )
        books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
    except Exception as e:
        print("Error al encontrar los libros:", e)
        driver.quit()
        return []

    scraped_data = []

    for book in books:
        title = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
        url = book.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("href")
        price_text = book.find_element(By.CSS_SELECTOR, ".price_color").text
        price = price_text.replace("£", "")  # quitamos el símbolo
        rating_classes = book.find_element(
            By.CSS_SELECTOR, ".star-rating"
        ).get_attribute("class")
        rating = rating_classes.replace("star-rating", "").strip()

        scraped_data.append({
            "title": title,
            "price": price,
            "rating": rating,
            "url": url,
        })

    print("Scraped data:", scraped_data)  # Para depuración
    driver.quit()
    return scraped_data