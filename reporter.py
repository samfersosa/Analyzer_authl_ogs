def generate_txt_report(summary, alerts, output_file="reporte_final.txt"):
    """
    Genera un informe detallado en formato de texto plano.
    """
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=========================================\n")
            f.write("   INFORME DE SEGURIDAD - ANALIZADOR     \n")
            f.write("=========================================\n\n")

            # Sección de Alertas
            f.write("--- ALERTAS DE FUERZA BRUTA ---\n")
            if not alerts:
                f.write("No se detectaron amenazas críticas.\n")
            else:
                for alert in alerts:
                    f.write(f"[!] {alert['message']} ({alert['attempts']} intentos)\n")
            
            f.write("\n--- RESUMEN POR USUARIO ---\n")
            for user, count in summary.get('users', {}).items():
                f.write(f"Usuario: {user:15} | Intentos fallidos: {count}\n")
            
            f.write("\n--- ESTADÍSTICAS GENERALES ---\n")
            f.write(f"Total de eventos procesados: {summary.get('total_events', 0)}\n")
            
            print(f"Reporte generado con éxito en: {output_file}")
            
    except Exception as e:
        print(f"Error al generar el reporte TXT: {e}")

def generate_html_report(summary, alerts, output_file="reporte.html"):
    """
    (Opcional) Crea una estructura básica en HTML para un reporte más visual.
    """
    # Aquí podrías usar f-strings para armar una tabla HTML simple
    pass