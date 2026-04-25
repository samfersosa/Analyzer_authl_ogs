from collections import Counter

def count_failed_by_ip(events):
    """
    Recibe una lista de eventos y cuenta cuántos fallos 
    tiene cada dirección IP.
    """
    # Filtramos solo los eventos fallidos y extraemos sus IPs
    failed_ips = [e['ip'] for e in events if e['status'] == 'failed']
    # Counter crea un diccionario: {'192.168.1.1': 5, '10.0.0.5': 2}
    return dict(Counter(failed_ips))

def count_failed_by_user(events):
    """
    Cuenta cuántos intentos fallidos tiene cada usuario.
    """
    failed_users = [e['user'] for e in events if e['status'] == 'failed']
    return dict(Counter(failed_users))

def count_events_by_hour(events):
    """
    Opcional: Si logramos extraer la hora en el parser, 
    aquí contaríamos cuántos eventos hubo por cada hora del día.
    """
    # Por ahora, si no tenemos horas, devolvemos un resumen general
    return {"total_events": len(events)}