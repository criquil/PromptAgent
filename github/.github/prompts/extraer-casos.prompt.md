# Extraer casos desde Excel y generar archivos Markdown

## Objetivo
Cuando se detecte un archivo **Excel** en la carpeta `generar`, el flujo debe:
1. Leer el contenido del Excel.
2. Identificar todos los **Test Cases** definidos en el archivo.
3. Intenta navegarlo Con Playwright MCP Server Con la finalidad de entender el flujo y capturar selectores de acuerdo a copilot-instructions.md.
4. En caso de alguna duda con alguna accion, pide input al asuario.
5. Crear un archivo `.md` por cada Test Case en la carpeta `TCs`.

Cada Excel puede contener **uno o más casos**, por lo que se deben generar múltiples archivos Markdown según corresponda.
Si Mas de un paso poseen el mismo nombre. pertenecen al mismo caso.
el Canal debe considerarse una pytest mark importante.

---

## Instrucciones para la acción
- Carpeta origen: `generar`
- Carpeta destino: `TCs`
- Formato de salida: **Markdown individual por caso**
- **No se debe perder ningún paso del caso**:  
  - Cada paso debe ser trasladado con exactitud y en el orden original.
  - Ser minucioso en la extracción y conversión.
- Palabra clave para ejecutar:  
  - `Extraer casos`

### Alternativas de palabras clave
- `Generar TCs`
- `Convertir Excel`
- `Transformar a Markdown`
- `Crear casos MD`

---

## Estructura esperada del archivo Markdown por Test Case
```markdown
# Test Case: <Nombre del Caso>

## Descripción
<Descripción del caso>

## Pasos
1. <Paso 1>
2. <Paso 2>
...
*(Todos los pasos deben estar presentes, sin omitir ninguno)*

## Datos de prueba
| Campo | Valor |
|-------|-------|
| ...   | ...   |

## Resultado esperado
<Resultado esperado>

## ⚠️ IMPORTANTE: ##
 - Consideraciones
       - Mantener nombres únicos para los archivos .md (por ejemplo: TC_<NombreCaso>.md).
       - Revisar que ningún paso se pierda durante la conversión.