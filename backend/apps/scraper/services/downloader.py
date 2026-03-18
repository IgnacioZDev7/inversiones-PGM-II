import requests
import os

CODIGO_EMPRESA = 'BVC'

BASE_URL = 'https://www.bbv.com.bo/EEFF2/{}/Estados Financieros Trimestrales/Gestion {}/Trimestre {}/'.format(
    CODIGO_EMPRESA, '{año}', '{trimestre}'
)

HEADERS = {
    'User-Agent': 'Mozilla/5.0'
}

MESES = {1: '03', 2: '06', 3: '09', 4: '12'}


def descargar_pdf(año, trimestre):
    mes = MESES[trimestre]
    nombre_archivo = f"{año}{mes}_{CODIGO_EMPRESA}_EEFF_BG.PDF"
    url = BASE_URL.format(año=año, trimestre=trimestre) + nombre_archivo

    response = requests.get(url, headers=HEADERS)

    if response.status_code == 200:
        dir_pdf = f"pdfs/{CODIGO_EMPRESA}/{año}/Q{trimestre}"
        os.makedirs(dir_pdf, exist_ok=True)

        path = os.path.join(dir_pdf, nombre_archivo)

        with open(path, 'wb') as f:
            f.write(response.content)

        print(f"Descargado: {path}")
        return path
    else:
        print(f"No disponible: {url}")
        return None


def descargar_todos_pdfs(desde_año=2020, hasta_año=2023):
    paths = []

    for año in range(desde_año, hasta_año + 1):
        max_trim = 4 if año < 2023 else 3

        for trimestre in range(1, max_trim + 1):
            path = descargar_pdf(año, trimestre)

            if path:
                paths.append({
                    'año': año,
                    'trimestre': trimestre,
                    'path': path
                })

    return paths