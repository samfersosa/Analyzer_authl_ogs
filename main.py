from log_reader import read_log_file
from parser import parse_line
from analyzer import count_failed_by_ip, count_failed_by_user
from detector import detect_bruteforce
from visualizer import plot_top_ips, plot_top_users
from reporter import generate_txt_report

def main():
    # 1. Configuración
    log_path = "auth.log" # Asegúrate de tener un archivo con este nombre
    
    # 2. Leer
    print("[+] Leyendo archivo de log...")
    lines = read_log_file(log_path)
    if not lines:
        return

    # 3. Parsear
    print("[+] Parseando líneas...")
    events = []
    for line in lines:
        event = parse_line(line)
        if event:
            events.append(event)

    # 4. Analizar
    print("[+] Analizando datos...")
    stats_ips = count_failed_by_ip(events)
    stats_users = count_failed_by_user(events)
    
    # 5. Detectar
    print("[+] Ejecutando detección de amenazas...")
    alerts = detect_bruteforce(events, threshold=5)

    # 6. Graficar (Esto abrirá ventanas con las imágenes)
    print("[+] Generando visualizaciones...")
    plot_top_ips(stats_ips)
    plot_top_users(stats_users)

    # 7. Reportar
    print("[+] Creando reporte final...")
    summary = {
        "users": stats_users,
        "total_events": len(events)
    }
    generate_txt_report(summary, alerts)

if __name__ == "__main__":
    main()