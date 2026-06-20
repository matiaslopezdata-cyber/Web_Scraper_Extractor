import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def extraer_datos_web():
    """
    Se conecta a un sitio web, extrae el texto y los autores de una lista de citas,
    y guarda la información estructurada en un archivo CSV.
    """
    # Usamos una URL de pruebas estándar para scraping
    url = "https://quotes.toscrape.com/"
    print(f"Iniciando conexión con {url}...")
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        respuesta = requests.get(url, headers=headers)
        respuesta.raise_for_status() # Verifica que la conexión sea exitosa (Status 200)
    except requests.exceptions.RequestException as e:
        print(f"Error de conexión: {e}")
        return

    print("Conexión exitosa. Analizando el código HTML...")
    soup = BeautifulSoup(respuesta.text, 'html.parser')
    
    citas_extraidas = []
    autores_extraidos = []
    
    # Encuentra todos los contenedores de las citas
    contenedores = soup.find_all('div', class_='quote')
    
    for elemento in contenedores:
        texto = elemento.find('span', class_='text').text.strip()
        autor = elemento.find('small', class_='author').text.strip()
        
        citas_extraidas.append(texto)
        autores_extraidos.append(autor)
        
    print(f"Se extrajeron {len(citas_extraidas)} registros correctamente.")
    
    # Convierte las listas en un DataFrame (tabla) y exporta a CSV
    print("Generando archivo de reporte...")
    df = pd.DataFrame({
        'Autor': autores_extraidos, 
        'Contenido': citas_extraidas
    })
    
    nombre_archivo = f'reporte_datos_{int(time.time())}.csv'
    df.to_csv(nombre_archivo, index=False, encoding='utf-8')
    
    print(f"¡Proceso finalizado! Los datos se guardaron en: {nombre_archivo}")

if __name__ == "__main__":
    extraer_datos_web()