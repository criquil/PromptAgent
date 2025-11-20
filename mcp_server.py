#!/usr/bin/env python3
"""
Servidor MCP Local para Gestión de Prompts

Este servidor MCP expone los prompts de .github/prompts/ como recursos
y proporciona herramientas para búsqueda y navegación.

Uso:
    python mcp_server.py

Para integrar con VSCode, agregar a settings.json:
    "mcpServers": {
        "prompts": {
            "command": "python",
            "args": ["c:/Users/crisq/Documents/PromptAgent/mcp_server.py"]
        }
    }
"""

import asyncio
import sys
from typing import Any, Sequence
import json

# Importar MCP SDK
try:
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp.types import (
        Resource,
        Tool,
        TextContent,
        ImageContent,
        EmbeddedResource,
        LoggingLevel
    )
except ImportError:
    print("❌ Error: mcp no está instalado. Ejecuta: pip install mcp", file=sys.stderr)
    sys.exit(1)

from prompt_manager import PromptManager


# Crear instancia del servidor MCP
app = Server("prompts-mcp-server")

# Crear gestor de prompts
prompt_manager = PromptManager()


@app.list_resources()
async def list_resources() -> list[Resource]:
    """
    Lista todos los recursos (prompts) disponibles
    
    Cada archivo .md se expone como un recurso con URI: prompt:///{nombre}
    """
    resources = []
    
    # Agregar coordinador como recurso principal
    if prompt_manager.get_coordinator():
        resources.append(Resource(
            uri="prompt:///coordinator",
            name="Coordinador Principal",
            mimeType="text/markdown",
            description="Copilot-instructions.coordinador.md - Coordinador principal de todos los prompts"
        ))
    
    # Agregar cada prompt como recurso
    prompts = prompt_manager.list_prompts()
    for prompt in prompts:
        resources.append(Resource(
            uri=f"prompt:///{prompt['name']}",
            name=prompt['title'] or prompt['name'],
            mimeType="text/markdown",
            description=prompt['description'] or f"Prompt: {prompt['name']}"
        ))
    
    return resources


@app.read_resource()
async def read_resource(uri: str) -> str:
    """
    Lee el contenido de un recurso (prompt) específico
    
    Args:
        uri: URI del recurso en formato prompt:///{nombre}
        
    Returns:
        Contenido del prompt en formato markdown
    """
    # Extraer nombre del prompt desde la URI
    if not uri.startswith("prompt:///"):
        raise ValueError(f"URI inválida: {uri}. Debe comenzar con 'prompt:///'")
    
    prompt_name = uri.replace("prompt:///", "")
    
    # Caso especial: coordinador
    if prompt_name == "coordinator":
        content = prompt_manager.get_coordinator()
        if content is None:
            raise ValueError("Coordinador no encontrado")
        return content
    
    # Obtener contenido del prompt
    content = prompt_manager.get_prompt(prompt_name)
    if content is None:
        raise ValueError(f"Prompt no encontrado: {prompt_name}")
    
    return content


