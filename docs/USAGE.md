# Guía de Uso - Servidor MCP de Prompts

Esta guía detalla cómo usar el servidor MCP de prompts desde diferentes clientes y casos de uso.

## 📖 Tabla de Contenidos

1. [Configuración Inicial](#configuración-inicial)
2. [Uso en VSCode](#uso-en-vscode)
3. [Uso Programático](#uso-programático)
4. [Herramientas Disponibles](#herramientas-disponibles)
5. [Recursos Disponibles](#recursos-disponibles)
6. [Casos de Uso](#casos-de-uso)
7. [Best Practices](#best-practices)

---

## Configuración Inicial

### 1. Instalar Dependencias

```bash
cd c:\Users\crisq\Documents\PromptAgent
pip install -r requirements.txt
```

### 2. Verificar que los Prompts Están Accesibles

```bash
python -c "from prompt_manager import PromptManager; pm = PromptManager(); print(f'Prompts cargados: {len(pm.list_prompts())}')"
```

Deberías ver: `Prompts cargados: 15` (o el número de archivos .md en tu carpeta prompts)

---

## Uso en VSCode

### Configuración VSCode

1. **Abrir Settings JSON**
   - Presiona `Ctrl+Shift+P`
   - Escribe "Preferences: Open Settings (JSON)"
   - Presiona Enter

2. **Agregar Servidor MCP**

Agrega esta sección a tu `settings.json`:

```json
{
  "mcpServers": {
    "prompts": {
      "command": "python",
      "args": ["c:/Users/crisq/Documents/PromptAgent/mcp_server.py"],
      "env": {},
      "disabled": false
    }
  }
}
```

3. **Reiniciar VSCode**

Cierra y vuelve a abrir VSCode para que los cambios surtan efecto.

### Usar Recursos en VSCode

Una vez configurado, puedes acceder a los prompts desde VSCode:

1. **Via Copilot/AI Assistant**:
   ```
   @prompts dame información sobre el Page Object Model
   ```

2. **Via URI directa**:
   ```
   Abre el recurso: prompt:///page-object-model.prompt
   ```

3. **Búsqueda**:
   ```
   Busca en @prompts la información sobre "selectores"
   ```

---

## Uso Programático

### Ejemplo: Cliente Python

```python
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def use_prompts_server():
    server_params = StdioServerParameters(
        command="python",
        args=["c:/Users/crisq/Documents/PromptAgent/mcp_server.py"]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Listar recursos
            resources = await session.list_resources()
            print(f"Recursos disponibles: {len(resources.resources)}")
            
            # Leer un prompt específico
            content = await session.read_resource("prompt:///page-object-model.prompt")
            print(content)
            
            # Buscar prompts
            result = await session.call_tool("search_prompts", {"query": "POM"})
            print(result)

# Ejecutar
asyncio.run(use_prompts_server())
```

---

## Herramientas Disponibles

### 1. `search_prompts`

Busca prompts por palabra clave.

**Input:**
```json
{
  "query": "POM"
}
```

**Output:**
```
🔍 Resultados para 'POM' (3 encontrados):

1. **Page Object Model (POM)**
   - Nombre: `page-object-model.prompt`
   - Estructura POM simplificada para automatización
   - Relevancia: 10.00
   - URI: `prompt:///page-object-model.prompt`
   
...
```

### 2. `list_all_prompts`

Lista todos los prompts disponibles.

**Input:**
```json
{}
```

**Output:**
```
📚 Prompts disponibles (15 total):

1. **Estrategia de Selectores**
   - Nombre: `estrategia-selectores.prompt`
   - Estrategia de localización con XPath
   - URI: `prompt:///estrategia-selectores.prompt`
   
...
```

### 3. `get_coordinator_info`

Obtiene la estructura del coordinador.

**Input:**
```json
{}
```

**Output:**
```
🧠 Estructura del Coordinador Principal

## 📚 Documentos Funcionales:
- page-object-model.prompt.md
- playwright-mcp-server.prompt.md
...

## 🔴 Reglas Críticas:
- 1️⃣ Page Object Model (POM)
- 2️⃣ Exploración Obligatoria
...
```

### 4. `get_prompt_content`

Obtiene el contenido completo de un prompt.

**Input:**
```json
{
  "prompt_name": "page-object-model.prompt"
}
```

**Output:**
```markdown
(Contenido completo del archivo page-object-model.prompt.md)
```

### 5. `reload_prompts`

Recarga los prompts desde el disco.

**Input:**
```json
{}
```

**Output:**
```
✅ Prompts recargados exitosamente. Total: 15
```

---

## Recursos Disponibles

Todos los recursos tienen el formato URI: `prompt:///{nombre}`

### Coordinador Principal
- `prompt:///coordinator` - Copilot-instructions.coordinador.md

### Prompts Funcionales
- `prompt:///page-object-model.prompt`
- `prompt:///playwright-mcp-server.prompt`
- `prompt:///principios-qa.prompt`
- `prompt:///estructura-proyecto.prompt`
- `prompt:///pytest-marks.prompt`
- `prompt:///logger-reporting.prompt`
- `prompt:///estrategia-selectores.prompt`
- `prompt:///generacion-excel-cases.prompt`
- `prompt:///extraer-casos.prompt`
- `prompt:///migracion-external.prompt`
- `prompt:///funcionalidades-playwright.prompt`
- `prompt:///requirements-install.prompt`
- `prompt:///generate_boilerplate.playwight.prompt`
- `prompt:///troubleshooting-migration-guide.prompt`
- `prompt:///lessons-learned.prompt`

---

## Casos de Uso

### Caso 1: Buscar Información sobre POM

```bash
# En VSCode con extensión MCP
Pregunta: "Busca información sobre Page Object Model"

# El servidor responde con:
- page-object-model.prompt
- estructura-proyecto.prompt (contiene ejemplos POM)
```

### Caso 2: Obtener Flujo de Trabajo Completo

```bash
# Obtener el coordinador
Recurso: prompt:///coordinator

# El coordinador incluye:
- Lista de todos los documentos funcionales
- Reglas críticas universales
- Flujo de trabajo completo
- Casos especiales
```

### Caso 3: Consultar Best Practices de Selectores

```bash
# Buscar "selectores"
Tool: search_prompts
Args: {"query": "selectores"}

# Retorna:
- estrategia-selectores.prompt (alta relevancia)
- page-object-model.prompt (media relevancia)
```

### Caso 4: Integración con AI Assistant

```bash
# En tu flujo de trabajo con Copilot
1. Solicita: "Dame las reglas críticas del proyecto"
2. El AI usa: get_coordinator_info
3. Obtiene: Reglas universales estructuradas
4. Responde: Con las reglas formateadas
```

---

## Best Practices

### 1. Usa el Coordinador como Punto de Entrada

Siempre empieza consultando `prompt:///coordinator` para entender la estructura completa.

### 2. Búsqueda Antes de Listar

Si sabes lo que buscas, usa `search_prompts` en lugar de `list_all_prompts`.

### 3. Cachea Contenido si es Posible

El servidor ya cachea en memoria, pero si haces múltiples lecturas del mismo prompt desde el cliente, cachea localmente.

### 4. Recarga Después de Modificar

Si modificas archivos `.md`, usa `reload_prompts` para actualizar el caché del servidor.

### 5. Nombra Prompts Descriptivamente

Al crear nuevos prompts, usa nombres descriptivos que reflejen su contenido:
- ✅ `autenticacion-azure.prompt.md`
- ❌ `nuevo-prompt.md`

### 6. Mantén el Coordinador Actualizado

Cuando agregues o modifiques prompts, actualiza `copilot-instructions.coordinador.md`.

---

## Integración con Otros Clientes MCP

### Claude Desktop

Agrega a tu `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "prompts": {
      "command": "python",
      "args": ["c:/Users/crisq/Documents/PromptAgent/mcp_server.py"]
    }
  }
}
```

### Cline

Similar a Claude Desktop, configura en los settings de Cline.

### Uso Genérico (Cualquier Cliente MCP)

Cualquier cliente compatible con MCP stdio puede consumir este servidor usando:

```bash
python c:/Users/crisq/Documents/PromptAgent/mcp_server.py
```

---

## Troubleshooting

### Problema: "No resources found"

**Solución:**
```bash
# Verificar que los archivos existen
dir c:\Users\crisq\Documents\PromptAgent\github\.github\prompts

# Recargar prompts
Tool: reload_prompts
```

### Problema: "Tool not found"

**Solución:**
Verifica la versión de MCP:
```bash
pip show mcp
pip install --upgrade mcp
```

### Problema: "Server not responding"

**Solución:**
1. Verifica que Python está en el PATH
2. Prueba ejecutar manualmente:
   ```bash
   python c:/Users/crisq/Documents/PromptAgent/mcp_server.py
   ```
3. Revisa logs de la extensión MCP en VSCode

---

## Próximos Pasos

- Agrega más prompts a `.github/prompts/`
- Extiende el servidor con nuevas herramientas
- Integra con tu pipeline de CI/CD
- Crea scripts personalizados usando el cliente MCP

---

**Documentación actualizada:** 2025-11-20
