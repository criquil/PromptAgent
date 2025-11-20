# Page Object Model (POM) - Guía Completa V3

## 📋 Tabla de Contenido
1. [¿Qué es el Page Object Model?](#qué-es-el-page-object-model)
2. [Estructura POM Simplificada](#estructura-pom-simplificada)
3. [BasePage - Clase Base](#basepage---clase-base)
4. [Creación de Page Objects](#creación-de-page-objects)
5. [Buenas Prácticas](#buenas-prácticas)
6. [Reutilización de Page Objects](#reutilización-de-page-objects)
7. [Integración con Tests](#integración-con-tests)
8. [Validación con Playwright MCP Server](#validación-con-playwright-mcp-server)
9. [Migración a Estructura POM](#migración-a-estructura-pom)
10. [Estructura del Proyecto](#estructura-del-proyecto)

---

## ¿Qué es el Page Object Model?

**Page Object Model (POM)** es un patrón de diseño que crea una capa de abstracción entre los tests y la interfaz de usuario. Cada página de la aplicación se representa como una clase que encapsula:

- **Selectores (locators)**: Elementos de la UI
- **Métodos de acción**: Interacciones con la página
- **Métodos de verificación**: Validaciones de estado

### Beneficios del POM:
- ✅ **Mantenibilidad**: Cambios en la UI solo afectan a los Page Objects, no a los tests
- ✅ **Reutilización**: Un método puede usarse en múltiples tests
- ✅ **Legibilidad**: Tests expresivos y de alto nivel
- ✅ **Separación de responsabilidades**: Lógica de UI separada de lógica de tests

---

## Estructura POM Simplificada

Este proyecto utiliza una **estructura POM simplificada** con las siguientes características:

### 🎯 Principio Fundamental: Una Clase por Página

```
/pages
  BasePage.py              ← Clase base con métodos comunes
  /Login
    LoginPage.py           ← Una clase para página de Login
  /Dashboard
    DashboardPage.py       ← Una clase para Dashboard
  /Transferencias
    TransferenciasPage.py  ← Una clase para Transferencias
  /PagoServicios
    PagoServiciosPage.py   ← Una clase para Pago de Servicios
```

### 📐 Arquitectura de Clases

```python
BasePage
   ↓ hereda
LoginPage, DashboardPage, TransferenciasPage, etc.
```

### 🔑 Características Clave:

1. **Selectores como atributos de clase**: Definidos al inicio, fáciles de mantener
2. **Métodos de acción**: Operaciones que se pueden realizar en la página
3. **Herencia de BasePage**: Reutiliza funcionalidades comunes
4. **Una responsabilidad por clase**: Cada clase representa una página/módulo

---

## BasePage - Clase Base

`BasePage` es la clase padre que contiene métodos comunes utilizados por todos los Page Objects.

### Estructura de BasePage:

```python
class BasePage:
    """Clase base para todos los Page Objects"""
    
    def __init__(self, page):
        """
        Inicializa el Page Object con la instancia de Playwright page
        
        Args:
            page: Instancia de Playwright page
        """
        self.page = page
    
    # Métodos comunes de navegación
    def navegar(self, url):
        """Navega a la URL especificada"""
        self.page.goto(url)
    
    # Métodos comunes de espera
    def esperar_elemento(self, selector, timeout=30000):
        """Espera a que un elemento sea visible"""
        self.page.wait_for_selector(selector, timeout=timeout)
    
    # Métodos comunes de interacción
    def hacer_click(self, selector):
        """Hace click en un elemento"""
        self.page.locator(selector).click()
    
    def llenar_campo(self, selector, texto):
        """Llena un campo de texto"""
        self.page.locator(selector).fill(texto)
    
    # Métodos comunes de verificación
    def elemento_visible(self, selector):
        """Verifica si un elemento es visible"""
        return self.page.locator(selector).is_visible()
    
    def obtener_texto(self, selector):
        """Obtiene el texto de un elemento"""
        return self.page.locator(selector).text_content()
```

---

## Creación de Page Objects

### Paso 1: Definir la Clase

Cada Page Object hereda de `BasePage`:

```python
from pages.BasePage import BasePage

class LoginPage(BasePage):
    """Página de inicio de sesión del Banco Patagonia"""
    
    def __init__(self, page):
        super().__init__(page)
```

### Paso 2: Definir Selectores como Atributos de Clase

**🔴 VALIDACIÓN OBLIGATORIA CON MCP SERVER:**

**ANTES de definir CUALQUIER selector, DEBES:**

1. **Verificar MCP Server instalado (PRIMERO):**
   ```bash
   # Chequear si ya está instalado
   npx playwright --version
   
   # Si muestra versión → Ya está instalado ✅
   # Si muestra error → Instalar (ver playwright-mcp-server.prompt.md)
   ```

2. **Explorar con MCP Server:**
   ```python
   # Usar herramientas MCP para navegación y exploración
   mcp_microsoft_pla_browser_navigate("https://url-pagina")
   mcp_microsoft_pla_browser_snapshot()  # Capturar estructura
   ```

3. **Inspeccionar elementos REALES:**
   ```python
   # Usar evaluate para descubrir IDs/selectores reales
   mcp_microsoft_pla_browser_evaluate(
       element="Botón Continuar",
       function="""() => {
           const button = document.querySelector('button');
           return {
               id: button.id,              // ID REAL
               className: button.className,
               outerHTML: button.outerHTML
           };
       }"""
   )
   ```

4. **Documentar validación:**
   ```python
   class LoginPage(BasePage):
       """
       Page Object para login
       
       ✅ Selectores validados con Playwright MCP Server: 2025-11-11
       URL: https://ebankempresastest.bancopatagonia.net.ar/login
       Validador: [tu nombre]
       """
       # Selectores validados (MAYÚSCULAS)
       BTN_CONTINUAR = "xpath=//button[@id='login']"  # ✅ ID real: 'login' (validado con MCP)
   ```

### ⚠️ ERROR COMÚN: Asumir Selectores Sin Validar

**❌ NO HACER:**
```python
class LoginPage(BasePage):
    # ❌ Selectores asumidos sin validar
    BTN_CONTINUAR = "xpath=//button[@id='btnContinuar']"  # ¿Existe realmente?
    INPUT_PASSWORD = "xpath=//*[@id='password']"          # ¿ID correcto?
```

**Consecuencia:** Tests fallan con TimeoutError, horas de debugging perdidas.

**✅ SÍ HACER:**
```python
class LoginPage(BasePage):
    """
    Selectores validados con MCP Server: 2025-11-11
    """
    # ✅ Selectores probados con MCP Server
    BTN_CONTINUAR = "xpath=//button[@id='login']"         # Validado con mcp_browser_evaluate
    INPUT_PASSWORD = "xpath=//*[@id='textFieldPassword']" # Validado con mcp_browser_evaluate
```

**Resultado:** Tests funcionan desde la primera ejecución.

---

### Paso 2 (Continuación): Definir Selectores como Atributos de Clase

Los selectores se definen como **constantes de clase** al inicio:

```python
class LoginPage(BasePage):
    """Página de inicio de sesión"""
    
    # ==========================================
    # SELECTORES - Definidos como atributos
    # ==========================================
    INPUT_USERNAME = "xpath=//*[@id='username']"
    INPUT_PASSWORD = "xpath=//*[@name='password']"
    BTN_LOGIN = "xpath=//*[@id='login-form']//button[@type='submit']"
    LBL_BIENVENIDA = "xpath=//*[@class='welcome-message']"
    MSG_ERROR = "xpath=//*[@class='error-message']"
    
    def __init__(self, page):
        super().__init__(page)
```

**Ventajas de este enfoque:**
- ✅ Selectores centralizados y fáciles de encontrar
- ✅ Un solo lugar para actualizar si cambia la UI
- ✅ Nombres descriptivos (convención: MAYÚSCULAS)
- ✅ Validados con Playwright MCP Server antes de definir

### Paso 3: Implementar Métodos de Acción

Métodos que representan **acciones del usuario**:

```python
class LoginPage(BasePage):
    # ... selectores ...
    
    # ==========================================
    # MÉTODOS DE ACCIÓN
    # ==========================================
    
    def navegar(self):
        """Navega a la página de login"""
        self.page.goto("https://banco.patagonia.com.ar/login")
    
    def ingresar_usuario(self, usuario):
        """
        Ingresa el nombre de usuario en el campo correspondiente
        
        Args:
            usuario (str): Nombre de usuario
        """
        self.page.locator(self.INPUT_USERNAME).fill(usuario)
    
    def ingresar_password(self, password):
        """
        Ingresa la contraseña en el campo correspondiente
        
        Args:
            password (str): Contraseña del usuario
        """
        self.page.locator(self.INPUT_PASSWORD).fill(password)
    
    def hacer_click_login(self):
        """Hace click en el botón de login"""
        self.page.locator(self.BTN_LOGIN).click()
    
    def login(self, usuario, password):
        """
        Realiza el proceso completo de login
        
        Args:
            usuario (str): Nombre de usuario
            password (str): Contraseña
        """
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_click_login()
```

### Paso 4: Implementar Métodos de Verificación

Métodos que **validan el estado** de la página:

```python
class LoginPage(BasePage):
    # ... selectores y métodos de acción ...
    
    # ==========================================
    # MÉTODOS DE VERIFICACIÓN
    # ==========================================
    
    def verificar_login_exitoso(self):
        """
        Verifica que el login fue exitoso
        
        Returns:
            bool: True si el login fue exitoso
        """
        return self.page.locator(self.LBL_BIENVENIDA).is_visible()
    
    def verificar_error(self, mensaje_esperado):
        """
        Verifica que se muestre un mensaje de error específico
        
        Args:
            mensaje_esperado (str): Mensaje de error esperado
            
        Raises:
            AssertionError: Si el mensaje no coincide
        """
        mensaje_actual = self.page.locator(self.MSG_ERROR).text_content()
        assert mensaje_esperado in mensaje_actual, \
            f"Error esperado: '{mensaje_esperado}', Error actual: '{mensaje_actual}'"
    
    def obtener_mensaje_error(self):
        """
        Obtiene el mensaje de error mostrado
        
        Returns:
            str: Texto del mensaje de error
        """
        return self.page.locator(self.MSG_ERROR).text_content()
```

---

## Buenas Prácticas

### ✅ DO - Hacer

#### 1. Definir selectores como atributos de clase
```python
# ✅ CORRECTO
class LoginPage(BasePage):
    INPUT_USERNAME = "xpath=//*[@id='username']"
    INPUT_PASSWORD = "xpath=//*[@name='password']"
```

#### 2. Usar nombres descriptivos y significativos
```python
# ✅ CORRECTO
BTN_CONFIRMAR_TRANSFERENCIA = "xpath=//button[@id='confirm-transfer']"
LBL_SALDO_DISPONIBLE = "xpath=//*[@class='balance-available']"

# ❌ INCORRECTO
BUTTON1 = "xpath=//button"
LABEL = "xpath=//*[@class='balance']"
```

#### 3. Agrupar selectores por sección/funcionalidad
```python
class TransferenciasPage(BasePage):
    # Selectores de formulario
    INPUT_CUENTA_DESTINO = "xpath=//*[@id='cuenta-destino']"
    INPUT_MONTO = "xpath=//*[@id='monto']"
    INPUT_CONCEPTO = "xpath=//*[@id='concepto']"
    
    # Selectores de botones
    BTN_CONTINUAR = "xpath=//button[@id='continuar']"
    BTN_CONFIRMAR = "xpath=//button[@id='confirmar']"
    BTN_CANCELAR = "xpath=//button[@id='cancelar']"
    
    # Selectores de mensajes
    MSG_EXITO = "xpath=//*[@class='mensaje-exito']"
    MSG_ERROR = "xpath=//*[@class='mensaje-error']"
```

#### 4. Métodos atómicos (una acción por método)
```python
# ✅ CORRECTO - Métodos específicos
def ingresar_cuenta_destino(self, cuenta):
    self.page.locator(self.INPUT_CUENTA_DESTINO).fill(cuenta)

def ingresar_monto(self, monto):
    self.page.locator(self.INPUT_MONTO).fill(str(monto))

def hacer_click_confirmar(self):
    self.page.locator(self.BTN_CONFIRMAR).click()

# También está bien tener un método que combine acciones comunes
def completar_transferencia(self, cuenta, monto, concepto):
    """Completa todos los campos de transferencia"""
    self.ingresar_cuenta_destino(cuenta)
    self.ingresar_monto(monto)
    self.ingresar_concepto(concepto)
```

#### 5. Documentar todos los métodos públicos
```python
def verificar_saldo_disponible(self, saldo_esperado):
    """
    Verifica que el saldo disponible coincida con el esperado
    
    Args:
        saldo_esperado (float): Saldo esperado en pesos argentinos
        
    Returns:
        bool: True si el saldo coincide
        
    Raises:
        AssertionError: Si los saldos no coinciden
    """
    saldo_actual = self.obtener_saldo_disponible()
    assert saldo_actual == saldo_esperado, \
        f"Saldo esperado: ${saldo_esperado}, Saldo actual: ${saldo_actual}"
```

#### 6. Validar selectores con Playwright MCP Server
```python
# ANTES de definir selectores en el Page Object:
# 1. Iniciar Playwright MCP Server
# 2. Navegar a la página
# 3. Capturar selector real con las herramientas del MCP
# 4. Validar que el selector funciona
# 5. Copiar selector VALIDADO al Page Object

# ✅ Selector validado con MCP
INPUT_USERNAME = "xpath=//*[@id='username']"  # ← Validado con MCP Server
```

### ❌ DON'T - No Hacer

#### 1. No usar selectores directamente en tests
```python
# ❌ INCORRECTO - Selector directo en test
def test_login(self, page):
    page.locator("xpath=//*[@id='username']").fill("usuario")
    
# ✅ CORRECTO - Usar Page Object
def test_login(self, page):
    login_page = LoginPage(page)
    login_page.ingresar_usuario("usuario")
```

#### 2. No duplicar selectores en múltiples Page Objects
```python
# ❌ INCORRECTO - Selector duplicado
class LoginPage(BasePage):
    BTN_SALIR = "xpath=//button[@id='logout']"

class DashboardPage(BasePage):
    BTN_SALIR = "xpath=//button[@id='logout']"  # Duplicado

# ✅ CORRECTO - Selector en BasePage o en un componente compartido
class BasePage:
    BTN_SALIR = "xpath=//button[@id='logout']"  # Común a todas las páginas
```

#### 3. No incluir lógica de assertions en métodos de acción
```python
# ❌ INCORRECTO - Assertion en método de acción
def ingresar_usuario(self, usuario):
    self.page.locator(self.INPUT_USERNAME).fill(usuario)
    assert self.page.locator(self.INPUT_USERNAME).input_value() == usuario

# ✅ CORRECTO - Separar acción y verificación
def ingresar_usuario(self, usuario):
    self.page.locator(self.INPUT_USERNAME).fill(usuario)

def verificar_usuario_ingresado(self, usuario_esperado):
    usuario_actual = self.page.locator(self.INPUT_USERNAME).input_value()
    assert usuario_actual == usuario_esperado
```

#### 4. No hardcodear datos de prueba en Page Objects
```python
# ❌ INCORRECTO - Datos hardcodeados
def login_admin(self):
    self.ingresar_usuario("admin")
    self.ingresar_password("admin123")
    self.hacer_click_login()

# ✅ CORRECTO - Recibir datos como parámetros
def login(self, usuario, password):
    self.ingresar_usuario(usuario)
    self.ingresar_password(password)
    self.hacer_click_login()
```

#### 5. No crear Page Objects sin validar con Playwright MCP Server
```python
# ❌ PROHIBIDO - Crear selectores sin validar
# Copiar selectores de documentación antigua
# Asumir que un selector funciona sin probarlo

# ✅ OBLIGATORIO - Validar TODOS los selectores
# 1. Iniciar Playwright MCP Server
# 2. Navegar y capturar selector real
# 3. Validar que funciona
# 4. Definir en Page Object
```

---

## Reutilización de Page Objects

### 🔍 Buscar antes de Crear

**ANTES de crear un nuevo Page Object o método, siempre BUSCAR si ya existe:**

```bash
# Buscar Page Objects existentes
ls pages/*/*.py

# Buscar métodos específicos
grep -r "def login" pages/
grep -r "def ingresar_usuario" pages/
```

### 📋 Checklist de Reutilización

Antes de crear un Page Object nuevo:

- [ ] ¿Ya existe un Page Object para esta página/módulo?
- [ ] ¿El método que necesito ya está implementado?
- [ ] ¿Los selectores que necesito ya están definidos?
- [ ] ¿Validé con Playwright MCP Server que los selectores existentes siguen funcionando?
- [ ] ¿Puedo extender un Page Object existente en lugar de crear uno nuevo?

### Ejemplo de Reutilización:

```python
# Ya existe LoginPage con método login()
# ✅ REUTILIZAR en múltiples tests

@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.login
@pytest.mark.login_exitoso
class TestLoginExitoso(TestBase):
    def test_login_credenciales_validas(self, page):
        login_page = LoginPage(page)  # ← Reutilizar Page Object
        usuario = self.data_loader.get_data('usuarios', 'valido')
        
        self.log_step("navegar_a_login", lambda: login_page.navegar())
        self.log_step("realizar_login", lambda: login_page.login(
            usuario['username'], 
            usuario['password']
        ))  # ← Reutilizar método login()

@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.login
@pytest.mark.login_credenciales_invalidas
class TestLoginInvalido(TestBase):
    def test_login_credenciales_invalidas(self, page):
        login_page = LoginPage(page)  # ← Mismo Page Object
        usuario = self.data_loader.get_data('usuarios', 'invalido')
        
        self.log_step("navegar_a_login", lambda: login_page.navegar())
        self.log_step("realizar_login", lambda: login_page.login(
            usuario['username'], 
            usuario['password']
        ))  # ← Mismo método login()
        self.log_step("verificar_error", lambda: login_page.verificar_error(
            "Credenciales inválidas"
        ))
```

---

## Integración con Tests

### Flujo de Uso en Tests

```python
from tests.TestBase import TestBase
from pages.Login.LoginPage import LoginPage
from pages.Dashboard.DashboardPage import DashboardPage
import pytest

@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.dashboard
@pytest.mark.dashboard_navegacion
class TestDashboard(TestBase):
    """Tests de navegación en Dashboard"""
    
    def test_navegacion_a_transferencias(self, page):
        """Verificar navegación desde Dashboard a Transferencias"""
        # Arrange - Preparar Page Objects
        login_page = LoginPage(page)
        dashboard_page = DashboardPage(page)
        usuario = self.data_loader.get_data('usuarios', 'valido')
        
        # Act - Ejecutar acciones usando Page Objects
        self.log_step(
            "navegar_a_login",
            lambda: login_page.navegar(),
            capture_screenshot=True
        )
        
        self.log_step(
            "realizar_login",
            lambda: login_page.login(usuario['username'], usuario['password']),
            capture_screenshot=False
        )
        
        self.log_step(
            "navegar_a_transferencias",
            lambda: dashboard_page.ir_a_transferencias(),
            capture_screenshot=True
        )
        
        # Assert - Verificar usando Page Objects
        self.log_step(
            "verificar_seccion_transferencias",
            lambda: dashboard_page.verificar_en_transferencias(),
            capture_screenshot=True
        )
```

### Ventajas de esta Integración:

✅ **Tests legibles**: Se lee como lenguaje natural
✅ **Tests mantenibles**: Cambios en UI solo afectan a Page Objects
✅ **Tests reutilizables**: Mismos Page Objects en múltiples tests
✅ **Separación clara**: Tests (QUÉ) vs Page Objects (CÓMO)

---

## Validación con Playwright MCP Server

### 🚨 REGLA CRÍTICA: Validar TODOS los Selectores

**NUNCA crear o modificar selectores sin validarlos con Playwright MCP Server.**

### Proceso de Validación:

#### 1️⃣ Iniciar Playwright MCP Server
```python
# En Copilot, iniciar el servidor MCP
playwright_mcp_server.start()
```

#### 2️⃣ Navegar a la Página
```python
# Navegar a la funcionalidad objetivo
playwright_mcp_server.navigate("https://banco.patagonia.com.ar/login")
```

#### 3️⃣ Capturar Selectores Reales
```python
# Usar herramientas del MCP para capturar selectores
# Validar que el selector encuentra el elemento correcto
```

#### 4️⃣ Validar Funcionalidad
```python
# Probar interacciones:
# - Fill, click, is_visible, text_content, etc.
# Asegurar que el selector es robusto y estable
```

#### 5️⃣ Documentar en Page Object
```python
class LoginPage(BasePage):
    # Selector validado con Playwright MCP Server el 2025-11-05
    INPUT_USERNAME = "xpath=//*[@id='username']"
```

### Ejemplo Completo de Validación:

```python
# ============================================
# PROCESO DE VALIDACIÓN CON MCP
# ============================================

# Paso 1: Explorar página con MCP
playwright_mcp_server.start()
playwright_mcp_server.navigate("https://banco.patagonia.com.ar/login")

# Paso 2: Identificar selectores reales
# (Usar herramientas de MCP para capturar)
# Selector encontrado: xpath=//*[@id='username']

# Paso 3: Validar que funciona
playwright_mcp_server.fill("xpath=//*[@id='username']", "test_user")
# ✅ Funciona correctamente

# Paso 4: Definir en Page Object
class LoginPage(BasePage):
    # ✅ Selector VALIDADO con Playwright MCP Server
    INPUT_USERNAME = "xpath=//*[@id='username']"
    
    def ingresar_usuario(self, usuario):
        self.page.locator(self.INPUT_USERNAME).fill(usuario)
```

---

## 📊 Ejemplo Completo de Page Object

```python
from pages.BasePage import BasePage

class TransferenciasPage(BasePage):
    """
    Page Object para la funcionalidad de Transferencias
    Validado con Playwright MCP Server: 2025-11-05
    """
    
    # ==========================================
    # SELECTORES - Formulario de Transferencia
    # ==========================================
    SELECT_CUENTA_ORIGEN = "xpath=//*[@id='cuenta-origen']"
    INPUT_CUENTA_DESTINO = "xpath=//*[@id='cuenta-destino']"
    INPUT_CBU_DESTINO = "xpath=//*[@id='cbu-destino']"
    INPUT_MONTO = "xpath=//*[@id='monto']"
    INPUT_CONCEPTO = "xpath=//*[@id='concepto']"
    
    # Selectores - Botones
    BTN_CONTINUAR = "xpath=//button[@id='btn-continuar']"
    BTN_CONFIRMAR = "xpath=//button[@id='btn-confirmar']"
    BTN_CANCELAR = "xpath=//button[@id='btn-cancelar']"
    BTN_VOLVER = "xpath=//button[@id='btn-volver']"
    
    # Selectores - Mensajes y Validaciones
    LBL_SALDO_DISPONIBLE = "xpath=//*[@class='saldo-disponible']"
    MSG_EXITO = "xpath=//*[@class='mensaje-exito']"
    MSG_ERROR = "xpath=//*[@class='mensaje-error']"
    MSG_SALDO_INSUFICIENTE = "xpath=//*[@class='saldo-insuficiente']"
    
    # Selectores - Modal de Confirmación
    MODAL_CONFIRMACION = "xpath=//*[@id='modal-confirmacion']"
    LBL_CONFIRMACION_MONTO = "xpath=//*[@id='confirmacion-monto']"
    LBL_CONFIRMACION_DESTINO = "xpath=//*[@id='confirmacion-destino']"
    
    def __init__(self, page):
        """
        Inicializa el Page Object de Transferencias
        
        Args:
            page: Instancia de Playwright page
        """
        super().__init__(page)
    
    # ==========================================
    # MÉTODOS DE ACCIÓN - Completar Formulario
    # ==========================================
    
    def seleccionar_cuenta_origen(self, numero_cuenta):
        """
        Selecciona la cuenta de origen de la transferencia
        
        Args:
            numero_cuenta (str): Número de cuenta origen
        """
        self.page.locator(self.SELECT_CUENTA_ORIGEN).select_option(numero_cuenta)
    
    def ingresar_cuenta_destino(self, numero_cuenta):
        """
        Ingresa el número de cuenta destino
        
        Args:
            numero_cuenta (str): Número de cuenta destino
        """
        self.page.locator(self.INPUT_CUENTA_DESTINO).fill(numero_cuenta)
    
    def ingresar_cbu_destino(self, cbu):
        """
        Ingresa el CBU de la cuenta destino
        
        Args:
            cbu (str): CBU de 22 dígitos
        """
        self.page.locator(self.INPUT_CBU_DESTINO).fill(cbu)
    
    def ingresar_monto(self, monto):
        """
        Ingresa el monto a transferir
        
        Args:
            monto (float): Monto en pesos argentinos
        """
        self.page.locator(self.INPUT_MONTO).fill(str(monto))
    
    def ingresar_concepto(self, concepto):
        """
        Ingresa el concepto de la transferencia
        
        Args:
            concepto (str): Descripción de la transferencia
        """
        self.page.locator(self.INPUT_CONCEPTO).fill(concepto)
    
    # ==========================================
    # MÉTODOS DE ACCIÓN - Navegación
    # ==========================================
    
    def hacer_click_continuar(self):
        """Hace click en el botón Continuar"""
        self.page.locator(self.BTN_CONTINUAR).click()
    
    def hacer_click_confirmar(self):
        """Hace click en el botón Confirmar en el modal"""
        self.page.locator(self.BTN_CONFIRMAR).click()
    
    def hacer_click_cancelar(self):
        """Hace click en el botón Cancelar"""
        self.page.locator(self.BTN_CANCELAR).click()
    
    def hacer_click_volver(self):
        """Hace click en el botón Volver"""
        self.page.locator(self.BTN_VOLVER).click()
    
    # ==========================================
    # MÉTODOS COMPUESTOS - Flujos Completos
    # ==========================================
    
    def completar_formulario_transferencia(self, datos_transferencia):
        """
        Completa el formulario de transferencia con los datos proporcionados
        
        Args:
            datos_transferencia (dict): Diccionario con datos de transferencia
                - cuenta_origen (str): Número de cuenta origen
                - cuenta_destino (str): Número de cuenta destino
                - monto (float): Monto a transferir
                - concepto (str): Concepto de la transferencia
        """
        self.seleccionar_cuenta_origen(datos_transferencia['cuenta_origen'])
        self.ingresar_cuenta_destino(datos_transferencia['cuenta_destino'])
        self.ingresar_monto(datos_transferencia['monto'])
        self.ingresar_concepto(datos_transferencia['concepto'])
    
    def realizar_transferencia_completa(self, datos_transferencia):
        """
        Realiza el flujo completo de transferencia
        
        Args:
            datos_transferencia (dict): Datos de la transferencia
        """
        self.completar_formulario_transferencia(datos_transferencia)
        self.hacer_click_continuar()
        self.esperar_modal_confirmacion()
        self.hacer_click_confirmar()
    
    # ==========================================
    # MÉTODOS DE VERIFICACIÓN
    # ==========================================
    
    def verificar_transferencia_exitosa(self):
        """
        Verifica que la transferencia se haya realizado exitosamente
        
        Returns:
            bool: True si la transferencia fue exitosa
        """
        return self.page.locator(self.MSG_EXITO).is_visible()
    
    def verificar_error_saldo_insuficiente(self):
        """
        Verifica que se muestre el mensaje de saldo insuficiente
        
        Returns:
            bool: True si se muestra el mensaje
        """
        return self.page.locator(self.MSG_SALDO_INSUFICIENTE).is_visible()
    
    def obtener_saldo_disponible(self):
        """
        Obtiene el saldo disponible mostrado en la página
        
        Returns:
            float: Saldo disponible
        """
        saldo_text = self.page.locator(self.LBL_SALDO_DISPONIBLE).text_content()
        # Extraer número del formato "$1.234,56"
        saldo_limpio = saldo_text.replace('$', '').replace('.', '').replace(',', '.')
        return float(saldo_limpio)
    
    def verificar_modal_confirmacion_visible(self):
        """
        Verifica que el modal de confirmación sea visible
        
        Returns:
            bool: True si el modal es visible
        """
        return self.page.locator(self.MODAL_CONFIRMACION).is_visible()
    
    def esperar_modal_confirmacion(self, timeout=10000):
        """
        Espera a que el modal de confirmación aparezca
        
        Args:
            timeout (int): Tiempo máximo de espera en ms
        """
        self.page.wait_for_selector(self.MODAL_CONFIRMACION, timeout=timeout)
    
    def obtener_mensaje_error(self):
        """
        Obtiene el texto del mensaje de error
        
        Returns:
            str: Mensaje de error mostrado
        """
        return self.page.locator(self.MSG_ERROR).text_content()
    
    def verificar_datos_confirmacion(self, monto_esperado, cuenta_destino_esperada):
        """
        Verifica que los datos en el modal de confirmación sean correctos
        
        Args:
            monto_esperado (float): Monto esperado
            cuenta_destino_esperada (str): Cuenta destino esperada
            
        Raises:
            AssertionError: Si los datos no coinciden
        """
        monto_confirmacion = self.page.locator(self.LBL_CONFIRMACION_MONTO).text_content()
        destino_confirmacion = self.page.locator(self.LBL_CONFIRMACION_DESTINO).text_content()
        
        assert str(monto_esperado) in monto_confirmacion, \
            f"Monto esperado: {monto_esperado}, Monto en confirmación: {monto_confirmacion}"
        assert cuenta_destino_esperada in destino_confirmacion, \
            f"Cuenta esperada: {cuenta_destino_esperada}, Cuenta en confirmación: {destino_confirmacion}"
```

---

## Migración a Estructura POM

### 🔄 Proceso de Migración de Tests Externos

Cuando se proporcionen archivos o sistemas de pruebas externas en la carpeta `/migration`:

#### 1️⃣ Análisis Inicial
```python
# Revisar el código o casos proporcionados
# Entender el flujo completo que describe el código original
# Identificar funcionalidades y selectores utilizados
```

#### 2️⃣ Exploración con Playwright MCP Server (OBLIGATORIO)
```python
# NO migrar "a ciegas" - SIEMPRE explorar primero
playwright_mcp_server.start()
playwright_mcp_server.navigate("URL_objetivo")

# Reproducir completamente el flujo original:
# - Ejecutar cada paso manualmente
# - Identificar diferencias entre lo descrito y el comportamiento real
# - Validar elementos dinámicos y esperas
# - Capturar selectores correctos según estrategia
```

#### 3️⃣ Actualización de Selectores
```python
# ❌ Selectores obsoletos del código original
OLD_SELECTOR = "#submit"

# ✅ Selectores validados con Playwright MCP Server
BTN_SUBMIT = "xpath=//*[@id='submit' and @type='button']"
```

#### 4️⃣ Migración a POM Simplificado

**Antes (código externo):**
```python
# Test con selectores directos
def test_login():
    page.goto("https://ejemplo.com/login")
    page.fill("#username", "usuario")
    page.fill("#password", "pass")
    page.click("#login-btn")
    assert page.is_visible("#welcome")
```

**Después (estructura POM):**
```python
# Page Object
class LoginPage(BasePage):
    INPUT_USERNAME = "xpath=//*[@id='username']"  # Validado con MCP
    INPUT_PASSWORD = "xpath=//*[@id='password']"  # Validado con MCP
    BTN_LOGIN = "xpath=//*[@id='login-btn']"      # Validado con MCP
    LBL_WELCOME = "xpath=//*[@id='welcome']"      # Validado con MCP
    
    def ingresar_usuario(self, usuario):
        self.page.locator(self.INPUT_USERNAME).fill(usuario)
    
    def ingresar_password(self, password):
        self.page.locator(self.INPUT_PASSWORD).fill(password)
    
    def hacer_click_login(self):
        self.page.locator(self.BTN_LOGIN).click()
    
    def verificar_login_exitoso(self):
        return self.page.locator(self.LBL_WELCOME).is_visible()

# Test migrado
@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.login
@pytest.mark.login_exitoso
class TestLogin(TestBase):
    def test_login_exitoso(self, page):
        login_page = LoginPage(page)
        usuario = self.data_loader.get_data('usuarios', 'valido')
        
        self.log_step("navegar_a_login", lambda: login_page.navegar())
        self.log_step("ingresar_credenciales", lambda: login_page.login(
            usuario['username'], 
            usuario['password']
        ))
        self.log_step("verificar_login", lambda: login_page.verificar_login_exitoso())
```

#### 5️⃣ Elementos de la Migración

**Todos los tests migrados DEBEN incluir:**

✅ **Herencia de TestBase**
```python
class TestLoginMigrado(TestBase):  # ← OBLIGATORIO
    pass
```

✅ **Marks obligatorios de pytest**
```python
@pytest.mark.banco_patagonia      # ← OBLIGATORIO
@pytest.mark.qa                   # ← OBLIGATORIO
@pytest.mark.login                # ← OBLIGATORIO
@pytest.mark.login_exitoso        # ← OBLIGATORIO
```

✅ **Logging con log_step**
```python
self.log_step("nombre_paso", lambda: accion(), capture_screenshot=True)
```

✅ **Selectores validados con MCP**
```python
# NO copiar selectores del código viejo sin validar
# SÍ capturar selectores reales con Playwright MCP Server
```

✅ **Esperas explícitas basadas en comportamiento real**
```python
# Basado en exploración con MCP
self.page.wait_for_selector(self.MODAL_CONFIRMACION, timeout=10000)
```

#### 6️⃣ Validación Post-Migración

```python
# Ejecutar test migrado
# Comparar comportamiento con test original
# Documentar cambios significativos
```

### ⚠️ Reglas Críticas de Migración

❌ **PROHIBIDO**:
- Migrar sin explorar con Playwright MCP Server
- Copiar selectores directamente sin validar
- Omitir marks obligatorios
- No heredar de TestBase
- Crear tests adicionales "útiles" durante la migración
- Migrar más tests de los especificados en los archivos

✅ **OBLIGATORIO**:
- Explorar TODA la funcionalidad con MCP Server
- Validar TODOS los selectores
- Incluir marks obligatorios
- Heredar de TestBase
- Implementar logging/reporting
- Solo migrar los tests especificados

### 📋 Checklist de Migración

- [ ] ¿Analicé el código original completamente?
- [ ] ¿Inicié Playwright MCP Server?
- [ ] ¿Reproduje el flujo completo manualmente?
- [ ] ¿Validé todos los selectores con MCP?
- [ ] ¿Actualicé selectores obsoletos?
- [ ] ¿Creé Page Objects siguiendo estructura POM?
- [ ] ¿Tests heredan de TestBase?
- [ ] ¿Incluí los 4 marks obligatorios?
- [ ] ¿Implementé log_step en cada paso?
- [ ] ¿Documenté cambios significativos?
- [ ] ¿Validé que el comportamiento sea idéntico?

---

## Estructura del Proyecto

### 📁 Organización de Carpetas y Archivos

```
/proyecto_qa
├── /pages                          ← Page Objects (POM)
│   ├── BasePage.py                 ← Clase base para todos los PO
│   ├── /Login
│   │   └── LoginPage.py            ← Page Object de Login
│   ├── /Dashboard
│   │   └── DashboardPage.py        ← Page Object de Dashboard
│   ├── /Transferencias
│   │   └── TransferenciasPage.py   ← Page Object de Transferencias
│   └── /PagoServicios
│       └── PagoServiciosPage.py    ← Page Object de Pago de Servicios
│
├── /tests                          ← Tests de Playwright/Pytest
│   ├── TestBase.py                 ← Clase base OBLIGATORIA para tests
│   ├── test_login.py               ← Tests de login
│   ├── test_transferencias.py      ← Tests de transferencias
│   └── test_pago_servicios.py      ← Tests de pago de servicios
│
├── /helpers                        ← Utilidades y helpers
│   └── data_loader.py              ← Carga de datos parametrizados
│
├── /data                           ← Datos de prueba parametrizados
│   ├── usuarios.json               ← Datos de usuarios
│   ├── transferencias.csv          ← Datos de transferencias
│   └── config.yaml                 ← Configuraciones
│
├── /logger                         ← Sistema de logging y reporting
│   ├── logger_module.py            ← Módulo de logging
│   └── reporting.py                ← Generación de reportes
│
├── /reports                        ← Reportes generados automáticamente
│   ├── consolidated_report.html   ← Reporte histórico consolidado
│   ├── consolidated_data.json     ← Datos históricos en JSON
│   ├── 2025-11-03_11-29-24_run_report.html  ← Reporte de corrida individual
│   ├── 2025-11-03_11-29-24_run_report.json  ← Datos de corrida en JSON
│   ├── 2025-11-03_11-29-24_test_login_exitoso.json  ← JSON de test individual
│   └── /screenshots                ← Screenshots automáticos
│       ├── 2025-11-03_11-29-24-856_test_login_exitoso_navegar_a_login_success.png
│       └── 2025-11-03_11-32-15-789_test_transferencia_step_05_FAILED.png
│
├── /cases                          ← Casos de prueba (Excel, documentos)
│   └── casos_transferencias.xlsx   ← Casos en Excel
│
├── /migration                      ← Tests externos a migrar
│   └── tests_legacy.py             ← Tests de sistema legacy
│
├── /config                         ← Configuraciones del proyecto
│   └── pytest.ini                  ← Configuración de pytest
│
└── requirements.txt                ← Dependencias del proyecto
```

### 📝 Convenciones de Nombres

#### Page Objects:
```
{Funcionalidad}Page.py

Ejemplos:
- LoginPage.py
- DashboardPage.py
- TransferenciasPage.py
```

#### Tests:
```
test_{funcionalidad}.py

Ejemplos:
- test_login.py
- test_transferencias.py
- test_pago_servicios.py
```

#### Clases de Test:
```
Test{Funcionalidad}{Caso}

Ejemplos:
- TestLoginExitoso
- TestTransferenciaSaldoInsuficiente
- TestPagoServiciosValido
```

#### Métodos de Test:
```
test_{descripcion_del_caso}

Ejemplos:
- test_login_con_credenciales_validas
- test_transferencia_con_saldo_insuficiente
- test_pago_servicio_exitoso
```

### 🔑 Responsabilidades de Cada Componente

#### `/pages` - Page Objects
- Encapsular selectores de la UI
- Definir métodos de acción (clicks, fills, navigates)
- Definir métodos de verificación (asserts, is_visible)
- Una clase por página/módulo
- Heredar de BasePage

#### `/tests` - Tests
- Implementar casos de prueba
- Heredar OBLIGATORIAMENTE de TestBase
- Usar Page Objects (nunca selectores directos)
- Incluir marks obligatorios
- Implementar logging con log_step
- Patrón Arrange-Act-Assert

#### `/helpers` - Utilidades
- data_loader.py: Cargar datos desde CSV/JSON/YAML
- Funciones reutilizables
- Parsers y transformadores de datos

#### `/data` - Datos Parametrizados
- Usuarios, credenciales (JSON)
- Datos de negocio (CSV)
- Configuraciones (YAML)
- NUNCA hardcodear datos en tests

#### `/logger` - Logging y Reporting
- logger_module.py: Sistema de logging
- reporting.py: Generación de reportes HTML/JSON
- Integrado con TestBase

#### `/reports` - Reportes Generados
- Reporte consolidado histórico
- Reportes por corrida
- JSONs individuales por test
- Screenshots automáticos

#### `/cases` - Casos de Prueba
- Documentos Excel con casos
- Casos manuales a automatizar
- Especificaciones de QA

#### `/migration` - Migración
- Tests legacy a migrar
- Código externo a adaptar
- Debe seguir proceso de migración POM

---

## 🎯 Resumen de Reglas POM

### ✅ OBLIGATORIO:

1. **Todos los Page Objects heredan de `BasePage`**
2. **Selectores como atributos de clase en MAYÚSCULAS**
3. **Validar TODOS los selectores con Playwright MCP Server**
4. **Una clase por página/módulo**
5. **Buscar y reutilizar antes de crear**
6. **Documentar todos los métodos públicos**
7. **Separar métodos de acción y verificación**

### ❌ PROHIBIDO:

1. **Usar selectores directamente en tests**
2. **Crear Page Objects sin validar con MCP**
3. **Duplicar selectores o métodos**
4. **Hardcodear datos de prueba**
5. **Crear métodos que mezclen acción y verificación**
6. **Usar nombres genéricos (page1, button, test)**

---

## 📚 Referencias

- **Playwright MCP Server**: Para validación de selectores
- **TestBase**: Para herencia de tests con logging/reporting
- **Estrategia de Selectores**: Ver `estrategia-selectores.prompt.md`
- **Pytest Marks**: Ver `pytest-marks.prompt.md`
- **Estructura del Proyecto**: Ver `estructura-proyecto.prompt.md`
