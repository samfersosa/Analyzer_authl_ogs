# 🔐 Auth Log Analyzer

Analizador de logs de autenticación en Linux que detecta intentos de acceso sospechosos, posibles ataques de fuerza bruta y genera estadísticas junto con gráficas para facilitar el análisis.

Proyecto enfocado en practicar **Python + análisis de seguridad + pensamiento tipo SOC**.

---

## 🚀 ¿Qué hace este proyecto?

- 📂 **Lectura de archivos:** Procesa archivos `auth.log` de sistemas Linux.
- 🔍 **Detección inteligente:**
  - Logins fallidos y exitosos.
  - Identificación de usuarios inválidos.
- 🌐 **Seguridad:** Identifica IPs sospechosas que superan umbrales de seguridad (posible fuerza bruta).
- 📊 **Estadísticas:**
  - Intentos por IP.
  - Usuarios más atacados.
  - Eventos por hora.
- 📈 **Visualización:** Crea gráficas automáticas en formato `.png`.
- 📝 **Reportes:** Genera informes finales en archivos `.txt` (expandible a `.html`).

---

## 🛠️ Tecnologías

- **Lenguaje:** Python 🐍
- **Bibliotecas estándar:** `re` (Regex), `os`, `collections`.
- **Análisis y Gráficas:** `Matplotlib` (y base preparada para `Pandas`).
- **Entorno:** Logs reales de Linux (`auth.log`).

---

## 📦 Estructura del proyecto

El proyecto sigue una arquitectura **modular** para facilitar el mantenimiento y la escalabilidad:

```text
auth-log-analyzer/
│
├── data/                   # Logs de prueba (auth.log)
├── outputs/                # Gráficas generadas (.png)
├── reports/                # Reportes finales (.txt)
├── src/
│   └── auth_analyzer/
│       ├── main.py         # Orquestador principal
│       ├── log_reader.py   # Extracción de datos crudos
│       ├── parser.py       # Conversión de texto a diccionarios (Regex)
│       ├── analyzer.py     # Lógica estadística y conteos
│       ├── detector.py     # Lógica de detección de amenazas
│       ├── visualizer.py   # Generación de gráficos con Matplotlib
│       └── reporter.py     # Creación de informes legibles
├── tests/                  # Pruebas unitarias
└── README.md               # Documentación del proyecto
```
## ▶️ Uso

1. Coloca tu archivo `auth.log` en la carpeta raíz del proyecto.
2. Ejecuta el script principal desde la terminal:

```bash
python main.py
```
## 📊 Ejemplo de salida en consola
- [+] Leyendo archivo de log...
- [+] Parseando líneas...
- [+] Analizando datos...
- [+] Ejecutando detección de amenazas...
- [!] ALERTA: Posible ataque de fuerza bruta detectado desde 192.168.1.50 (6 intentos)
- [+] Generando visualizaciones...
- [+] Creando reporte final...
- Reporte generado con éxito en: reporte_final.txt
## 📈 Gráficas generadas
- El sistema genera automáticamente archivos visuales para facilitar el análisis rápido:
- Top IPs con más intentos fallidos: Un gráfico de barras que resalta los atacantes más agresivos.
- Usuarios más atacados: Un gráfico de torta que muestra qué cuentas están siendo el objetivo principal (ej. root, admin).
- Actividad por hora: Visualización de picos de ataque según el tiempo (Próxima mejora).
## 🧠 ¿Por qué este proyecto?
- Este proyecto demuestra habilidades fundamentales en el área de seguridad:
- Procesamiento de datos reales: Manipulación de logs crudos de sistemas Linux.
- Análisis de seguridad: Aplicación de lógica para detectar patrones de intrusión.
- Pensamiento de analista SOC: Transformación de datos técnicos en inteligencia visual y reportes ejecutivos.
- Arquitectura Modular: Organización de código profesional, fácil de testear y escalar.
## 👨‍💻 Autor
Samuel Sosa
Estudiante de Ingeniería de Sistemas
Interesado en ciberseguridad y automatización 🛡️
