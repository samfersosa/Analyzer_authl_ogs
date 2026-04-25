import re

# Definimos patrones regex para identificar los eventos.
# \S+ significa "uno o más caracteres que no son espacio" (usuario)
# \d+\.\d+\.\d+\.\d+ busca una dirección IP (formato numérico)
FAILED_PATTERN = r"Failed password for (?:invalid user )?(\S+) from (\d+\.\d+\.\d+\.\d+)"
SUCCESS_PATTERN = r"Accepted (?:password|publickey) for (\S+) from (\d+\.\d+\.\d+\.\d+)"

def parse_failed_login(line):
    """Busca intentos fallidos de login."""
    match = re.search(FAILED_PATTERN, line)
    if match:
        return {
            "status": "failed",
            "user": match.group(1),
            "ip": match.group(2)
        }
    return None

def parse_successful_login(line):
    """Busca logins exitosos."""
    match = re.search(SUCCESS_PATTERN, line)
    if match:
        return {
            "status": "success",
            "user": match.group(1),
            "ip": match.group(2)
        }
    return None

def parse_line(line):
    """Orquestador: determina qué tipo de evento es la línea."""
    # Intentamos primero detectar fallo
    event = parse_failed_login(line)
    if event:
        return event
    
    # Si no es fallo, intentamos detectar éxito
    event = parse_successful_login(line)
    if event:
        return event
        
    return None