@app.list_tools()
async def list_tools() -> list[Tool]:
    """
    Lista todas las herramientas disponibles
    """
    return [
        Tool(
            name="search_prompts",
            description="Busca prompts por palabra clave en nombre, título, descripción o contenido",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Término de búsqueda"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="list_all_prompts",
            description="Lista todos los prompts disponibles con sus metadatos",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_coordinator_info",
            description="Obtiene información estructurada del coordinador principal",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="get_prompt_content",
            description="Obtiene el contenido completo de un prompt específico",
            inputSchema={
                "type": "object",
                "properties": {
                    "prompt_name": {
                        "type": "string",
                        "description": "Nombre del prompt (sin extensión .md)"
                    }
                },
                "required": ["prompt_name"]
            }
        ),
        Tool(
            name="reload_prompts",
            description="Recarga todos los prompts desde el disco (útil si se modificaron archivos)",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> Sequence[TextContent | ImageContent | EmbeddedResource]:
    """
    Ejecuta una herramienta
    
    Args:
        name: Nombre de la herramienta
        arguments: Argumentos de la herramienta
        
    Returns:
        Resultado de la ejecución
    """
    if name == "search_prompts":
        query = arguments.get("query", "")
        results = prompt_manager.search_prompts(query)
        
        # Formatear resultados
        if not results:
            return [TextContent(
                type="text",
                text=f"No se encontraron prompts que coincidan con: {query}"
            )]
        
        output = f"🔍 Resultados para '{query}' ({len(results)} encontrados):\n\n"
        for i, result in enumerate(results[:10], 1):  # Limitar a 10 resultados
            output += f"{i}. **{result['title'] or result['name']}**\n"
            output += f"   - Nombre: `{result['name']}`\n"
            if result['description']:
                output += f"   - {result['description']}\n"
            output += f"   - Relevancia: {result['relevance']:.2f}\n"
            output += f"   - URI: `prompt:///{result['name']}`\n\n"
        
        return [TextContent(type="text", text=output)]
    
    elif name == "list_all_prompts":
        prompts = prompt_manager.list_prompts()
        
        output = f"📚 Prompts disponibles ({len(prompts)} total):\n\n"
        for i, prompt in enumerate(prompts, 1):
            output += f"{i}. **{prompt['title'] or prompt['name']}**\n"
            output += f"   - Nombre: `{prompt['name']}`\n"
            if prompt['description']:
                output += f"   - {prompt['description']}\n"
            if prompt['tags']:
                output += f"   - Tags: {', '.join(prompt['tags'])}\n"
            output += f"   - URI: `prompt:///{prompt['name']}`\n\n"
        
        return [TextContent(type="text", text=output)]
    
    elif name == "get_coordinator_info":
        structure = prompt_manager.get_coordinator_structure()
        
        output = "🧠 Estructura del Coordinador Principal\n\n"
        
        if structure.get('functional_docs'):
            output += "## 📚 Documentos Funcionales:\n"
            for doc in structure['functional_docs']:
                output += f"- {doc}\n"
            output += "\n"
        
        if structure.get('critical_rules'):
            output += "## 🔴 Reglas Críticas:\n"
            for rule in structure['critical_rules'][:5]:  # Primeras 5
                output += f"- {rule}\n"
            output += "\n"
        
        if structure.get('workflow'):
            output += "## 🚀 Flujo de Trabajo:\n"
            for step in structure['workflow']:
                output += f"- {step}\n"
            output += "\n"
        
        output += "\n💡 Usa `prompt:///coordinator` para ver el contenido completo"
        
        return [TextContent(type="text", text=output)]
    
    elif name == "get_prompt_content":
        prompt_name = arguments.get("prompt_name", "")
        content = prompt_manager.get_prompt(prompt_name)
        
        if content is None:
            return [TextContent(
                type="text",
                text=f"❌ Error: Prompt '{prompt_name}' no encontrado"
            )]
        
        return [TextContent(type="text", text=content)]
    
    elif name == "reload_prompts":
        prompt_manager.reload()
        prompts = prompt_manager.list_prompts()
        
        return [TextContent(
            type="text",
            text=f"✅ Prompts recargados exitosamente. Total: {len(prompts)}"
        )]
    
    else:
        raise ValueError(f"Herramienta desconocida: {name}")


async def main():
    """Función principal que inicia el servidor MCP"""
    # Opciones del servidor
    options = app.create_initialization_options()
    
    async with stdio_server() as (read_stream, write_stream):
        print("🚀 Servidor MCP de Prompts iniciado", file=sys.stderr)
        print(f"📁 Directorio de prompts: {prompt_manager.prompts_dir}", file=sys.stderr)
        print(f"📊 Prompts cargados: {len(prompt_manager.list_prompts())}", file=sys.stderr)
        
        await app.run(
            read_stream,
            write_stream,
            options
        )


if __name__ == "__main__":
    # Ejecutar servidor
    asyncio.run(main())
