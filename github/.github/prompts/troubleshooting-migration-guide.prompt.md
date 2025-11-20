# 🔧 Guía de Troubleshooting y Migración de Tests

## 📋 Índice
1. [Resumen General](#resumen-general)
2. [Caso de Estudio: Migración test_loans_solicitud.py](#caso-de-estudio)
3. [Problemas Comunes y Soluciones](#problemas-comunes-y-soluciones)
4. [Proceso de Migración Paso a Paso](#proceso-de-migración-paso-a-paso)
5. [Checklist de Troubleshooting](#checklist-de-troubleshooting)
6. [Lecciones Aprendidas](#lecciones-aprendidas)

---

## 🎯 Resumen General

Este documento detalla el proceso completo de migración y troubleshooting de tests de Playwright, basado en la experiencia real de migración del test `test_prestamos_solicitudes_existentes`.

### Contexto del Caso de Estudio
- **Test**: `test_solicitud_en_curso_visible_en_historial`
- **Módulo**: Préstamos - Solicitudes Existentes
- **Duración de la migración**: ~50 iteraciones
- **Problemas principales**: 9 categorías críticas (desde errores básicos hasta optimizaciones)
- **Tiempo de ejecución final**: 53.55 segundos

---

## 📚 Caso de Estudio: Migración test_loans_solicitud.py

### Estructura Inicial del Test

```python
@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.prestamos
@pytest.mark.solicitud_en_curso
class TestPrestamosSolicitudesExistentes(TestBase):
    def test_solicitud_en_curso_visible_en_historial(self, logged_browser):
        page = logged_browser
        
        # Test validando solicitudes pendientes de préstamos
```

### Objetivos del Test
1. Navegar al módulo de Préstamos → Solicitud
2. Esperar carga del panel de solicitar
3. Seleccionar cuenta específica
4. Verificar mensaje de "Solicitud en curso"
5. Validar presencia de tabla de solicitudes

---

## 🚨 Problemas Comunes y Soluciones

### 0. Problema: Errores de Estructura de Datos y Parametrización

#### 🔴 Síntoma
```
TypeError: string indices must be integers, not 'str'
# O
KeyError: 'numero'
# O
AttributeError: 'str' object has no attribute 'get'
```

#### 🔍 Diagnóstico
- Datos parametrizados no tienen la estructura esperada (dict vs string)
- El archivo YAML/JSON no se está cargando correctamente
- Variables están accediendo a niveles incorrectos de anidación
- Confusión entre obtener valor completo vs propiedad específica

#### ✅ Solución Implementada

**Antes (Fallaba):**
```python
# data/loans/loans_solicitud.yaml
cuenta_con_solicitud: "001-1-008326-5"  # String simple

# test
loans_data = cargar_data("loans_solicitud.yaml", "data/loans/")
cuenta_numero = loans_data["cuenta_con_solicitud"]["numero"]  # ❌ Error: str no tiene 'numero'
```

**Después (Funcional):**
```python
# data/loans/loans_solicitud.yaml
cuenta_con_solicitud:
  numero: "001-1-008326-5"
  tipo: "CAJA DE AHORRO PESOS"

mensajes:
  solicitud_en_curso: "Usted posee una solicitud en curso"

# test
loans_data = cargar_data("loans_solicitud.yaml", "data/loans/")
cuenta_numero = loans_data["cuenta_con_solicitud"]["numero"]  # ✅ Correcto
cuenta_tipo = loans_data["cuenta_con_solicitud"]["tipo"]
mensaje_esperado = loans_data["mensajes"]["solicitud_en_curso"]
```

#### Variante: Error al Pasar Parámetros

**Antes (Fallaba):**
```python
# Pasando diccionario completo cuando se espera valor
loans_page.seleccionar_cuenta(loans_data["cuenta_con_solicitud"])
# ❌ Error si seleccionar_cuenta() espera string, no dict
```

**Después (Funcional):**
```python
# Extraer valores específicos antes de pasar
cuenta_numero = loans_data["cuenta_con_solicitud"]["numero"]
cuenta_tipo = loans_data["cuenta_con_solicitud"]["tipo"]

loans_page.seleccionar_cuenta(
    numero_cuenta=cuenta_numero,
    label_parcial=cuenta_tipo
)
```

#### Variante: KeyError por Clave Incorrecta

**Antes (Fallaba):**
```python
# YAML tiene "solicitud_en_curso" pero código busca "mensaje_solicitud"
mensaje = loans_data["mensajes"]["mensaje_solicitud"]  # ❌ KeyError
```

**Después (Funcional):**
```python
# Sincronizar nombres de claves entre YAML y código
mensaje = loans_data["mensajes"]["solicitud_en_curso"]  # ✅ Correcto

# O mejor aún, validar existencia
mensaje = loans_data.get("mensajes", {}).get("solicitud_en_curso", "Mensaje por defecto")
```

#### Debugging de Estructura de Datos

```python
# Agregar temporalmente para inspeccionar estructura
import json
print("Estructura de loans_data:")
print(json.dumps(loans_data, indent=2, ensure_ascii=False))

# Output esperado:
# {
#   "cuenta_con_solicitud": {
#     "numero": "001-1-008326-5",
#     "tipo": "CAJA DE AHORRO PESOS"
#   },
#   "mensajes": {
#     "solicitud_en_curso": "Usted posee una solicitud en curso"
#   }
# }
```

#### 📝 Lecciones Aprendidas
- **Validar estructura**: Siempre verificar el contenido real del YAML/JSON antes de acceder
- **Debugging temprano**: Usar `print()` o `json.dumps()` para inspeccionar estructura de datos
- **Nombres consistentes**: Mantener sincronizados los nombres de claves entre archivos de datos y código
- **Validación de claves**: Usar `.get()` con valores por defecto para evitar KeyError
- **Tipado claro**: Documentar en docstrings qué tipo de dato se espera (str, dict, list)
- **Anidación explícita**: Estructurar YAML con niveles claros de jerarquía

---

### 1. Problema: Navegación de Menú Fallida

#### 🔴 Síntoma
```
Error: locator.click: Timeout 30000ms exceeded.
=========================== logs ===========================
waiting for locator("//a[@id='linkPrestamosSolicitud']") to be visible
============================================================
```

#### 🔍 Diagnóstico
- El menú desplegable requiere interacción previa
- El enlace del submenú no está visible hasta que el menú padre sea activado
- Estrategia de hover no es suficiente

#### ✅ Solución Implementada

**Antes (Fallaba):**
```python
def abrir_prestamos_solicitud(self):
    """Navega a Préstamos > Solicitud."""
    menu_prestamos = self.page.locator(self.MENU_PRESTAMOS)
    menu_prestamos.hover()
    
    opcion_solicitud = self.page.locator(self.LINK_PRESTAMOS_SOLICITUD)
    opcion_solicitud.click()
```

**Después (Funcional):**
```python
def abrir_prestamos_solicitud(self):
    """Navega a Préstamos > Solicitud."""
    # Paso 1: Click en el menú principal
    menu_prestamos = self.page.locator(self.MENU_PRESTAMOS)
    menu_prestamos.click()
    
    # Paso 2: Esperar que el submenú sea visible
    opcion_solicitud = self.page.locator(self.LINK_PRESTAMOS_SOLICITUD)
    opcion_solicitud.wait_for(state="visible", timeout=10000)
    
    # Paso 3: Click en la opción del submenú
    opcion_solicitud.click()
```

#### 📝 Lecciones Aprendidas
- **Menús desplegables**: Siempre usar `.click()` + `.wait_for(state="visible")` en lugar de `.hover()`
- **Timing**: Agregar waits explícitos entre interacciones relacionadas
- **Validación**: Verificar visibilidad antes de intentar click

---

### 2. Problema: Strict Mode Violation en Selectores

#### 🔴 Síntoma
```
Error: locator.text_content: Error: strict mode violation: 
locator("//div[@id='divResultadoPrestamo']//p[@class='lead text-left']") 
resolved to 2 elements
```

#### 🔍 Diagnóstico
- El selector XPath coincide con múltiples elementos en el DOM
- Playwright en modo strict requiere selectores únicos
- Elementos duplicados o estructura HTML con clases repetidas

#### ✅ Solución Implementada

**Antes (Fallaba):**
```python
MESSAGE_SOLICITUD_EN_CURSO = "//div[@id='divResultadoPrestamo']//p[@class='lead text-left']"

def obtener_mensaje_solicitud(self):
    msg = self.page.locator(self.MESSAGE_SOLICITUD_EN_CURSO)
    return msg.text_content()
```

**Después (Funcional):**
```python
# Selector más específico apuntando a la tabla contenedora
MESSAGE_SOLICITUD_EN_CURSO = (
    "//div[@id='divResultadoPrestamo']"
    "//table[@id='tableAvisoSolicitudEnCurso']"
    "//p[@class='lead text-left']"
)

def obtener_mensaje_solicitud(self):
    msg = self.page.locator(self.MESSAGE_SOLICITUD_EN_CURSO)
    return msg.text_content()
```

#### 📝 Lecciones Aprendidas
- **Especificidad**: Agregar más niveles de jerarquía en XPath para unicidad
- **IDs únicos**: Buscar elementos con IDs cuando estén disponibles
- **Validación**: Usar Playwright MCP Server para contar elementos antes de codificar
- **Alternativa**: Si múltiples elementos son válidos, usar `.first` o `.nth()`

---

### 3. Problema: Wait Conditions Inadecuadas

#### 🔴 Síntoma
```
Error: expect(received).to_be_visible()

Call log:
  - expect.to_be_visible with timeout 5000ms
  - waiting for locator("//select[@id='NroCuenta']")
  -   locator resolved to <select id="NroCuenta" name="NroCuenta" class="…>…</select>
  -   unexpected value "screenY=0"
```

#### 🔍 Diagnóstico
- El elemento existe en el DOM pero no está completamente cargado
- El `<select>` no tiene opciones válidas todavía
- Esperar por "attached" o "visible" no garantiza contenido útil

#### ✅ Solución Implementada

**Antes (Fallaba):**
```python
def esperar_panel_solicitar(self):
    """Espera a que el panel de solicitar esté visible."""
    panel = self.page.locator(self.PANEL_SOLICITAR)
    expect(panel).to_be_visible(timeout=10000)
```

**Después (Funcional):**
```python
def esperar_panel_solicitar(self):
    """Espera a que el panel de solicitar esté visible con opciones cargadas."""
    panel = self.page.locator(self.PANEL_SOLICITAR)
    expect(panel).to_be_visible(timeout=10000)
    
    # Esperar que el select tenga opciones con value válidos
    self.page.wait_for_function(
        """
        () => {
            const select = document.querySelector('select#NroCuenta');
            if (!select) return false;
            const options = Array.from(select.options);
            return options.some(opt => opt.value && opt.value.trim() !== '');
        }
        """,
        timeout=15000
    )
```

#### 📝 Lecciones Aprendidas
- **Contenido dinámico**: No basta con esperar visibilidad, verificar contenido válido
- **wait_for_function**: Usar JavaScript para condiciones complejas
- **Timeouts progresivos**: Aumentar timeouts para contenido que carga dinámicamente
- **Validación de estado**: Verificar que elementos tengan datos útiles antes de interactuar

---

### 4. Problema: Selección de Elementos en Dropdowns

#### 🔴 Síntoma
```
ValueError: No se encontró la cuenta '001-1-008326-5' 
ni una opción que contenga 'CAJA DE AHORRO PESOS' 
en el selector de cuentas
```

#### 🔍 Diagnóstico
- El valor del `<option>` no coincide con el número de cuenta esperado
- La estructura del dropdown usa valores diferentes (indices, códigos internos)
- Necesidad de buscar por texto visible en lugar de valor

#### ✅ Solución Implementada

**Antes (Fallaba):**
```python
def seleccionar_cuenta(self, numero_cuenta):
    """Selecciona una cuenta del dropdown."""
    select = self.page.locator(self.SELECT_CUENTA)
    select.select_option(value=numero_cuenta)
```

**Después (Funcional):**
```python
def seleccionar_cuenta(self, numero_cuenta=None, label_parcial=None):
    """
    Selecciona una cuenta del dropdown.
    Primero intenta por value, luego por label parcial.
    """
    select = self.page.locator(self.SELECT_CUENTA)
    
    # Estrategia 1: Intentar por value exacto
    if numero_cuenta:
        try:
            select.select_option(value=numero_cuenta)
            return
        except Exception:
            pass  # Continuar con estrategia alternativa
    
    # Estrategia 2: Buscar por label que contenga el texto parcial
    if label_parcial:
        options = select.locator("option").all()
        for option in options:
            text = option.text_content() or ""
            value_attr = option.get_attribute("value") or ""
            
            if label_parcial.lower() in text.lower() and value_attr.strip():
                select.select_option(value=value_attr)
                return
    
    # Si no se encuentra, lanzar error descriptivo
    available_options = [
        f"{opt.get_attribute('value')}: {opt.text_content()}"
        for opt in select.locator("option").all()
    ]
    raise ValueError(
        f"No se encontró la cuenta '{numero_cuenta}' "
        f"ni una opción que contenga '{label_parcial}' "
        f"en el selector de cuentas. "
        f"Opciones disponibles: {available_options}"
    )
```

**Actualización en el test:**
```python
# Incluir ambos parámetros para estrategia de fallback
loans_page.seleccionar_cuenta(
    numero_cuenta=cuenta_numero,
    label_parcial=cuenta_tipo
)
```

#### 📝 Lecciones Aprendidas
- **Estrategias múltiples**: Implementar fallbacks para selección de elementos
- **Mensajes de error**: Incluir opciones disponibles en errores para debugging
- **Flexibilidad**: Permitir búsqueda por value, label, o texto parcial
- **Diagnóstico**: Capturar todas las opciones antes de fallar para facilitar troubleshooting

---

### 5. Problema: Errores de Importación y Referencias de Módulos

#### 🔴 Síntoma
```
ModuleNotFoundError: No module named 'pages.Loans.LoansSolicitudPage'
# O
ImportError: cannot import name 'HomePage' from 'pages.Home.HomePage'
# O
AttributeError: module 'pages.Home' has no attribute 'HomePage'
```

#### 🔍 Diagnóstico
- Ruta de importación incorrecta (estructura de carpetas no coincide)
- Falta archivo `__init__.py` en carpetas de paquetes
- Nombre de clase no coincide con nombre de archivo
- Importación relativa vs absoluta

#### ✅ Solución Implementada

**Antes (Fallaba):**
```python
# Estructura de carpetas:
# pages/
#   Home/
#     HomePage.py  (sin __init__.py)
#   Loans/
#     LoansSolicitudPage.py  (sin __init__.py)

# test
from pages.Home.HomePage import HomePage  # ❌ Puede fallar sin __init__.py
```

**Después (Funcional):**
```python
# Estructura correcta:
# pages/
#   __init__.py
#   Home/
#     __init__.py
#     HomePage.py
#   Loans/
#     __init__.py
#     LoansSolicitudPage.py

# test
from pages.Home.HomePage import HomePage  # ✅ Funciona
from pages.Loans.LoansSolicitudPage import LoansSolicitudPage
```

**Contenido de `__init__.py`:**
```python
# pages/__init__.py (puede estar vacío)

# O para facilitar importaciones:
from .BasePage import BasePage

# pages/Home/__init__.py
from .HomePage import HomePage

# pages/Loans/__init__.py
from .LoansSolicitudPage import LoansSolicitudPage
```

#### Variante: Error de Nombre de Clase

**Antes (Fallaba):**
```python
# Archivo: pages/Loans/LoansSolicitudPage.py
class LoanSolicitudPage(BasePage):  # ❌ Nombre diferente al archivo
    pass

# test
from pages.Loans.LoansSolicitudPage import LoansSolicitudPage  # ❌ Error
```

**Después (Funcional):**
```python
# Archivo: pages/Loans/LoansSolicitudPage.py
class LoansSolicitudPage(BasePage):  # ✅ Nombre coincide
    pass

# test
from pages.Loans.LoansSolicitudPage import LoansSolicitudPage  # ✅ Correcto
```

#### 📝 Lecciones Aprendidas
- **__init__.py**: Siempre incluir en todas las carpetas de paquetes Python
- **Nombres consistentes**: Clase debe coincidir con el nombre esperado en la importación
- **Estructura clara**: Mantener jerarquía de carpetas alineada con imports
- **Importaciones absolutas**: Preferir sobre importaciones relativas para claridad

---

### 6. Problema: Fixture No Encontrada o Mal Configurada

#### 🔴 Síntoma
```
fixture 'logged_browser' not found
# O
TypeError: test_solicitud_en_curso_visible_en_historial() takes 1 positional argument but 2 were given
# O
ScopeMismatch: fixture 'browser' has session scope, but 'logged_browser' has function scope
```

#### 🔍 Diagnóstico
- Fixture no definida en `conftest.py`
- Scope de fixture incompatible con test
- Fixture mal referenciada (nombre incorrecto)
- Dependencias circulares entre fixtures

#### ✅ Solución Implementada

**Antes (Fallaba):**
```python
# conftest.py - Fixture ausente o mal configurada
# ... no existe logged_browser

# test
def test_solicitud(self, logged_browser):  # ❌ Fixture no existe
    pass
```

**Después (Funcional):**
```python
# conftest.py
@pytest.fixture(scope="function")
def browser(context):
    """Crea una instancia de navegador."""
    browser = context.new_page()
    yield browser
    browser.close()

@pytest.fixture(scope="function")
def logged_browser(browser):
    """Navegador ya logueado en la aplicación."""
    login_page = LoginPage(browser)
    login_page.login(username="user", password="pass")
    
    home_page = HomePage(browser)
    home_page.esperar_carga_completa()
    
    yield browser

# test
def test_solicitud(self, logged_browser):  # ✅ Funciona
    page = logged_browser
```

#### Variante: Scope Incompatible

**Antes (Fallaba):**
```python
@pytest.fixture(scope="session")
def browser():
    # ...

@pytest.fixture(scope="function")  # ❌ Scope menor que dependencia
def logged_browser(browser):
    # ...
```

**Después (Funcional):**
```python
@pytest.fixture(scope="function")  # ✅ Mismo scope o mayor
def browser():
    # ...

@pytest.fixture(scope="function")
def logged_browser(browser):
    # ...
```

#### 📝 Lecciones Aprendidas
- **Definir fixtures**: Todas las fixtures deben estar en `conftest.py`
- **Scope correcto**: Fixture dependiente debe tener scope igual o menor que dependencia
- **Nombres exactos**: Verificar que nombre en test coincida con fixture
- **Yield pattern**: Usar `yield` para cleanup en fixtures

---

### 7. Problema: Deprecation Warnings de datetime.utcnow()

#### 🔴 Síntoma
```
DeprecationWarning: datetime.datetime.utcnow() is deprecated and 
scheduled for removal in a future version. Use timezone-aware 
objects to represent datetimes in UTC: datetime.datetime.now(datetime.UTC).
```

#### 🔍 Diagnóstico
- Python 3.14 deprecó `datetime.utcnow()`
- Uso de `datetime.UTC` causa `AttributeError` en versiones < 3.11
- Necesidad de usar `timezone.utc` para compatibilidad

#### ✅ Solución Implementada

**Antes (Deprecated):**
```python
from datetime import datetime

run_id = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
start_time = datetime.utcnow()
```

**Después (Correcto):**
```python
from datetime import datetime, timezone

run_id = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
start_time = datetime.now(timezone.utc)
```

#### 📂 Archivos Actualizados
1. `tests/conftest.py`
2. `tests/TestBase.py`
3. `logger/reporting.py`
4. `logger/logger_module.py`

#### 📝 Lecciones Aprendidas
- **Compatibilidad**: Usar `timezone.utc` en lugar de `datetime.UTC` para compatibilidad amplia
- **Importación**: Siempre importar `timezone` cuando se trabaja con timestamps UTC
- **Revisión global**: Buscar y reemplazar en todos los archivos del proyecto
- **Testing**: Ejecutar tests después de cambios para verificar no hay AttributeError

---

### 6. Problema: Espera de Tablas con Contenido Dinámico

#### 🔴 Síntoma
```
Error: strict mode violation: 
locator("//table[@id='tableSolicitudes']//tbody//tr") 
resolved to 0 elements
```

#### 🔍 Diagnóstico
- La tabla existe pero las filas se cargan dinámicamente
- Intentar contar o acceder a filas antes de que se carguen
- Necesidad de esperar contenido específico, no solo la tabla

#### ✅ Solución Implementada

**Antes (Fallaba):**
```python
def esperar_tabla_solicitudes(self):
    """Espera que la tabla de solicitudes esté visible."""
    tabla = self.page.locator(self.GRID_SOLICITUDES)
    expect(tabla).to_be_visible(timeout=10000)
```

**Después (Funcional):**
```python
GRID_SOLICITUDES_ROWS = "//table[@id='tableSolicitudes']//tbody//tr"

def esperar_tabla_solicitudes(self):
    """Espera que la tabla de solicitudes esté visible con al menos una fila."""
    # Esperar que exista al menos una fila en la tabla
    primera_fila = self.page.locator(self.GRID_SOLICITUDES_ROWS).first
    expect(primera_fila).to_be_visible(timeout=10000)
```

#### 📝 Lecciones Aprendidas
- **Contenido, no estructura**: Esperar por filas/datos, no solo por el contenedor
- **`.first`**: Usar para esperar al menos un elemento sin violar strict mode
- **Selectores separados**: Definir selectores tanto para tabla como para filas
- **Timeouts**: Ajustar según tiempo real de carga observado

---

## 🔄 Proceso de Migración Paso a Paso

### Fase 1: Preparación (PRE-MIGRACIÓN)

#### 1.1 Exploración con Playwright MCP Server
```
✅ OBLIGATORIO: Antes de escribir código
```

**Pasos:**
1. Iniciar Playwright MCP Server
2. Navegar a la URL del módulo a testear
3. Reproducir el flujo completo manualmente:
   - Click en menús
   - Esperar cargas
   - Seleccionar opciones
   - Validar mensajes
4. Capturar selectores en cada paso
5. Tomar screenshots de estados clave

**Comandos:**
```javascript
// En Playwright MCP Server:
await page.goto('URL_DEL_MODULO');
await page.click('selector_menu');
await page.waitForSelector('selector_submenu', { state: 'visible' });
await page.screenshot({ path: 'paso1_menu.png' });
// ... continuar el flujo completo
```

#### 1.2 Documentación de Selectores
Crear tabla con selectores validados:

| Elemento | Selector XPath | Notas |
|----------|---------------|-------|
| Menú Préstamos | `//a[@id='menuPrestamos']` | Requiere click |
| Submenú Solicitud | `//a[@id='linkPrestamosSolicitud']` | Esperar visibilidad |
| Panel | `//div[@id='divFormularioSolicitud']` | Validar opciones cargadas |
| Select Cuenta | `//select[@id='NroCuenta']` | Buscar por label |
| Mensaje | `//table[@id='tableAvisoSolicitudEnCurso']//p` | Específico |
| Tabla | `//table[@id='tableSolicitudes']//tbody//tr` | Esperar filas |

---

### Fase 2: Implementación de Page Objects

#### 2.1 Verificar Page Objects Existentes
```bash
# Buscar si ya existe un Page Object similar
grep -r "class.*Page" pages/
```

**Decisión:**
- ✅ **Reutilizar**: Si existe HomePage, LoansSolicitudPage, etc.
- ❌ **Crear nuevo**: Solo si el módulo no tiene Page Object

#### 2.2 Estructura del Page Object

```python
# pages/Loans/LoansSolicitudPage.py
from pages.BasePage import BasePage
from playwright.sync_api import expect

class LoansSolicitudPage(BasePage):
    """Page Object para Préstamos > Solicitud."""
    
    # ========================================
    # SELECTORES (Atributos de clase en MAYÚSCULAS)
    # ========================================
    PANEL_SOLICITAR = "//div[@id='divFormularioSolicitud']"
    SELECT_CUENTA = "//select[@id='NroCuenta']"
    MESSAGE_SOLICITUD_EN_CURSO = (
        "//div[@id='divResultadoPrestamo']"
        "//table[@id='tableAvisoSolicitudEnCurso']"
        "//p[@class='lead text-left']"
    )
    GRID_SOLICITUDES = "//table[@id='tableSolicitudes']"
    GRID_SOLICITUDES_ROWS = "//table[@id='tableSolicitudes']//tbody//tr"
    
    # ========================================
    # MÉTODOS DE ESPERA
    # ========================================
    def esperar_panel_solicitar(self):
        """Espera a que el panel de solicitar esté visible con opciones cargadas."""
        panel = self.page.locator(self.PANEL_SOLICITAR)
        expect(panel).to_be_visible(timeout=10000)
        
        # Esperar opciones válidas en el select
        self.page.wait_for_function(
            """
            () => {
                const select = document.querySelector('select#NroCuenta');
                if (!select) return false;
                const options = Array.from(select.options);
                return options.some(opt => opt.value && opt.value.trim() !== '');
            }
            """,
            timeout=15000
        )
    
    # ========================================
    # MÉTODOS DE ACCIÓN
    # ========================================
    def seleccionar_cuenta(self, numero_cuenta=None, label_parcial=None):
        """
        Selecciona una cuenta del dropdown.
        
        Args:
            numero_cuenta: Valor exacto del atributo value
            label_parcial: Texto parcial en el label para buscar
        """
        select = self.page.locator(self.SELECT_CUENTA)
        
        # Estrategia 1: Por value
        if numero_cuenta:
            try:
                select.select_option(value=numero_cuenta)
                return
            except Exception:
                pass
        
        # Estrategia 2: Por label parcial
        if label_parcial:
            options = select.locator("option").all()
            for option in options:
                text = option.text_content() or ""
                value_attr = option.get_attribute("value") or ""
                
                if label_parcial.lower() in text.lower() and value_attr.strip():
                    select.select_option(value=value_attr)
                    return
        
        # Error descriptivo
        available = [
            f"{opt.get_attribute('value')}: {opt.text_content()}"
            for opt in select.locator("option").all()
        ]
        raise ValueError(
            f"No se encontró cuenta. Opciones: {available}"
        )
    
    # ========================================
    # MÉTODOS DE VERIFICACIÓN
    # ========================================
    def obtener_mensaje_solicitud(self):
        """Obtiene el texto del mensaje de solicitud en curso."""
        msg = self.page.locator(self.MESSAGE_SOLICITUD_EN_CURSO)
        return msg.text_content()
    
    def esperar_tabla_solicitudes(self):
        """Espera que la tabla tenga al menos una fila."""
        primera_fila = self.page.locator(self.GRID_SOLICITUDES_ROWS).first
        expect(primera_fila).to_be_visible(timeout=10000)
```

#### 📝 Checklist de Page Object
- [ ] Hereda de `BasePage`
- [ ] Selectores como atributos de clase en MAYÚSCULAS
- [ ] Métodos documentados con docstrings
- [ ] Separación clara: esperas / acciones / verificaciones
- [ ] Manejo de errores descriptivos
- [ ] Validación con Playwright MCP Server antes de codificar

---

### Fase 3: Implementación del Test

#### 3.1 Estructura del Test

```python
# tests/test_loans_solicitud.py
import pytest
from pages.Home.HomePage import HomePage
from pages.Loans.LoansSolicitudPage import LoansSolicitudPage
from tests.TestBase import TestBase
from helpers.data_loader import cargar_data

# Cargar datos de configuración
loans_data = cargar_data("loans_solicitud.yaml", "data/loans/")

@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.prestamos
@pytest.mark.solicitud_en_curso
class TestPrestamosSolicitudesExistentes(TestBase):
    """Tests para verificar solicitudes de préstamos existentes."""
    
    def test_solicitud_en_curso_visible_en_historial(self, logged_browser):
        """
        Verifica que una solicitud en curso aparezca en el historial.
        
        Precondiciones:
        - Usuario logueado
        - Cuenta con solicitud pendiente
        
        Pasos:
        1. Navegar a Préstamos > Solicitud
        2. Esperar carga del panel
        3. Seleccionar cuenta específica
        4. Verificar mensaje de solicitud en curso
        5. Validar tabla de solicitudes visible
        """
        page = logged_browser
        
        # Instanciar Page Objects
        home_page = HomePage(page)
        loans_page = LoansSolicitudPage(page)
        
        # Cargar datos de prueba
        cuenta_numero = loans_data["cuenta_con_solicitud"]["numero"]
        cuenta_tipo = loans_data["cuenta_con_solicitud"]["tipo"]
        mensaje_esperado = loans_data["mensajes"]["solicitud_en_curso"]
        
        # PASO 1: Navegar al módulo
        self.log_step(
            "Navegar a Préstamos > Solicitud",
            lambda: home_page.abrir_prestamos_solicitud()
        )
        
        # PASO 2: Esperar carga del panel
        self.log_step(
            "Esperar carga del panel de solicitar",
            lambda: loans_page.esperar_panel_solicitar()
        )
        
        # PASO 3: Seleccionar cuenta
        self.log_step(
            f"Seleccionar cuenta {cuenta_numero} ({cuenta_tipo})",
            lambda: loans_page.seleccionar_cuenta(
                numero_cuenta=cuenta_numero,
                label_parcial=cuenta_tipo
            )
        )
        
        # PASO 4: Verificar mensaje
        def verificar_mensaje():
            mensaje = loans_page.obtener_mensaje_solicitud()
            assert mensaje_esperado.lower() in mensaje.lower(), \
                f"Mensaje esperado '{mensaje_esperado}' no encontrado. Obtenido: '{mensaje}'"
        
        self.log_step(
            "Verificar mensaje de solicitud en curso",
            verificar_mensaje
        )
        
        # PASO 5: Validar tabla visible
        self.log_step(
            "Validar tabla de solicitudes visible",
            lambda: loans_page.esperar_tabla_solicitudes()
        )
```

#### 3.2 Archivo de Datos (YAML)

```yaml
# data/loans/loans_solicitud.yaml
cuenta_con_solicitud:
  numero: "001-1-008326-5"
  tipo: "CAJA DE AHORRO PESOS"

mensajes:
  solicitud_en_curso: "Usted posee una solicitud en curso"
```

#### 📝 Checklist del Test
- [ ] 4 marks obligatorios (@pytest.mark.banco_patagonia, @pytest.mark.{ambiente}, @pytest.mark.{funcionalidad}, @pytest.mark.{caso})
- [ ] Hereda de `TestBase`
- [ ] Docstring descriptivo con precondiciones y pasos
- [ ] Uso de `log_step()` para cada acción
- [ ] Datos parametrizados desde YAML/JSON
- [ ] Assertions descriptivas
- [ ] NO usar selectores directamente (solo a través de Page Objects)

---

### Fase 4: Ejecución y Troubleshooting

#### 4.1 Primera Ejecución
```bash
python -m pytest -k nombre_del_test -v -s
```

#### 4.2 Análisis de Errores

**Flujo de troubleshooting:**

```
¿El test falló?
    │
    ├── TimeoutError en click/wait
    │   ├── ¿Selector correcto?
    │   │   └── Verificar con MCP Server
    │   ├── ¿Timing correcto?
    │   │   └── Agregar wait_for(state="visible")
    │   └── ¿Interacción previa necesaria?
    │       └── Agregar click antes de esperar
    │
    ├── Strict mode violation
    │   ├── ¿Múltiples elementos?
    │   │   ├── Agregar más especificidad al XPath
    │   │   └── Usar .first o .nth() si es válido
    │   └── ¿Cero elementos?
    │       └── Verificar timing de carga
    │
    ├── AssertionError
    │   ├── ¿Datos incorrectos?
    │   │   └── Revisar YAML/JSON
    │   ├── ¿Selector obtiene elemento incorrecto?
    │   │   └── Refinar XPath
    │   └── ¿Condición de espera inadecuada?
    │       └── Usar wait_for_function
    │
    └── ValueError en selección
        ├── ¿Value no coincide?
        │   └── Implementar fallback por label
        └── ¿Opciones no cargadas?
            └── Agregar wait_for_function antes
```

#### 4.3 Iteración de Fixes

**Registro de cambios (ejemplo real):**

| Iteración | Error | Fix Aplicado | Resultado |
|-----------|-------|--------------|-----------|
| 0 | TypeError: string indices must be integers | Reestructurar YAML con dict anidados | ✅ Resuelto |
| 1 | KeyError: 'numero' al acceder datos | Sincronizar claves entre YAML y código | ✅ Resuelto |
| 2 | Timeout en linkPrestamosSolicitud | Cambiar hover() por click() + wait_for() | ✅ Resuelto |
| 3 | Strict mode en mensaje (2 elementos) | Agregar tableAvisoSolicitudEnCurso a XPath | ✅ Resuelto |
| 4 | Select sin opciones válidas | Agregar wait_for_function verificando options | ✅ Resuelto |
| 5 | Cuenta no encontrada por value | Implementar fallback por label_parcial | ✅ Resuelto |
| 6 | Strict mode en tabla (0 elementos) | Esperar primera fila con .first | ✅ Resuelto |
| 7 | DeprecationWarning datetime | Reemplazar utcnow() por now(timezone.utc) | ✅ Resuelto |

---

### Fase 5: Validación Final

#### 5.1 Ejecución Limpia
```bash
python -m pytest -k nombre_del_test -v
```

**Resultado esperado:**
```
tests/test_loans_solicitud.py::TestPrestamosSolicitudesExistentes::test_solicitud_en_curso_visible_en_historial PASSED [100%]

========================== 1 passed in XX.XXs ===========================
```

#### 5.2 Checklist de Validación
- [ ] Test pasa consistentemente (ejecutar 3 veces)
- [ ] Sin warnings de deprecación
- [ ] Tiempo de ejecución razonable (< 2 minutos)
- [ ] Screenshots capturados en reports/screenshots/
- [ ] JSON report generado en reports/
- [ ] Logs descriptivos en cada paso
- [ ] Sin errores en consola del navegador (si aplica)

---

## ✅ Checklist de Troubleshooting

### Cuando un test falla, verificar en orden:

#### 1. Selectores
- [ ] ¿Selector validado con Playwright MCP Server?
- [ ] ¿Selector único (no viola strict mode)?
- [ ] ¿Selector apunta al elemento correcto?
- [ ] ¿Elemento está en iframe? (requiere frame_locator)

#### 2. Timing
- [ ] ¿Espera explícita antes de interactuar?
- [ ] ¿Timeout suficiente para carga de contenido?
- [ ] ¿Condición de espera correcta? (visible vs attached vs contenido)
- [ ] ¿Elementos dinámicos completamente cargados?

#### 3. Interacciones
- [ ] ¿Elemento clickeable? (no cubierto por otro elemento)
- [ ] ¿Dropdown tiene opciones cargadas?
- [ ] ¿Menú desplegable requiere activación previa?
- [ ] ¿Elemento requiere scroll para ser visible?

#### 4. Datos
- [ ] ¿Datos de prueba correctos en YAML/JSON?
- [ ] ¿Parametrización aplicada correctamente?
- [ ] ¿Cuenta/usuario tiene el estado esperado?
- [ ] ¿Ambiente correcto (dev/qa/prod)?

#### 5. Page Objects
- [ ] ¿Page Object existe y está actualizado?
- [ ] ¿Métodos reutilizables implementados?
- [ ] ¿Manejo de errores descriptivos?
- [ ] ¿Documentación clara?

#### 6. Test Structure
- [ ] ¿4 marks obligatorios presentes?
- [ ] ¿Hereda de TestBase?
- [ ] ¿log_step() en cada paso?
- [ ] ¿Assertions descriptivas?

---

## 🎓 Lecciones Aprendidas

### DO's ✅

1. **SIEMPRE explorar con Playwright MCP Server antes de codificar**
   - Reproduce el flujo completo manualmente
   - Valida cada selector antes de agregarlo al código
   - Toma screenshots en cada paso

2. **Usar waits explícitos y específicos**
   - `wait_for(state="visible")` para elementos que deben aparecer
   - `wait_for_function()` para condiciones complejas (contenido cargado)
   - Aumentar timeouts para contenido dinámico (15-30 segundos)

3. **Implementar estrategias de fallback**
   - Intentar selección por value, luego por label
   - Buscar texto parcial si texto completo no coincide
   - Proveer mensajes de error con opciones disponibles

4. **Selectores específicos y únicos**
   - Agregar múltiples niveles de jerarquía en XPath
   - Usar IDs únicos cuando estén disponibles
   - Validar unicidad con MCP Server (count = 1)

5. **Documentar y estructurar claramente**
   - Docstrings en todos los métodos públicos
   - Comentarios explicando estrategias no obvias
   - Separar selectores de lógica

6. **Reutilizar antes de crear**
   - Buscar Page Objects existentes
   - Extender métodos en lugar de duplicar
   - Mantener DRY (Don't Repeat Yourself)

### DON'Ts ❌

1. **NO usar selectores directamente en tests**
   - ❌ `page.locator("//button[@id='submit']").click()`
   - ✅ `page_object.hacer_click_submit()`

2. **NO asumir timing - siempre esperar explícitamente**
   - ❌ `element.click()` sin verificar visibilidad
   - ✅ `element.wait_for(state="visible"); element.click()`

3. **NO usar hover() para menús desplegables**
   - ❌ `menu.hover(); submenu.click()`
   - ✅ `menu.click(); submenu.wait_for(state="visible"); submenu.click()`

4. **NO hardcodear datos en tests**
   - ❌ `assert "Solicitud en curso" in mensaje`
   - ✅ `assert loans_data["mensajes"]["solicitud_en_curso"] in mensaje`

5. **NO ignorar warnings de deprecación**
   - ❌ Dejar `datetime.utcnow()` con warnings
   - ✅ Reemplazar por `datetime.now(timezone.utc)`

6. **NO crear tests sin exploración previa**
   - ❌ Codificar selectores desde inspección de elementos
   - ✅ Validar flujo completo con MCP Server primero

7. **NO usar selectores frágiles**
   - ❌ `//div[3]/p[2]/span[1]` (selectores por posición)
   - ✅ `//div[@id='result']//span[@class='message']` (selectores semánticos)

---

## 🔍 Debugging Tips

### Capturar Estado del DOM
```python
# En Page Object o test, agregar temporalmente:
html = self.page.content()
with open("debug_dom.html", "w", encoding="utf-8") as f:
    f.write(html)
```

### Contar Elementos Coincidentes
```python
# Verificar cuántos elementos coinciden con selector
count = self.page.locator(SELECTOR).count()
print(f"Elementos encontrados: {count}")
```

### Inspeccionar Opciones de Dropdown
```python
# Listar todas las opciones del select
select = self.page.locator("//select[@id='NroCuenta']")
options = select.locator("option").all()
for opt in options:
    print(f"Value: {opt.get_attribute('value')} - Text: {opt.text_content()}")
```

### Verificar Estado de Elemento
```python
# Chequear múltiples propiedades
element = self.page.locator(SELECTOR)
print(f"Visible: {element.is_visible()}")
print(f"Enabled: {element.is_enabled()}")
print(f"Attached: {element.count() > 0}")
```

### Pausar Ejecución para Inspección Manual
```python
# Solo para debugging - REMOVER antes de commit
self.page.pause()  # Abre Playwright Inspector
```

---

## 📊 Métricas de Éxito

### Test Exitoso
- ✅ Pasa consistentemente (3/3 ejecuciones)
- ✅ Sin warnings
- ✅ Tiempo < 2 minutos
- ✅ Screenshots capturados
- ✅ Logs descriptivos
- ✅ JSON report generado

### Code Quality
- ✅ Page Objects reutilizables
- ✅ Selectores validados con MCP Server
- ✅ Manejo de errores robusto
- ✅ Documentación completa
- ✅ Estrategias de fallback implementadas
- ✅ Sin código duplicado

---

## 🚀 Template para Nueva Migración

### 1. Exploración
```bash
# Iniciar Playwright MCP Server
# Reproducir flujo manualmente
# Documentar selectores en tabla
```

### 2. Page Object
```python
# pages/Module/ModulePage.py
from pages.BasePage import BasePage
from playwright.sync_api import expect

class ModulePage(BasePage):
    # SELECTORES
    ELEMENTO_1 = "//xpath/validado"
    
    # ESPERAS
    def esperar_elemento(self):
        pass
    
    # ACCIONES
    def realizar_accion(self):
        pass
    
    # VERIFICACIONES
    def verificar_estado(self):
        pass
```

### 3. Test
```python
# tests/test_module.py
import pytest
from tests.TestBase import TestBase

@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.funcionalidad
@pytest.mark.caso_especifico
class TestModule(TestBase):
    def test_caso(self, logged_browser):
        """Descripción del test."""
        # Implementación con log_step()
        pass
```

### 4. Datos
```yaml
# data/module/data.yaml
elemento:
  propiedad: "valor"
```

### 5. Ejecución
```bash
python -m pytest -k test_nombre -v -s
```

---

## 📞 Soporte

### Recursos
- **Documentación Playwright**: https://playwright.dev/python/
- **Prompts del proyecto**: `.github/prompts/`
- **Ejemplos**: `tests/` y `pages/`

### Troubleshooting Escalation
1. Revisar esta guía
2. Consultar `playwright-mcp-server.prompt.md`
3. Consultar `page-object-model.prompt.md`
4. Revisar tests similares existentes
5. Debuggear con Playwright Inspector

---

## 📝 Historial de Revisiones

| Versión | Fecha | Cambios |
|---------|-------|---------|
| 1.0 | 2025-11-05 | Documento inicial basado en migración test_loans_solicitud |

---

**Fin del documento**
