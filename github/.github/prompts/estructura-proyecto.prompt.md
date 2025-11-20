# Estructura del Proyecto y Ejemplos de Código V3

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
    
    def test_login_exitoso(self, page):
        """Verificar login con credenciales válidas"""
        # Arrange
        login_page = LoginPage(page)
        usuario = self.data_loader.get_data('usuarios', 'valido')
        
        # Act & Log cada paso
        self.log_step(
            "navegar_a_login",
            lambda: login_page.navegar(),
            capture_screenshot=True  # Screenshot trascendental
        )
        
        self.log_step(
            "ingresar_usuario",
            lambda: login_page.ingresar_usuario(usuario['username']),
            capture_screenshot=False
        )
        
        self.log_step(
            "ingresar_password",
            lambda: login_page.ingresar_password(usuario['password']),
            capture_screenshot=False
        )
        
        self.log_step(
            "click_boton_login",
            lambda: login_page.hacer_click_login(),
            capture_screenshot=True  # Screenshot trascendental
        )
        
        # Assert
        self.log_step(
            "verificar_login_exitoso",
            lambda: login_page.verificar_login_exitoso(),
            capture_screenshot=True  # Screenshot trascendental
        )
        
        # El logging/reporting se maneja automáticamente por TestBase
        # Screenshots en fallos se capturan automáticamente
```

## 📝 Ejemplo Completo de Page Object

```python
from pages.BasePage import BasePage

class LoginPage(BasePage):
    """Página de inicio de sesión"""
    
    # Selectores como atributos de clase
    INPUT_USERNAME = "xpath=//*[@id='username']"
    INPUT_PASSWORD = "xpath=//*[@name='password']"
    BTN_LOGIN = "xpath=//*[@id='login-form']//button[@type='submit']"
    MSG_ERROR = "xpath=//*[@class='error-message']"
    
    def __init__(self, page):
        super().__init__(page)
    
    def ingresar_usuario(self, usuario):
        """Ingresa el nombre de usuario"""
        self.page.locator(self.INPUT_USERNAME).fill(usuario)
    
    def ingresar_password(self, password):
        """Ingresa la contraseña"""
        self.page.locator(self.INPUT_PASSWORD).fill(password)
    
    def hacer_click_login(self):
        """Hace click en el botón de login"""
        self.page.locator(self.BTN_LOGIN).click()
    
    def login(self, usuario, password):
        """Realiza el proceso completo de login"""
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_click_login()
    
    def verificar_error(self, mensaje_esperado):
        """Verifica que se muestre un mensaje de error"""
        mensaje_actual = self.page.locator(self.MSG_ERROR).text_content()
        assert mensaje_esperado in mensaje_actual, f"Error esperado: {mensaje_esperado}, Error actual: {mensaje_actual}"
```
