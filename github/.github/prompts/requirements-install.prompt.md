# Requirements y Installation

## Requirements 

Luego de generar todo el proyecto, genera requirements.txt con todo lo necesario para ejecutar el proyecto y genera un archivo de instrucciones para la puesta en marcha e instalación del proceso en formato markdown llamado install_instructions.md.

### Contenido mínimo de requirements.txt:
```
playwright
pytest
pytest-playwright
pandas  # Si se usa para leer Excel
openpyxl  # Si se usa para leer Excel
pyyaml  # Si se usa YAML para datos
```

### Contenido mínimo de install_instructions.md:

Debe incluir:
1. Requisitos previos del sistema
2. Instalación de Python y dependencias
3. Instalación de navegadores de Playwright
4. Configuración del entorno
5. Estructura de carpetas a crear
6. Comandos para ejecutar tests
7. Configuración de variables de entorno (si aplica)
8. Troubleshooting común
