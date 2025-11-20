# Playwright MCP Server - USO OBLIGATORIO V3


## 🔴 PASO 0: Instalación de Playwright MCP Server

**ANTES de cualquier desarrollo de tests, DEBES verificar/instalar Playwright MCP Server.**

### � Verificación Previa (EJECUTAR PRIMERO)

**SIEMPRE verifica si MCP Server ya está instalado antes de proceder con la instalación:**

```bash
# 1. Verificar Playwright instalado
npx playwright --version

# 2. Verificar navegadores instalados
npx playwright list-browsers

# 3. Verificar Node.js y npm (requisitos)
node --version  # Debe ser v16+
npm --version
```

**Interpretación:**

✅ **Playwright YA instalado:**
```
$ npx playwright --version
Version 1.40.0  # O superior
```
→ **NO instalar nuevamente**, saltar a "Verificación de Instalación"

⚠️ **Playwright NO instalado:**
```
$ npx playwright --version
command not found: playwright
```
→ **Proceder con Instalación** (siguiente sección)

### 📦 Instalación (Solo si verificación falló)

**Requisitos previos:**
- Node.js v16 o superior
- npm instalado globalmente

**Pasos de instalación (SOLO si NO está instalado):**

```bash
# 1. Instalar Playwright
npm install -g playwright

# 2. Instalar navegadores (solo chromium para MCP Server)
npx playwright install chromium

# 3. Verificar instalación exitosa
npx playwright --version
npx playwright list-browsers  # Debe incluir chromium
```

### ✅ Verificación de Instalación

**Test rápido para confirmar que funciona:**

```python
# test_mcp_verification.py
from playwright.sync_api import sync_playwright

def verify_mcp_server():
    """Verificar que MCP Server está funcional"""
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            page.goto("https://www.google.com")
            print("✅ Playwright MCP Server funcionando correctamente")
            browser.close()
            return True
    except Exception as e:
        print(f"❌ Error: {e}")
        print("⚠️ Ejecuta: npm install -g @playwright/mcp-server")
        return False

if __name__ == "__main__":
    verify_mcp_server()
```

**Si este test falla, NO CONTINÚES hasta resolver la instalación.**

### 🚫 Consecuencias de NO Instalar MCP Server Primero

**Caso Real - Banco Patagonia Boilerplate:**
- ❌ Selectores asumidos incorrectamente (ej: `btnContinuar` vs `login`)
- ❌ 7+ ejecuciones fallidas con TimeoutError
- ❌ 2+ horas de debugging perdidas
- ❌ Retrabajo completo de Page Objects

**Con MCP Server Instalado:**
- ✅ Selectores correctos desde el inicio
- ✅ 1 ejecución exitosa
- ✅ 30-45 minutos de desarrollo total
- ✅ Código confiable y mantenible

---

## 🔴 REGLA CRÍTICA: Exploración Obligatoria con Playwright MCP Server

**SIEMPRE** se debe utilizar Playwright MCP Server con Chromium en modo "Headless = False" antes de crear o modificar cualquier prueba. Sin excepción.

### 📋 Casos que REQUIEREN exploración con Playwright MCP Server:

1. **Casos Nuevos**: 
   - Explorar a fondo toda la funcionalidad de la página.
   - Identificar flujos completos y variantes.
   - Validar comportamientos dinámicos y esperas necesarias.

2. **Modificación de Casos Existentes**:
   - Navegar y reproducir el flujo actual.
   - Identificar qué cambió en la página.
   - Validar que los selectores sigan siendo válidos.

3. **Migraciones desde Excel**:
   - Ejecutar manualmente cada paso descrito en el Excel.
   - Validar que los pasos sean reproducibles.
   - Capturar selectores correctos según estrategia del documento.

4. **Migraciones desde Código Externo**:
   - Navegar el flujo que describe el código original.
   - Adaptar a la nueva estructura validando comportamientos.
   - Actualizar selectores según las estrategias definidas.

### 🎯 Objetivos de la Exploración:

- **Entender profundamente** las funcionalidades de la(s) página(s) en cuestión.
- **Identificar esperas necesarias**: 
  - Elementos que cargan dinámicamente.
  - Transiciones y animaciones.
  - Respuestas asíncronas (AJAX, APIs).
  - Modales y overlays.
- **Seleccionar correctamente los selectores**:
  - Aplicar la jerarquía de estrategias (XPath con id > name > data-* > etc.).
  - Verificar que los selectores sean únicos y estables.
  - Confirmar que funcionan en diferentes estados de la página.

### ⚠️ Manejo de Problemas de Seguridad:

Cada vez que una URL sea no segura, tenga problemas de SSL Certificates o "Your connection is not private", etc., **intenta por todos los medios de seguir navegando** usando Playwright MCP Server.

### 🚫 PROHIBIDO:

- Crear pruebas sin explorar previamente con Playwright MCP Server.
- Asumir selectores sin validarlos en la página real.
- Ignorar comportamientos dinámicos o esperas.
- Copiar selectores sin entender el contexto de la página.

### ✅ Flujo Correcto:

**PASO 0 (OBLIGATORIO - Una vez por ambiente):**
1. **Instalar** Playwright MCP Server (ver sección arriba)
2. **Verificar** instalación con test de verificación
3. **Configurar** para headless=false

**PASOS PARA CADA TEST/PAGE OBJECT:**
1. **Iniciar** Playwright MCP Server.
2. **Navegar** a la página objetivo usando `mcp_microsoft_pla_browser_navigate`.
3. **Capturar snapshot** con `mcp_microsoft_pla_browser_snapshot`.
4. **Inspeccionar elementos** con `mcp_microsoft_pla_browser_evaluate`:
   ```javascript
   // Ejemplo: Descubrir IDs reales de elementos
   () => {
     const button = document.querySelector('button');
     return { 
       id: button.id,              // ID real, no asumido
       className: button.className,
       textContent: button.textContent
     };
   }
   ```
5. **Probar interacciones** con `mcp_microsoft_pla_browser_click`, `mcp_microsoft_pla_browser_fill`.
6. **Capturar** selectores siguiendo la estrategia del documento.
7. **Validar** esperas y comportamientos dinámicos.
8. **Documentar** hallazgos y consideraciones especiales.
9. **Implementar** el Page Object con la información validada:
   ```python
   class LoginPage(BasePage):
       """
       Selectores validados con Playwright MCP Server: 2025-11-11
       URL: http://ebankempresastest.bancopatagonia.net.ar:8084/desktop-webserver/sso
       """
       # ✅ Selectores validados con MCP Server
       BTN_CONTINUAR = "xpath=//button[@id='login']"  # ID real: "login"
   ```

**Si no puedes utilizar Playwright MCP Server, SUSPENDE la creación hasta que sea posible.**


