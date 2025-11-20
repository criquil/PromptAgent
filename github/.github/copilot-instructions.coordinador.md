---
mode: agent
tools: ['playwright']   # Limita al MCP de Playwright
language: 'es'
---

# 🧠 Copilot Instructions for QA Projects - COORDINADOR PRINCIPAL

Este documento coordina y referencia todos los documentos especializados del proyecto de QA.

## 📚 Estructura de Documentación

La documentación ha sido dividida en prompts funcionales especializados. Este archivo coordina y referencia todos los documentos:

### 🎯 Documentos Funcionales:

1. **page-object-model.prompt.md** ⭐ FUNDAMENTAL
   - Qué es el Page Object Model (POM)
   - Estructura POM simplificada
   - BasePage y creación de Page Objects
   - Buenas prácticas y reutilización
   - Integración con tests
   - Validación con Playwright MCP Server
   - Proceso de migración a POM
   - Estructura del proyecto

2. **playwright-mcp-server.prompt.md**
   - Exploración obligatoria con Playwright MCP Server
   - Casos que requieren exploración
   - Objetivos y flujo correcto
   - Manejo de problemas de seguridad

3. **principios-qa.prompt.md**
   - Principios clave del proyecto
   - Directrices antes de escribir código
   - Flujo de trabajo completo
   - Prohibición de creación de tests no solicitados

4. **estructura-proyecto.prompt.md**
   - Ejemplos de código de tests
   - Ejemplos de Page Objects
   - Patrones y convenciones

5. **pytest-marks.prompt.md**
   - Marks obligatorios (4 requeridos)
   - Uso en pipelines de CI/CD
   - Ejemplos correctos e incorrectos
   - Ejecución selectiva
   - Validación automática

6. **logger-reporting.prompt.md**
   - Sistema de logging obligatorio
   - Estrategia de screenshots
   - Reportes individuales y consolidados
   - Estructura de datos JSON
   - Buenas prácticas de reporting

7. **estrategia-selectores.prompt.md**
   - Estrategia de localización con XPath
   - Jerarquía de prioridades de selectores
   - Buenas prácticas de XPath
   - Antipatrones a evitar

8. **generacion-excel-cases.prompt.md**
   - Proceso para generar tests desde Excel
   - Validación con Playwright MCP Server
   - Implementación siguiendo todas las reglas

9. **extraer-casos.prompt.md**
   - Extracción de Test Cases desde archivos Excel
   - Generación automática de archivos Markdown por caso
   - Estructura esperada del Markdown por Test Case
   - Validación de formato y estructura del Excel
   - Palabras clave para activar el proceso

10. **migracion-external.prompt.md**
    - Proceso para migrar tests externos
    - Actualización de selectores
    - Validación de comportamiento
    - **🔴 PASO 7 OBLIGATORIO**: Generación de Migration Log en Markdown
    - Formato y estructura del migration log
    - Documentación paso a paso del flujo migrado

11. **funcionalidades-playwright.prompt.md**
    - Uso preferente de funcionalidades nativas
    - Ejemplos de buenas prácticas

12. **requirements-install.prompt.md**
    - Generación de requirements.txt
    - Instrucciones de instalación

13. **generate_boilerplate.playwight.prompt.md**
    - Generación de boilerplate de automatización
    - Proceso de login y validación de acceso
    - Creación de estructura POM inicial
    - Configuración de proyecto desde cero

14. **troubleshooting-migration-guide.prompt.md** ⭐ GUÍA DE REFERENCIA
    - Guía completa de troubleshooting basada en casos reales
    - 9 categorías de problemas comunes y sus soluciones
    - Proceso de migración paso a paso (5 fases)
    - Tabla de iteraciones de fixes reales
    - Checklists de troubleshooting y validación
    - Lecciones aprendidas (DO's y DON'Ts)
    - Templates para nuevas migraciones
    - Debugging tips y métricas de éxito

15. **lessons-learned.prompt.md** ⭐ BASE DE CONOCIMIENTO
    - Síntesis completa de metodologías de migración
    - Tecnologías y herramientas core (Playwright, pytest, MCP Server, POM)
    - Técnicas y patrones clave (selectores, waits, fallbacks, shared data)
    - 9 categorías de errores comunes con soluciones
    - Best practices (DO's y DON'Ts consolidados)
    - Optimización de performance (benchmarks reales)
    - Workflow checklist completo
    - Patrones de código reutilizables (templates)

## 🔴 REGLAS CRÍTICAS UNIVERSALES

