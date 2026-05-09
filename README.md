# Script de Análisis de Logs de Telemetría

Proyecto desarrollado en Python para analizar archivos de logs de telemetría y generar estadísticas básicas como:

- Promedio
- Valores máximos
- Valores mínimos

El script procesa datos de temperatura y humedad almacenados en un archivo `.log`.

---

# Tecnologías utilizadas

- Python 3

---

# Estructura del proyecto

```bash
telemetria-python/
│
├── analisis_logs.py
├── telemetria.log
├── reporte.txt
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Formato del archivo de logs

El archivo `telemetria.log` debe tener el siguiente formato:

```txt
2026-05-08 10:00:00,25.5,60
2026-05-08 10:05:00,27.0,58
2026-05-08 10:10:00,26.3,65
```

Formato:

```txt
timestamp,temperatura,humedad
```

---

# Cómo ejecutar el proyecto

## 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

## 2. Entrar al proyecto

```bash
cd telemetria-python
```

## 3. Ejecutar el script

En Windows:

```bash
python analisis_logs.py
```

En Linux:

```bash
python3 analisis_logs.py
```

---

# Resultado esperado

El programa mostrará estadísticas como:

```txt
========= REPORTE DE TELEMETRÍA =========

Cantidad de registros: 5

----- TEMPERATURA -----
Promedio: 26.34 °C
Máxima:   28.10 °C
Mínima:   24.80 °C

----- HUMEDAD -----
Promedio: 61.60 %
Máxima:   70.00 %
Mínima:   55.00 %

=========================================
```

También se generará automáticamente un archivo:

```txt
reporte.txt
```

---

# Funcionalidades

- Lectura de archivos `.log`
- Procesamiento de datos
- Cálculo de estadísticas
- Generación automática de reportes

---

# Autor

Luis Villarreal