# Generación de Pruebas desde Excel en carpeta `/cases`

## � Lectura de Archivos Excel

Antes de comenzar la automatización, **SIEMPRE** leer el contenido del Excel para entender el caso:

### Dependencias Necesarias:
```bash
pip install pandas openpyxl
```

### Script de Lectura Recomendado:
```python
import pandas as pd

excel_path = 'cases/caso.xlsx'
df = pd.read_excel(excel_path, sheet_name=0)

print('Columnas del Excel:')
for i, col in enumerate(df.columns):
    print(f'{i+1}. {col}')

print(f'\nTotal de filas: {len(df)}')
print(f'\nContenido completo:')
print(df.to_string())
```

### Columnas Típicas de un Excel de Casos:
- **Canal**: Aplicación/sistema objetivo
- **Funcionalidad**: Módulo o área funcional
- **Caso**: Nombre o ID del caso de prueba
- **Paso a paso**: Descripción detallada de los pasos a ejecutar
- **Resultado Esperado**: Lo que se debe verificar
- **User/Pass**: Credenciales a utilizar

## �🔴 Proceso OBLIGATORIO:

Cuando se proporcione un archivo Excel con casos de prueba paso a paso:

1. **Leer el Excel** ubicado en la carpeta `/cases` usando pandas/openpyxl.
2. **INICIAR Playwright MCP Server** (obligatorio).
3. **Navegar y ejecutar manualmente** cada paso descrito en el Excel:
   - Reproducir el flujo completo.
   - Identificar elementos, esperas y comportamientos.
   - Capturar selectores correctos según estrategia.
   - Validar que todos los pasos sean reproducibles.
4. **Buscar** Page Objects y métodos existentes que puedan reutilizarse.
5. **Implementar** siguiendo todas las reglas:
   - POM simplificado (una clase por página).
   - **Tests heredando de `TestBase`** para logging/reporting automático.
   - **Marks obligatorios de pytest** (banco_patagonia, ambiente, funcionalidad, caso).
   - Selectores validados con MCP.
   - Esperas explícitas basadas en exploración.
   - Parametrización de datos.
6. **SOLO crear los tests especificados en el Excel** - NO agregar tests adicionales ni "mejorados".

## ⚠️ IMPORTANTE:
- **Leer primero el Excel** con pandas para entender estructura y contenido completo.
- **Cada fila del Excel** debe ser validada navegando con Playwright MCP Server.
- **No asumir** que un paso funciona sin haberlo ejecutado.
- **Documentar** cualquier discrepancia entre el Excel y el comportamiento real.
- **🚫 NO crear tests adicionales** más allá de lo especificado en el Excel - ni para "completar" ni para "mejorar".
- **Agregar pandas y openpyxl** a `requirements.txt` si no están presentes.

## Validar Resultado de la migración.
- Ejecutar la prueba una vez culminada la migracion, y pedir sign off al usuario en caso de que ejecute, en caso de no ejecute correctamente, seguir con el trobleshooting.

## Sign-Off
- Despues de que se pida sign off, el usuario debera dar el Ok en caso de que esté conforme. Caso contrario deberá proveer input para su re-work. 