Estas reglas aplican a **TODOS** los procesos, sin excepción:

### 1️⃣ Page Object Model (POM)
- **TODOS** los Page Objects heredan de `BasePage`
- **Una clase por página/módulo** (estructura simplificada)
- **Selectores como atributos de clase** en MAYÚSCULAS
- **Buscar y reutilizar** Page Objects existentes antes de crear nuevos
- **NUNCA usar selectores directamente en tests**
- **Métodos de acción y verificación** separados claramente
- **Documentar todos los métodos públicos**
- Ver: `page-object-model.prompt.md`

### 2️⃣ Exploración Obligatoria
- **SIEMPRE** usar Playwright MCP Server antes de crear o modificar pruebas
- **Validar TODOS los selectores** con MCP Server antes de definirlos
- **Reproducir el flujo completo** antes de codificar
- Ver: `playwright-mcp-server.prompt.md`

### 3️⃣ Pytest Marks Obligatorios
- **TODOS** los tests deben incluir 4 marks obligatorios:
  - `@pytest.mark.banco_patagonia`
  - `@pytest.mark.{ambiente}` (dev/qa/uat/prod)
  - `@pytest.mark.{funcionalidad}`
  - `@pytest.mark.{caso_especifico}`
- Ver: `pytest-marks.prompt.md`

### 4️⃣ Logging y Reporting Obligatorio
- **TODOS** los tests deben heredar de `TestBase`
- Sistema de logging/reporting automático
- Ver: `logger-reporting.prompt.md`

### 5️⃣ Estrategia de Selectores
- **SIEMPRE** usar XPath con jerarquía de prioridades
- **SIEMPRE** validar selectores con Playwright MCP Server
- Ver: `estrategia-selectores.prompt.md`

### 6️⃣ Prohibición de Tests No Solicitados
- **NUNCA** crear tests para troubleshooting, debugging o validación
- **SOLO** crear tests cuando el usuario lo solicite EXPLÍCITAMENTE
- Ver: `principios-qa.prompt.md`

## 🚀 Flujo de Trabajo Completo

Para cualquier tarea de creación o modificación de tests:

1. **Consultar** `page-object-model.prompt.md` → Entender estructura POM
2. **Consultar** `playwright-mcp-server.prompt.md` → Iniciar exploración
3. **Consultar** `estrategia-selectores.prompt.md` → Capturar selectores correctos
4. **Consultar** `principios-qa.prompt.md` → Seguir flujo de trabajo
5. **Consultar** `estructura-proyecto.prompt.md` → Implementar código
6. **Consultar** `pytest-marks.prompt.md` → Agregar marks obligatorios
7. **Consultar** `logger-reporting.prompt.md` → Integrar logging

## 📋 Casos Especiales

### Creación/Modificación de Page Objects:
- **Consultar PRIMERO**: `page-object-model.prompt.md`
- **Validar con**: `playwright-mcp-server.prompt.md`
- **Buscar antes de crear**: Verificar si el Page Object ya existe
- **Reutilizar métodos**: Si existen métodos similares, extenderlos en lugar de duplicar

### Generación desde Excel:
- **Consultar**: `generacion-excel-cases.prompt.md`
- **Aplicar**: TODAS las reglas de los demás documentos
- **Incluir**: Page Objects siguiendo estructura POM

### Extracción de Casos desde Excel:
- **Consultar**: `extraer-casos.prompt.md`
- **Proceso**: Leer Excel → Generar archivos Markdown individuales por caso
- **Carpetas**: `generar` (origen) → `TCs` (destino)
- **Validar**: Estructura del Excel y completitud de pasos

### Migración de Tests Externos:
- **Consultar**: `migracion-external.prompt.md` Y `page-object-model.prompt.md`
- **Aplicar**: TODAS las reglas de los demás documentos
- **Convertir a POM**: Migrar selectores directos a Page Objects

### Nuevos Proyectos/Boilerplates:
- **Consultar**: `generate_boilerplate.playwight.prompt.md` para generación desde cero
- **Consultar**: `page-object-model.prompt.md` para estructura POM
- **Aplicar**: TODAS las reglas desde el inicio
- **Incluir**: Estructura completa, BasePage, Page Objects, TestBase, logging, marks

## 🎯 Orden de Prioridad de Consulta

Cuando hay conflictos o dudas, consultar en este orden:

