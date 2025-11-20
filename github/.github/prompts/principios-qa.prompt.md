# Principios Clave para QA Projects V3

## ✅ Principios Clave
- **Page Object Model (POM)**: Todos los tests deben usar la estructura POM simplificada (ver `page-object-model.prompt.md`).
- **Exploración Obligatoria**: SIEMPRE usar Playwright MCP Server antes de crear o modificar pruebas (ver `playwright-mcp-server.prompt.md`).
- **Validación previa**: Antes de generar cualquier prueba, confirmar que la funcionalidad o selector existe navegando la página real.
- **Reutilización de Page Objects**: Si el Page Object, método o selector ya existe, reutilizarlo después de validar que sigue funcionando (ver `page-object-model.prompt.md`).
- **Pytest Marks Obligatorios**: TODOS los tests deben incluir los 4 marks obligatorios (ver `pytest-marks.prompt.md`).
- **🚫 PROHIBIDO CREAR TESTS NO SOLICITADOS**: 
  - NO crear pruebas para troubleshooting, debugging o validación de implementación.
  - NO crear pruebas adicionales para "arreglar" o "mejorar" algo no solicitado.
  - SOLO crear tests cuando el usuario lo solicite EXPLÍCITAMENTE.
  - Si se pide corregir un error, trabajar sobre el test existente, NO crear uno nuevo.
  - Si hay dudas sobre funcionalidad, usar Playwright MCP Server para explorar, NO crear un test.
  - **Al crear boilerplates o nuevos proyectos, aplicar TODAS las mismas reglas**: exploración con Playwright MCP Server, marks obligatorios, herencia de TestBase, logging/reporting, estrategia de selectores, y estructura POM.
- Parametrización de datos:
  - Nunca hardcodear datos en el código.
  - Los datos deben ser leídos desde archivos locales para facilitar mantenimiento y escalabilidad.
  - Opciones recomendadas:
    - CSV → para datos tabulares simples.
    - JSON → para estructuras jerárquicas y configuraciones.
    - YAML → para configuraciones legibles por humanos.
  - Centralizar la lógica de lectura en /helpers/data_loader.py.

## 🔒 Directrices Antes de Escribir Código o Tests
1. **INICIAR Playwright MCP Server** y explorar la funcionalidad completa (OBLIGATORIO).
2. **BUSCAR** en la base de código existente funcionalidades o selectores similares.
3. **REUTILIZAR** objetos de página y métodos ya implementados (validar que funcionen).
4. **EVALUAR** si los componentes necesarios ya existen antes de crear nuevos.
5. **ENTENDER** completamente las esperas necesarias y comportamientos dinámicos.
6. **CAPTURAR** selectores correctos siguiendo la estrategia definida en el documento.
7. **🚫 NUNCA CREAR TESTS NO SOLICITADOS**:
   - NO crear tests para troubleshooting o debugging.
   - NO crear tests "temporales" para validar funcionalidad.
   - NO crear tests adicionales para "mejorar" la cobertura.
   - SOLO crear tests cuando se solicite EXPLÍCITAMENTE por el usuario.

## 🧭 Flujo de Trabajo

### 1️⃣ Exploración con Playwright MCP Server (OBLIGATORIO)
   - **Iniciar** Playwright MCP Server.
   - **Navegar** a la URL objetivo y reproducir el flujo completo.
   - **Explorar** todas las interacciones necesarias paso a paso.
   - **Identificar** elementos dinámicos, esperas, modales, y transiciones.
   - **Capturar** selectores siguiendo la estrategia (XPath con id > name > data-* > etc.).
   - **Validar** que los selectores sean únicos y estables.
   - **Documentar** consideraciones especiales (timeouts, estados, condiciones).

