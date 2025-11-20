
## Objetivo Crítico

⚠️**Instrucciones Críticas para seguir al pie de la letra con el pedido de generar el Boilerplate.**

- Generar un boilerplate de automatización con Playwright que realice el login en la siguiente URL y "Solo" valide el acceso exitoso a la página principal (home) mediante la detección de un elemento único. DEBE utilizar Playwright MCP Server para esto.

## 🚨 PASO 0 CRÍTICO: Instalación y Configuración de Playwright MCP Server

**ANTES de iniciar cualquier desarrollo, DEBES verificar/instalar Playwright MCP Server.**

### 🔍 Verificación Previa (PRIMER PASO - OBLIGATORIO)

**SIEMPRE verifica primero si MCP Server ya está instalado antes de intentar instalar:**

```bash
# 1. Verificar si Playwright está instalado
npx playwright --version

# 2. Verificar si los navegadores están instalados
npx playwright list-browsers

# 3. Verificar Node.js (requerido para MCP Server)
node --version  # Debe ser v16 o superior
npm --version
```

**Interpretación de resultados:**

✅ **Si ves versiones instaladas:**
- Playwright ya está instalado correctamente
- Puedes saltar directamente a "Verificación Post-Instalación" (abajo)
- NO necesitas reinstalar nada

⚠️ **Si ves errores "command not found" o "not installed":**
- Playwright NO está instalado
- Procede con la "Instalación de Playwright MCP Server" (siguiente sección)

### 📦 Instalación de Playwright MCP Server (Solo si verificación falló)

**EJECUTAR SOLO si la verificación previa falló:**

1. **Instalar Playwright globalmente**:
   ```bash
   npm install -g playwright
   ```

2. **Instalar navegadores de Playwright** (solo primera vez):
   ```bash
   npx playwright install chromium
   ```

3. **Verificar instalación exitosa**:
   ```bash
   npx playwright --version  # Debe mostrar versión
   npx playwright list-browsers  # Debe listar chromium
   ```

### ¿Por Qué Es Crítico Instalar MCP Server Primero?

**Razón Principal:** Sin Playwright MCP Server, NO puedes validar selectores de manera confiable, lo que lleva a:
- ❌ Selectores incorrectos/inexistentes
- ❌ Tests que fallan con TimeoutError
- ❌ Horas de debugging y retrabajo
- ❌ Múltiples iteraciones fallidas

**Con MCP Server instalado PRIMERO:**
- ✅ Validación inmediata de selectores
- ✅ Tests que funcionan desde la primera iteración
- ✅ Ahorro de 2+ horas de desarrollo
- ✅ Mayor confianza en el código generado

### Verificación Post-Instalación

**Ejecuta este test rápido para confirmar que MCP Server funciona:**

```python
# test_mcp_server.py
from playwright.sync_api import sync_playwright

def test_mcp_server_disponible():
    """Verificar que MCP Server está instalado y funcional"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.google.com")
        print("✅ MCP Server funcionando correctamente")
        browser.close()

if __name__ == "__main__":
    test_mcp_server_disponible()
```

**Si este test falla, NO CONTINÚES con el boilerplate hasta resolver la instalación.**

---

## Detalles de acceso

- URL: http://scacsdesa.bancopatagonia.net.ar/SCACSWebPatagonia/frmLogin.aspx
Requisitos

**🔴 RECORDATORIO: Antes de iniciar estos pasos, verifica que completaste el PASO 0 (Instalación MCP Server).**

1. **Exploración con Playwright MCP Server** (PRIMER PASO OBLIGATORIO):
   - Navegar a la URL proporcionada usando MCP Server
   - Explorar el flujo completo de login manualmente
   - Capturar y validar TODOS los selectores necesarios
   - Documentar comportamientos dinámicos (esperas, overlays, etc.)

2. **Navegación inicial**: Acceder a la URL proporcionada.

3. **Login**: Completar el proceso de login utilizando las credenciales indicadas.

4. **Validación de acceso**: Confirmar que se ha ingresado correctamente a la home mediante la detección de un elemento único y representativo de la página principal.

5. **Page Object Model (POM)**:
   - Crear un archivo POM para la página de login.
   - Crear un archivo POM para la página principal (home).
   - Mapear todos los elementos relevantes e interactuables en ambas páginas.
   - **CRÍTICO**: Usar SOLO selectores validados con MCP Server (ver PASO 0).
   - Documentar validación de selectores en docstring de cada Page Object.

## Restricciones

- No continuar con funcionalidades adicionales aún. Este boilerplate debe enfocarse **exclusivamente** en el login positivo y la validación de acceso.
- No incluir lógica de negocio ni navegación posterior a la home.

## Próximos pasos

Una vez validado el acceso, se proporcionará más información para continuar con la automatización de funcionalidades adicionales.

## 🔴 Regla Crítica: Utiliza el archivo de instrucciones y respeta sus reglas para la ejecucion de este prompt.
### DATA
## Datos de prueba
| Campo | Valor |
|-------|-------|
| Usuario login | 2225 |
| Password | (vacío) |
