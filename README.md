# Servidor MCP Local para Gestión de Prompts

Servidor MCP (Model Context Protocol) que expone prompts desde archivos markdown en `.github/prompts/` como recursos consumibles desde VSCode y otros clientes MCP.

## 🎯 Características

- ✅ **Recursos MCP**: Cada archivo `.md` disponible como recurso con URI `prompt:///{nombre}`
- ✅ **Búsqueda inteligente**: Búsqueda por palabra clave con scoring de relevancia
- ✅ **Coordinador**: Usa `copilot-instructions.coordinador.md` como índice organizador
- ✅ **Caché eficiente**: Carga en memoria para acceso rápido
- ✅ **Herramientas**: Search, list, get content, reload
- ✅ **VSCode ready**: Configuración lista para VSCode

## 📋 Requisitos Previos

- Python 3.10 o superior
- pip (gestor de paquetes Python)
- VSCode con soporte MCP (opcional)

## 🚀 Instalación

### 1. Instalar dependencias Python

```bash
cd c:\Users\crisq\Documents\PromptAgent
pip install -r requirements.txt
```

### 2. Verificar instalación

```bash
python mcp_server.py --help
```

## 🔧 Configuración en VSCode

### Opción 1: Configuración manual

Agrega la siguiente configuración a tu `settings.json` de VSCode:

```json
{
  "mcpServers": {
    "prompts": {
      "command": "python",
      "args": ["c:/Users/crisq/Documents/PromptAgent/mcp_server.py"],
      "env": {}
    }
  }
}
```

### Opción 2: Usar archivo de configuración

Si tu extensión MCP soporta archivos de configuración externos, copia `.vscode/mcp-config.json` a la ubicación apropiada.

## 📚 Uso

### Consumir recursos (prompts)

En VSCode u otro cliente MCP:

```
# Obtener el coordinador principal
prompt:///coordinator

# Obtener un prompt específico (ejemplo: page-object-model)
prompt:///page-object-model.prompt

# Obtener estrategia de selectores
prompt:///estrategia-selectores.prompt
```

### Usar herramientas

#### Buscar prompts
```json
{
  "tool": "search_prompts",
  "arguments": {
    "query": "POM"
  }
}
```

#### Listar todos los prompts
```json
{
  "tool": "list_all_prompts",
  "arguments": {}
}
```

#### Obtener información del coordinador
```json
{
  "tool": "get_coordinator_info",
  "arguments": {}
}
```

#### Obtener contenido de un prompt
```json
{
  "tool": "get_prompt_content",
  "arguments": {
    "prompt_name": "page-object-model.prompt"
  }
}
```

#### Recargar prompts
```json
{
  "tool": "reload_prompts",
  "arguments": {}
}
```

## 🗂️ Estructura del Proyecto

```
PromptAgent/
├── github/
│   └── .github/
│       ├── copilot-instructions.coordinador.md  # Coordinador principal
│       └── prompts/
│           ├── page-object-model.prompt.md
│           ├── playwright-mcp-server.prompt.md
│           └── ... (15+ archivos de prompts)
├── mcp_server.py              # Servidor MCP principal
├── prompt_manager.py          # Gestor de prompts
├── requirements.txt           # Dependencias Python
├── pyproject.toml            # Config Python
├── package.json              # Config Node.js
└── README.md                 # Esta documentación
```

## 🔍 Recursos Disponibles

El servidor expone automáticamente:

1. **Coordinador**: `prompt:///coordinator`
2. **Todos los archivos .md** en `.github/prompts/`:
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

## 🛠️ Troubleshooting

### El servidor no inicia

```bash
# Verificar instalación de dependencias
pip list | grep mcp

# Reinstalar dependencias
pip install -r requirements.txt --force-reinstall
```

### No se encuentran los prompts

Verifica que la estructura de carpetas sea correcta:
```bash
# Debe existir:
# c:\Users\crisq\Documents\PromptAgent\github\.github\prompts\
```

### VSCode no detecta el servidor

1. Verifica que la ruta en `settings.json` sea absoluta
2. Reinicia VSCode completamente
3. Verifica los logs de la extensión MCP

### Error "module 'mcp' has no attribute 'Server'"

Actualiza la librería MCP:
```bash
pip install --upgrade mcp
```

## 📖 Referencias

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [VSCode MCP Extension](https://marketplace.visualstudio.com/items?itemName=AnthropicAI.mcp)

## 🤝 Contribuir

Para agregar nuevos prompts:
1. Crea un archivo `.md` en `github/.github/prompts/`
2. Actualiza `copilot-instructions.coordinador.md` si es necesario
3. Recarga el servidor (automático en próximo reinicio)

## 📝 Licencia

MIT
