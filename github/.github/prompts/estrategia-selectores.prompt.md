# Estrategia de Localización de Elementos

Esta sección es PRIORITARIA y REQUERIDA para la creación o modificación de pruebas automatizadas.

Al definir localizadores en los Page Objects, se debe priorizar el uso de selectores robustos, legibles y resistentes a cambios. La estrategia principal es utilizar **XPath basado en atributos únicos y estables**.

Para arreglar selectores que no funcionan inicia Playwright MCP Server y navega hasta llegar a la sección involucrada y captura el selector con las siguientes reglas:

## 🎯 Estrategia Principal: XPath con Atributos Prioritarios
### Siempre debe utilizarse XPath.

### 🥇 1. XPath con `id` (Máxima Prioridad)
- Ventaja: Único, rápido y confiable.
- Estrategia: Usar XPath con el atributo `id`.
- Ejemplos:
```python
# Elemento con id específico
page.locator("xpath=//*[@id='login-button']")

# Descendiente de elemento con id
page.locator("xpath=//*[@id='form-container']//button")

# Combinado con tipo de elemento
page.locator("xpath=//input[@id='email-input']")
```

### 🥈 2. XPath con `name` (Segunda Prioridad)
- Ventaja: Útil en formularios y campos de entrada, especialmente cuando no hay `id`.
- Estrategia: Usar XPath con el atributo `name`.
- Ejemplos:
```python
# Campo de formulario por name
page.locator("xpath=//*[@name='email']")

# Input específico por tipo y name
page.locator("xpath=//input[@name='password' and @type='password']")

# Dentro de un formulario con id
page.locator("xpath=//*[@id='login-form']//*[@name='username']")
```

### 🥉 3. XPath con `data-testid` o atributos `data-*` personalizados
- Ventaja: Diseñados específicamente para pruebas, no afectan la UI.
- Estrategia: Usar XPath con atributos `data-*`.
- Ejemplos:
```python
# Usando data-testid
page.locator("xpath=//*[@data-testid='submit-form']")

# Usando data-* personalizados
page.locator("xpath=//*[@data-action='confirm']")

# Combinado con contexto
page.locator("xpath=//*[@id='modal']//*[@data-testid='close-button']")
```

### 🏷️ 4. XPath con `accessibility id` (roles ARIA, etiquetas accesibles)
- Ventaja: Mejora la accesibilidad y semántica; ideal para apps inclusivas.
- Estrategia: Usar XPath con atributos ARIA.
- Ejemplos:
```python
# Por role y aria-label
page.locator("xpath=//button[@role='button' and @aria-label='Enviar']")

# Por aria-describedby
page.locator("xpath=//*[@aria-describedby='help-text']")
```

### 📝 5. XPath con texto visible (solo si es único y estable)
- Ventaja: Legible y directo.
- Riesgo: Frágil ante cambios de idioma o contenido.
- Estrategia: Usar XPath con funciones de texto, preferiblemente combinado con contexto.
- Ejemplos:
```python
# Texto exacto
page.locator("xpath=//button[text()='Aceptar']")

# Texto contenido
page.locator("xpath=//span[contains(text(), 'términos y condiciones')]")

# Texto normalizado (elimina espacios)
page.locator("xpath=//div[normalize-space()='Mensaje de éxito']")

# Combinado con contexto
page.locator("xpath=//*[@id='modal']//button[text()='Confirmar']")
```

### 🎨 6. XPath con `class` (solo si es única y no generada dinámicamente)
- Ventaja: Útil cuando no hay mejores opciones.
- Riesgo: Puede cambiar con el diseño o frameworks CSS.
- Estrategia: Usar XPath con `class`, preferiblemente combinado con otros atributos.
- Ejemplos:
```python
# Por clase específica
page.locator("xpath=//*[@class='btn-confirmar']")

# Clase que contiene (para múltiples clases)
page.locator("xpath=//*[contains(@class, 'btn-primary')]")

# Combinado con tipo de elemento
page.locator("xpath=//button[contains(@class, 'submit')]")

# Combinado con contexto y otros atributos
page.locator("xpath=//*[@id='form']//input[contains(@class, 'input-field') and @type='text']")
```

### ⚙️ 7. XPath complejo (último recurso)
- Ventaja: Extremadamente flexible.
- Riesgo: Puede ser frágil ante cambios estructurales.
- Estrategia: Construir desde elementos únicos y usar relaciones lógicas.
- Ejemplos:
```python
# Navegación por estructura
page.locator("xpath=//*[@id='container']//div[@class='row'][2]/span")

# Siguiente elemento hermano
page.locator("xpath=//*[@id='label']/following-sibling::input")

# Elemento padre
page.locator("xpath=//*[@name='email']/parent::div")

# Combinaciones lógicas (AND, OR)
page.locator("xpath=//button[@type='submit' and contains(@class, 'primary')]")
page.locator("xpath=//*[@id='btn-save' or @name='save-button']")

# Ancestro con condición
page.locator("xpath=//input[@name='city']/ancestor::form[@id='address-form']")
```

## 🎓 Buenas Prácticas de XPath

### ✅ HACER:
- Usar atributos únicos (`id`, `name`, `data-*`) como anclas
- Construir XPath relativos desde elementos estables
- Combinar múltiples atributos para mayor especificidad
- Usar funciones de texto con normalización cuando sea necesario
- Mantener los XPath lo más cortos y simples posible
- Documentar XPath complejos con comentarios
- Siempre validar selectores con Playwright MCP Server antes de usarlos y en el momento de la creación del test. 
- Bajo ninguna circunstancia se debe "inventar" o usar selectores que no hayan sido validados con Playwright MCP Server.
- Siempre que un selector no funcione, reiniciar Playwright MCP Server y navegar hasta el punto exacto para capturarlo nuevamente.
- Si todas las estrategias fallan, pedir asistencia o input del usuario para definir un selector adecuado con el entry a través del chat de copilot.

### ❌ EVITAR:
- XPath absolutos desde la raíz del DOM: `/html/body/div[1]/div[2]/span[3]`
- Selectores basados únicamente en posición sin contexto: `//div[5]/span[2]`
- Dependencia de estilos visuales: `//*[@class='active']` (sin contexto adicional)
- Texto parcial ambiguo que pueda repetirse
- XPath extremadamente largos con muchos niveles de anidación
- Uso de selectores generados dinámicamente o que cambian frecuentemente.
- No usar selectores que no hayan sido validados con Playwright MCP Server.

## 🔧 Patrón Recomendado

```python
# Patrón general recomendado:
# 1. Localizar contenedor único (por id, data-*, etc.)
# 2. Navegar al elemento deseado usando relaciones y atributos

# Ejemplo ideal:
page.locator("xpath=//*[@id='user-form']//input[@name='email']")

# Ejemplo con múltiples condiciones:
page.locator("xpath=//*[@data-testid='modal']//button[@type='submit' and contains(text(), 'Guardar')]")
```

## 🚫 Antipatrones a Evitar:
- Selectores basados únicamente en posición: `//div[3]/span[2]`
- XPath absolutos sin anclaje: `/html/body/div/div/div/button`
- Dependencia exclusiva de estilos: `//*[@class='active highlight']` (sin contexto)
- Texto ambiguo sin contexto: `//span[text()='OK']`
- Bajo ninguna circunstancia usar selectores generados dinámicamente o que cambian frecuentemente.
- Bajo ninguna circunstancia usar selectores que no hayan sido validados con Playwright MCP Server.
