from bs4 import BeautifulSoup
import os

def extract_divs(soup, parent_key='body', parent=None):
    divs = {}
    if parent is None:
        parent = soup

    # Buscar todos los divs dentro del padre actual
    for idx, div in enumerate(parent.find_all('div', recursive=False)):
        # Crear una clave única usando el índice y el padre
        div_key = f'{parent_key}/{idx}'
        divs[div_key] = div
        # Llamada recursiva para extraer divs anidados
        divs.update(extract_divs(div, parent_key=div_key, parent=div))
    
    return divs

def modularize_html(html_file):
    if not os.path.isfile(html_file):
        print("El archivo HTML no existe.")
        return {}

    # Leer el archivo HTML
    with open(html_file, 'r', encoding='utf-8') as file:
        content = file.read()

    if not content:
        print("El archivo HTML está vacío.")
        return {}

    # Parsear el contenido HTML con BeautifulSoup
    soup = BeautifulSoup(content, 'lxml')

    # Asegurarse de que el body es el contenedor principal
    body = soup.find('body')
    if not body:
        print("No se encontró la etiqueta <body> en el archivo HTML.")
        return {}

    # Extraer todos los divs desde el body
    divs = extract_divs(body)

    # Verificar la cantidad de divs encontrados
    if not divs:
        print("No se encontraron divs en el archivo HTML.")
    else:
        print(f"Se encontraron {len(divs)} divs.")

    return divs

def save_divs_with_includes(divs, output_folder):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for key, div in divs.items():
        path_parts = key.split('/')
        folder_path = os.path.join(output_folder, *path_parts[:-1])  # Carpeta del archivo
        file_name = f"{path_parts[-1]}.html"  # Nombre del archivo

        # Crear carpetas si no existen
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        # 1. Guardar el div original
        original_file_path = os.path.join(folder_path, file_name)
        with open(original_file_path, 'w', encoding='utf-8') as file:
            file.write(str(div))

        # 2. Generar el div con los includes para los hijos
        content_with_includes = str(div)
        for idx, child_div_key in enumerate(divs):
            child_key_parts = child_div_key.split('/')
            if child_key_parts[:-1] == path_parts:
                # Generar la ruta y reemplazar las barras invertidas fuera de la f-string
                child_include_path = os.path.join(*child_key_parts, f"{child_key_parts[-1]}.html").replace("\\", "/")
                child_include = f'{{% include "{child_include_path}" %}}'
                content_with_includes = content_with_includes.replace(str(divs[child_div_key]), child_include)

        # Guardar la versión con includes
        include_file_path = os.path.join(folder_path, f"{path_parts[-1]}_with_includes.html")
        with open(include_file_path, 'w', encoding='utf-8') as file:
            file.write(content_with_includes)

# Ejemplo de uso
html_file = 'C:/xampp/htdocs/matrix-admin-bt5-master/html/index.html'
divs = modularize_html(html_file)

# Guardar los divs con includes directamente en el proceso
output_folder = 'templates'
save_divs_with_includes(divs, output_folder)
