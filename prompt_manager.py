"""
Gestor de Prompts para el Servidor MCP

Este módulo se encarga de:
- Leer archivos markdown desde .github/prompts/
- Parsear metadatos del coordinador
- Cachear contenidos para rendimiento
- Proveer búsqueda por keywords
"""

import os
from pathlib import Path
from typing import Dict, List, Optional
import re


class PromptManager:
    """Gestor de prompts que lee y cachea archivos markdown"""
    
    def __init__(self, base_path: Optional[str] = None):
        """
        Inicializa el gestor de prompts
        
        Args:
            base_path: Ruta base del proyecto. Si no se especifica, usa el directorio actual
        """
        if base_path is None:
            # Buscar la carpeta github/.github/prompts desde la raíz del proyecto
            current_dir = Path(__file__).parent
            self.prompts_dir = current_dir / "github" / ".github" / "prompts"
            self.coordinator_file = current_dir / "github" / ".github" / "copilot-instructions.coordinador.md"
        else:
            base = Path(base_path)
            self.prompts_dir = base / "github" / ".github" / "prompts"
            self.coordinator_file = base / "github" / ".github" / "copilot-instructions.coordinador.md"
        
        self._prompts_cache: Dict[str, str] = {}
        self._coordinator_cache: Optional[str] = None
        self._metadata_cache: Dict[str, Dict] = {}
        
        # Cargar prompts al inicializar
        self._load_prompts()
    
    def _load_prompts(self):
        """Carga todos los archivos markdown en el caché"""
        if not self.prompts_dir.exists():
            print(f"[WARNING] No se encontro el directorio de prompts: {self.prompts_dir}")
            return
        
        # Cargar todos los archivos .md
        for file_path in self.prompts_dir.glob("*.md"):
            prompt_name = file_path.stem  # nombre sin extensión
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    self._prompts_cache[prompt_name] = content
                    self._metadata_cache[prompt_name] = self._extract_metadata(content)
            except Exception as e:
                print(f"[WARNING] Error al cargar {file_path.name}: {e}")
        
        # Cargar coordinador
        if self.coordinator_file.exists():
            try:
                with open(self.coordinator_file, 'r', encoding='utf-8') as f:
                    self._coordinator_cache = f.read()
            except Exception as e:
                print(f"[WARNING] Error al cargar coordinador: {e}")
        
        print(f"[OK] Cargados {len(self._prompts_cache)} prompts")
    
    def _extract_metadata(self, content: str) -> Dict:
        """
        Extrae metadatos del contenido del prompt
        
        Args:
            content: Contenido del archivo markdown
            
        Returns:
            Diccionario con metadatos extraídos
        """
        metadata = {
            'title': '',
            'description': '',
            'tags': []
        }
        
        # Extraer frontmatter YAML si existe
        yaml_match = re.match(r'^---\s*\n(.*?)\n---\s*\n', content, re.DOTALL)
        if yaml_match:
            yaml_content = yaml_match.group(1)
            # Parsear campos básicos
            mode_match = re.search(r'mode:\s*(\w+)', yaml_content)
            if mode_match:
                metadata['tags'].append(f"mode:{mode_match.group(1)}")
            
            tools_match = re.search(r'tools:\s*\[(.*?)\]', yaml_content)
            if tools_match:
                tools = [t.strip().strip("'\"") for t in tools_match.group(1).split(',')]
                metadata['tags'].extend([f"tool:{t}" for t in tools])
        
        # Extraer título del primer header
        title_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
        if title_match:
            metadata['title'] = title_match.group(1).strip()
        
        # Extraer primera línea después del título como descripción
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('# ') and i + 1 < len(lines):
                # Buscar la primera línea no vacía después del título
                for j in range(i + 1, min(i + 5, len(lines))):
                    if lines[j].strip() and not lines[j].startswith('#'):
                        metadata['description'] = lines[j].strip()
                        break
                break
        
        return metadata
    
    def get_prompt(self, prompt_name: str) -> Optional[str]:
        """
        Obtiene el contenido de un prompt por nombre
        
        Args:
            prompt_name: Nombre del prompt (sin extensión .md)
            
        Returns:
            Contenido del prompt o None si no existe
        """
        return self._prompts_cache.get(prompt_name)
    
    def get_coordinator(self) -> Optional[str]:
        """
        Obtiene el contenido del coordinador
        
        Returns:
            Contenido del archivo coordinador
        """
        return self._coordinator_cache
    
    def list_prompts(self) -> List[Dict[str, str]]:
        """
        Lista todos los prompts disponibles con sus metadatos
        
        Returns:
            Lista de diccionarios con información de cada prompt
        """
        prompts = []
        for name, content in self._prompts_cache.items():
            metadata = self._metadata_cache.get(name, {})
            prompts.append({
                'name': name,
                'title': metadata.get('title', name),
                'description': metadata.get('description', ''),
                'tags': metadata.get('tags', []),
                'size': len(content)
            })
        
        # Ordenar alfabéticamente
        prompts.sort(key=lambda x: x['name'])
        return prompts
    
    def search_prompts(self, query: str) -> List[Dict[str, str]]:
        """
        Busca prompts que coincidan con la query
        
        Args:
            query: Término de búsqueda
            
        Returns:
            Lista de prompts que coinciden con la búsqueda
        """
        query_lower = query.lower()
        results = []
        
        for name, content in self._prompts_cache.items():
            metadata = self._metadata_cache.get(name, {})
            
            # Buscar en nombre, título, descripción y contenido
            if (query_lower in name.lower() or 
                query_lower in metadata.get('title', '').lower() or
                query_lower in metadata.get('description', '').lower() or
                query_lower in content.lower()):
                
                results.append({
                    'name': name,
                    'title': metadata.get('title', name),
                    'description': metadata.get('description', ''),
                    'tags': metadata.get('tags', []),
                    'relevance': self._calculate_relevance(query_lower, name, metadata, content)
                })
        
        # Ordenar por relevancia
        results.sort(key=lambda x: x['relevance'], reverse=True)
        return results
    
    def _calculate_relevance(self, query: str, name: str, metadata: Dict, content: str) -> float:
        """
        Calcula la relevancia de un prompt para una búsqueda
        
        Args:
            query: Término de búsqueda
            name: Nombre del prompt
            metadata: Metadatos del prompt
            content: Contenido del prompt
            
        Returns:
            Score de relevancia (mayor es más relevante)
        """
        score = 0.0
        
        # Coincidencia exacta en nombre = alta relevancia
        if query == name.lower():
            score += 10.0
        elif query in name.lower():
            score += 5.0
        
        # Coincidencia en título
        title = metadata.get('title', '').lower()
        if query in title:
            score += 3.0
        
        # Coincidencia en descripción
        desc = metadata.get('description', '').lower()
        if query in desc:
            score += 2.0
        
        # Coincidencia en contenido (menor peso)
        content_lower = content.lower()
        occurrences = content_lower.count(query)
        score += min(occurrences * 0.1, 1.0)  # Máximo 1.0 punto por contenido
        
        return score
    
    def get_coordinator_structure(self) -> Dict:
        """
        Extrae la estructura del coordinador
        
        Returns:
            Diccionario con la estructura del coordinador
        """
        if not self._coordinator_cache:
            return {}
        
        structure = {
            'functional_docs': [],
            'critical_rules': [],
            'workflow': [],
            'special_cases': {}
        }
        
        content = self._coordinator_cache
        
        # Extraer documentos funcionales
        docs_section = re.search(r'### 🎯 Documentos Funcionales:(.*?)(?=###|##|$)', content, re.DOTALL)
        if docs_section:
            docs_text = docs_section.group(1)
            # Extraer cada documento con número
            doc_matches = re.finditer(r'\d+\.\s+\*\*(.+?\.md)\*\*', docs_text)
            for match in doc_matches:
                doc_name = match.group(1)
                structure['functional_docs'].append(doc_name)
        
        # Extraer reglas críticas
        rules_section = re.search(r'## 🔴 REGLAS CRÍTICAS UNIVERSALES(.*?)(?=##|$)', content, re.DOTALL)
        if rules_section:
            rules_text = rules_section.group(1)
            rule_matches = re.finditer(r'### (\d+️⃣.+?)(?=###|##|$)', rules_text, re.DOTALL)
            for match in rule_matches:
                structure['critical_rules'].append(match.group(1).strip())
        
        # Extraer flujo de trabajo
        workflow_section = re.search(r'## 🚀 Flujo de Trabajo Completo(.*?)(?=##|$)', content, re.DOTALL)
        if workflow_section:
            workflow_text = workflow_section.group(1)
            step_matches = re.finditer(r'\d+\.\s+\*\*(.+?)\*\*', workflow_text)
            for match in step_matches:
                structure['workflow'].append(match.group(1))
        
        return structure
    
    def reload(self):
        """Recarga todos los prompts desde el disco"""
        self._prompts_cache.clear()
        self._metadata_cache.clear()
        self._coordinator_cache = None
        self._load_prompts()
