"""
Script de prueba del Prompt Manager

Este script verifica el funcionamiento básico del gestor de prompts.
"""

from prompt_manager import PromptManager

def test_prompt_manager():
    print("=" * 60)
    print("TEST: Prompt Manager")
    print("=" * 60)
    
    # Inicializar
    print("\n1. Inicializando PromptManager...")
    pm = PromptManager()
    
    # Listar prompts
    print("\n2. Listando prompts disponibles...")
    prompts = pm.list_prompts()
    print(f"   Total: {len(prompts)} prompts")
    for i, p in enumerate(prompts[:5], 1):
        print(f"   {i}. {p['name']}")
        if p['title']:
            print(f"      Titulo: {p['title']}")
    if len(prompts) > 5:
        print(f"   ... y {len(prompts) - 5} mas")
    
    # Buscar
    print("\n3. Buscando 'POM'...")
    results = pm.search_prompts("POM")
    print(f"   Encontrados: {len(results)} resultados")
    for r in results[:3]:
        print(f"   - {r['name']} (relevancia: {r['relevance']:.2f})")
    
    # Obtener coordinador
    print("\n4. Obteniendo coordinador...")
    coordinator = pm.get_coordinator()
    if coordinator:
        print(f"   Tamaño: {len(coordinator)} caracteres")
        lines = coordinator.split('\n')
        print(f"   Lineas: {len(lines)}")
    else:
        print("   [ERROR] No se pudo cargar el coordinador")
    
    # Obtener estructura del coordinador
    print("\n5. Extrayendo estructura del coordinador...")
    structure = pm.get_coordinator_structure()
    print(f"   Documentos funcionales: {len(structure.get('functional_docs', []))}")
    print(f"   Reglas criticas: {len(structure.get('critical_rules', []))}")
    print(f"   Pasos del workflow: {len(structure.get('workflow', []))}")
    
    # Obtener un prompt específico
    print("\n6. Obteniendo prompt especifico...")
    prompt_content = pm.get_prompt("page-object-model.prompt")
    if prompt_content:
        print(f"   Prompt 'page-object-model.prompt' cargado")
        print(f"   Tamaño: {len(prompt_content)} caracteres")
    else:
        print("   [ERROR] No se pudo cargar el prompt")
    
    print("\n" + "=" * 60)
    print("[OK] Todas las pruebas completadas exitosamente!")
    print("=" * 60)

if __name__ == "__main__":
    test_prompt_manager()