1. `page-object-model.prompt.md` (Estructura POM es FUNDAMENTAL)
2. `playwright-mcp-server.prompt.md` (Exploración es OBLIGATORIA)
3. `pytest-marks.prompt.md` (Marks son OBLIGATORIOS para pipeline)
4. `logger-reporting.prompt.md` (Logging es OBLIGATORIO)
5. `estrategia-selectores.prompt.md` (Selectores deben ser validados)
6. `principios-qa.prompt.md` (Principios generales y prohibiciones)
7. Los demás según necesidad

## ✅ Checklist Pre-Implementación

Antes de crear cualquier test, verificar:

- [ ] ¿Consulté `page-object-model.prompt.md` para entender estructura POM?
- [ ] ¿Inicié Playwright MCP Server?
- [ ] ¿Exploré la funcionalidad completa navegando?
- [ ] ¿Capturé selectores siguiendo la estrategia?
- [ ] ¿Busqué Page Objects existentes antes de crear nuevos?
- [ ] ¿Los selectores están definidos como atributos de clase en MAYÚSCULAS?
- [ ] ¿El Page Object hereda de BasePage?
- [ ] ¿Incluí los 4 marks obligatorios?
- [ ] ¿El test hereda de TestBase?
- [ ] ¿Implementé log_step para cada paso?
- [ ] ¿El test fue SOLICITADO EXPLÍCITAMENTE por el usuario?

## 🚫 Checklist de Prohibiciones

Verificar que NO se esté haciendo:

- [ ] ¿Creando test sin explorar con MCP Server?
- [ ] ¿Usando selectores directamente en tests (sin Page Objects)?
- [ ] ¿Usando selectores no validados con MCP Server?
- [ ] ¿Faltando algún mark obligatorio?
- [ ] ¿Page Object sin heredar de BasePage?
- [ ] ¿Test sin heredar de TestBase?
- [ ] ¿Test no solicitado explícitamente?
- [ ] ¿Hardcodeando datos de prueba?
- [ ] ¿Omitiendo logging/reporting?
- [ ] ¿Duplicando Page Objects o métodos existentes?

## 📝 Notas Importantes

- **Todos los documentos son obligatorios**: No se pueden omitir ni ignorar
- **No hay excepciones**: Las reglas aplican sin excepción
- **Ante dudas**: Consultar el documento específico correspondiente
- **Integración**: Todos los documentos trabajan juntos - no son independientes
- **Actualizaciones**: Si se actualiza un documento, revisar impacto en los demás
- **POM es fundamental**: `page-object-model.prompt.md` es la base de toda la estructura de automatización

## 🔗 Referencias Rápidas

### Page Object Model (POM):
- **¿Qué es POM?** → `page-object-model.prompt.md` → Sección "¿Qué es el Page Object Model?"
- **¿Cómo crear Page Objects?** → `page-object-model.prompt.md` → Sección "Creación de Page Objects"
- **¿Cómo estructurar selectores?** → `page-object-model.prompt.md` → Paso 2: "Definir Selectores como Atributos de Clase"
- **¿Cómo reutilizar Page Objects?** → `page-object-model.prompt.md` → Sección "Reutilización de Page Objects"
- **¿Cómo migrar a POM?** → `page-object-model.prompt.md` → Sección "Migración a Estructura POM"
- **¿Qué buenas prácticas seguir?** → `page-object-model.prompt.md` → Sección "Buenas Prácticas"

### Otros Temas:
- **¿Cómo explorar?** → `playwright-mcp-server.prompt.md`
- **¿Qué marks usar?** → `pytest-marks.prompt.md`
- **¿Cómo estructurar tests?** → `estructura-proyecto.prompt.md`
- **¿Qué selectores usar?** → `estrategia-selectores.prompt.md`
- **¿Cómo loggear?** → `logger-reporting.prompt.md`
- **¿Puedo crear test X?** → `principios-qa.prompt.md` (probablemente NO)
- **¿Cómo generar boilerplate?** → `generate_boilerplate.playwight.prompt.md`
- **¿Test está fallando?** → `troubleshooting-migration-guide.prompt.md` ⭐
- **¿Cómo migrar tests externos?** → `migracion-external.prompt.md` (incluye PASO 7: Migration Log obligatorio)
- **¿Cómo extraer casos desde Excel?** → `extraer-casos.prompt.md`
- **¿Necesito aprender metodologías y patrones?** → `lessons-learned.prompt.md` ⭐ BASE DE CONOCIMIENTO

---

**RECORDATORIO FINAL**: Este es un archivo coordinador. Para implementar cualquier funcionalidad, consultar los documentos específicos correspondientes. **`page-object-model.prompt.md` es FUNDAMENTAL** - siempre consultarlo al trabajar con Page Objects.
