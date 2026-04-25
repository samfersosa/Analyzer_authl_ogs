def detect_bruteforce(events, threshold=5):
    """
    Analiza los eventos para encontrar IPs que superen un
    límite de intentos fallidos (Fuerza Bruta).
    """
    # Usamos nuestro analizador para obtener los conteos
    from analyzer import count_failed_by_ip
    
    failed_counts = count_failed_by_ip(events)
    alerts = []

    for ip, count in failed_counts.items():
        if count >= threshold:
            alerts.append({
                "ip": ip,
                "attempts": count,
                "message": f"ALERTA: Posible ataque de fuerza bruta detectado desde {ip}"
            })
    
    return alerts