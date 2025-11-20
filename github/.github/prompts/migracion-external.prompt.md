# Migración de Pruebas Externas

## 🔴 Proceso OBLIGATORIO:

Cuando se proporcionen archivo(s) o sistema de archivos en la carpeta '/migration':

1. **Analizar** el código o casos proporcionados para entender el flujo.
2. **INICIAR Playwright MCP Server** (obligatorio, no opcional).
3. **Navegar y reproducir** completamente el flujo que describe el código original:
   - Ejecutar cada paso manualmente.
   - Identificar diferencias entre lo descrito y el comportamiento real.
   - Validar elementos dinámicos y esperas.
   - Capturar selectores correctos según estrategia del documento.
4. **Actualizar selectores** obsoletos o incorrectos basándose en la exploración real.
5. **Migrar a la estructura POM simplificada** (ver `page-object-model.prompt.md`):
   - Una clase de página por funcionalidad.
   - Selectores como atributos de clase (validados con MCP).
   - Métodos de acción dentro de la misma clase.
   - **Tests heredando de `TestBase`** para logging/reporting automático.
   - **Marks obligatorios de pytest** en todos los tests migrados.
   - Esperas explícitas basadas en comportamiento real.
6. **Seguir** toda la metodología definida en este documento y en `page-object-model.prompt.md`.
7. **🔴 OBLIGATORIO - Generar Migration Log**: Para CADA caso migrado, crear un archivo Markdown en la carpeta `migration/logs/` con el nombre `migration_log_<nombre_test>.md` documentando paso a paso la prueba. Este paso es MANDATORIO y NO PUEDE SER OMITIDO.
   
   **Formato del Migration Log:**
   ```markdown
   # Migration Log: <Nombre del Test>
   
   **Fecha de migración**: YYYY-MM-DD
   **Test migrado**: <nombre completo del test>
   **Archivo origen**: <ruta del archivo original si aplica>
   **Archivo destino**: <ruta del test migrado>
   
   ## Flujo de la Prueba (Step by Step)
   
   ### Paso 1: <Título del paso>
   - **Acción**: <Descripción de la acción>
   - **Selector usado**: `<XPath o selector>`
   - **Validación**: <Qué se valida en este paso>
   - **Page Object**: `<NombrePageObject.método()>`
   
   ### Paso 2: <Título del paso>
   - **Acción**: <Descripción>
   - **Selector usado**: `<selector>`
   - **Validación**: <validación>
   - **Page Object**: `<método>`
   
   [... continuar con todos los pasos ...]
   
   ## Selectores Migrados
   
   | Elemento | Selector Original | Selector Nuevo | Razón del Cambio |
   |----------|------------------|----------------|------------------|
   | <elemento> | <selector viejo> | <selector nuevo> | <explicación> |
   
   ## Cambios Significativos
   
   - <Listar cambios importantes en el flujo o lógica>
   - <Diferencias entre comportamiento original y migrado>
   
   ## Validaciones Implementadas
   
   - <Listar todas las validaciones del test>
   
   ## Ejecución
   
   - **Comando**: `python -m pytest -k <nombre_test> -v`
   - **Resultado**: PASSED/FAILED
   - **Tiempo de ejecución**: <XX.XX segundos>
   ```

## ⚠️ IMPORTANTE:
- **Los selectores nunca van a coincidir** Navegar la aplicación con Playwright MCP Server y relacionar los selectores y pasos propuestos en el script original y realizar un match con lo real que se esta navegando con Playwright MCP Server.
- **SIEMPRE explorar** con Playwright MCP Server, no migrar "a ciegas".
- **Validar** que el comportamiento migrado sea idéntico al original.
- **Documentar** cambios significativos en selectores o flujos.
- **🚫 SOLO migrar los tests especificados** en los archivos de migración - NO crear tests adicionales "útiles" o "complementarios".
- **🚫NUNCA Migrar funcionalidades extras** a menos que sean necesarias para el resto de las pruebas. 
## 📚 Referencia:
Ver guía completa de migración en: `page-object-model.prompt.md` → Sección "Migración a Estructura POM"
Utilizar el resto de los prompts como reglas de desarrollo.
