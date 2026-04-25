import matplotlib.pyplot as plt

def plot_top_ips(data):
    """
    Crea un gráfico de barras con las IPs que más fallos generaron.
    data: Diccionario {'192.168.1.1': 10, ...}
    """
    if not data:
        print("No hay datos para graficar IPs.")
        return

    # Ordenamos las IPs por cantidad de fallos (de mayor a menor) y tomamos las top 5
    sorted_ips = dict(sorted(data.items(), key=lambda item: item[1], reverse=True)[:5])
    
    ips = list(sorted_ips.keys())
    counts = list(sorted_ips.values())

    plt.figure(figsize=(10, 6))
    plt.bar(ips, counts, color='firebrick')
    plt.title('Top 5 IPs con más Intentos Fallidos')
    plt.xlabel('Dirección IP')
    plt.ylabel('Cantidad de Fallos')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('reporte_ips.png') # Guardamos la imagen
    plt.show()

def plot_top_users(data):
    """
    Crea un gráfico de torta (pie chart) con los usuarios más atacados.
    """
    if not data:
        print("No hay datos para graficar usuarios.")
        return

    users = list(data.keys())
    counts = list(data.values())

    plt.figure(figsize=(8, 8))
    plt.pie(counts, labels=users, autopct='%1.1f%%', startangle=140)
    plt.title('Distribución de Ataques por Usuario')
    plt.savefig('reporte_usuarios.png')
    plt.show()

def plot_events_by_hour(data):
    """
    Muestra la actividad a lo largo del tiempo.
    """
    # Esta función se puede expandir cuando tengamos los datos de tiempo parseados
    pass