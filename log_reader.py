import os

def read_log_file(path):
    """
    Lee un archivo de log y devuelve una lista de líneas.
    """
    if not os.path.exists(path):
        print(f"Error: El archivo en {path} no existe.")
        return []

    try:
        with open(path, 'r', encoding='utf-8') as file:
            # Usamos readlines() para obtener una lista de strings
            lines = file.readlines()
            return lines
    except Exception as e:
        print(f"Error inesperado al leer el archivo: {e}")
        return []