### 2️⃣ Validar o Crear Page Object
   - **Buscar** si existe en pages/<subcarpeta>/*_page.py (ver `page-object-model.prompt.md`).
   - **Si existe**: Validar que los métodos y selectores funcionen con la exploración realizada.
   - **Si no existe**: Crear nueva clase de página que herede de BasePage (ver `page-object-model.prompt.md`).

### 3️⃣ Definir Selectores y Métodos en la Página
   - **Selectores** como atributos de clase (basados en exploración MCP).
   - **Métodos** de acción dentro de la misma clase.
   - **Esperas explícitas** basadas en comportamientos identificados.
   - **Manejo de excepciones** para elementos dinámicos.
   - **Asserts específicos** de la página.

### 4️⃣ Escribir Test en pytest
   - Ubicar en /tests.
   - Seguir patrón Arrange-Act-Assert.
   - Delegar interacción a las clases POM, nunca usar selectores directos en el test (ver `page-object-model.prompt.md`).
   - Usar datos parametrizados desde archivos locales (CSV, JSON, YAML).

### 5️⃣ Validación Final
   - **Ejecutar** la prueba y verificar que funcione correctamente.
   - **Si falla**: Volver a Playwright MCP Server para investigar.
   - **Nunca asumir** que un selector funciona sin probarlo.

## 📦 Estructura del Proyecto (Referencia)
/pages
  BasePage.py
  /Login
    LoginPage.py
  /Dashboard
    DashboardPage.py
  /Transferencias
    TransferenciasPage.py
/helpers
  data_loader.py
/tests
  TestBase.py  ← Clase base OBLIGATORIA para todos los tests
  test_login.py
  test_transferencias.py
/config
/data
/logger
  logger_module.py  ← Integrado con reporting
  reporting.py      ← Genera reportes HTML/JSON
/reports  ← Reportes generados automáticamente
  consolidated_report.html  ← Histórico de todas las corridas
  consolidated_data.json
  2025-11-03_11-29-24_run_report.html  ← Reporte de corrida individual
  2025-11-03_11-29-24_run_report.json
  2025-11-03_11-29-24_test_login_exitoso.json
  2025-11-03_11-29-24_test_transferencia.json
  2025-11-03_14-45-30_run_report.html  ← Otra corrida
  2025-11-03_14-45-30_test_*.json
  /screenshots
    2025-11-03_11-29-24-856_test_login_exitoso_navegar_a_login_success.png
    2025-11-03_11-32-15-789_test_transferencia_step_05_FAILED.png
/cases
/migration

## 🔍 Buenas Prácticas
- **Page Objects**: Ver guía completa en `page-object-model.prompt.md`
- Definir selectores como atributos de clase en el Page Object.
- Métodos de acción dentro de la misma clase de página.
- **Todos los tests deben heredar de `TestBase`** para logging/reporting automático.
- Evitar duplicación: antes de crear algo nuevo, buscar en la estructura existente.
- Documentar cada método con propósito y precondiciones.
- Usar Playwright MCP Server para confirmar comportamiento real antes de codificar.
- Parametrización obligatoria:
  - Nunca hardcodear credenciales, URLs ni datos de prueba.
  - Mantener archivos de datos en /data y cargarlos mediante data_loader.py.
- No crear pruebas adicionales salvo solicitud explícita.

## 📚 Referencias

Para información detallada sobre temas específicos:
- **Page Object Model**: Ver `page-object-model.prompt.md`
- **Estructura del Proyecto**: Ver `estructura-proyecto.prompt.md`
- **Playwright MCP Server**: Ver `playwright-mcp-server.prompt.md`
- **Pytest Marks**: Ver `pytest-marks.prompt.md`
- **Logger y Reporting**: Ver `logger-reporting.prompt.md`
- **Estrategia de Selectores**: Ver `estrategia-selectores.prompt.md`

## 📝 Ejemplo de Test con TestBase y Logging Detallado

```python
from tests.TestBase import TestBase
from pages.Login.LoginPage import LoginPage
import pytest

@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.login
@pytest.mark.login_exitoso
class TestLogin(TestBase):
    """Tests de funcionalidad de login"""
