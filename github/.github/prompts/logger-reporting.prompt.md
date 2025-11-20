# Logger y Reporting - Sistema Obligatorio

## 🔴 IMPLEMENTACIÓN OBLIGATORIA

El sistema de logging y reporting debe estar integrado en **todas las pruebas** sin excepción.

## 🏗️ Arquitectura:

### 1️⃣ **TestBase** (Clase Base de Tests)
- Todas las pruebas deben heredar de `TestBase`.
- `TestBase` incluye automáticamente:
  - Inicialización del logger.
  - Inicialización del sistema de reporting.
  - Hooks de pytest para captura automática.

### 2️⃣ **logger_module.py** (Módulo de Logging)
- Ubicación: `/logger/logger_module.py`
- Funcionalidades:
  - **Registrar CADA PASO (step) ejecutado** durante la prueba de forma detallada.
  - Capturar timestamp de inicio y fin de cada paso.
  - Registrar estado (éxito, fallo, warning, skip).
  - Capturar detalles adicionales:
    - Selectores utilizados.
    - Valores ingresados (sin datos sensibles).
    - Resultados de aserciones.
    - **Screenshots en pasos trascendentales**.
    - **Screenshots AUTOMÁTICOS en TODOS los fallos**.
  - **Integrado por defecto con reporting**.

## 📸 Estrategia de Screenshots (OBLIGATORIA):

### ✅ Screenshots en Pasos Trascendentales:
- Login exitoso
- Navegación a página principal
- Confirmación de transacciones
- Mensajes de éxito
- Cambios de estado importantes
- Modales críticos

### ✅ Screenshots Automáticos en Fallos:
- **SIEMPRE** capturar screenshot cuando:
  - Una aserción falla
  - Un elemento no se encuentra
  - Timeout de espera
  - Excepción no controlada
  - Test marcado como FAILED

### 📝 Nomenclatura de Screenshots:
```
{timestamp}_{test_name}_{step_name}_{status}.png

Ejemplos:
2025-11-03_11-29-24-129_test_login_exitoso_step_01_ingreso_usuario_success.png
2025-11-03_11-29-30-456_test_login_exitoso_step_03_click_login_success.png
2025-11-03_11-32-15-789_test_transferencia_step_05_confirmar_FAILED.png
```

### 3️⃣ **reporting.py** (Módulo de Reportes)
- Ubicación: `/logger/reporting.py`
- Funcionalidades:
  - Consumir logs generados por `logger_module.py`.
  
**🔵 Reporte Individual por Corrida:**
  - Generar reporte individual por test en formato JSON.
  - Generar reporte HTML individual por corrida de tests.
  - HTML Colorful con estilo profesional en la gama de los azules y morados.
  - Diferenciación por timestamp de ejecución.
  - **✨ INCLUIR BOTÓN "Ver Steps" expandible para cada test:**
    - Al hacer click, expandir/colapsar la vista de todos los steps ejecutados.
    - Mostrar para cada step:
      - Número de paso
      - Nombre del paso
      - Estado (ÉXITO/FALLO)
      - Duración en ms
      - Acción ejecutada
      - Detalles adicionales (selector, valores, etc.)
      - Screenshot si existe
      - Mensaje de error si el paso falló
    - Estilos visuales diferenciados por estado del step (verde para éxito, rojo para fallo).
    - JavaScript simple para toggle de visibilidad.
  - Incluir en reporte individual:
    - Nombre de la prueba.
    - Lista de tests ejecutados en esa corrida.
    - Listado de los Steps by Steps capturados en el logger (EXPANDIBLE).
    - Estado de cada test (PASS/FAIL/SKIP).
    - Timeline de acciones por test.
    - Screenshots embebidos.
    - Métricas de la corrida específica:
      - Duración total.
      - Cantidad de tests (total, passed, failed, skipped).
      - % de éxito.
      - Fecha y hora de ejecución.

**🔵 Reporte Consolidado Histórico:**
  - Consumir TODOS los archivos JSON generados en corridas previas.
  - Generar un HTML consolidado con:
    - HTML Colorful con estilo profesional en la gama de los azules y morados.
    - Tabla/gráfico de todas las corridas históricas.
    - El gráfico debe mostrar el "Pass Rate".
    - Se debe mostrar el nombre de las pruebas.
    - Tendencias de éxito/fallo a lo largo del tiempo.
    - Tests más inestables (mayor tasa de fallo).
    - Comparación entre corridas.
    - Filtros por fecha, ambiente, funcionalidad.
    - Drill-down a reportes individuales.

## 🔄 Flujo de Integración:

```python
# Estructura de TestBase (ejemplo)
class TestBase:
    """Clase base para todos los tests"""
    
    @pytest.fixture(autouse=True, scope="session")
    def setup_session(self):
        """Setup para toda la sesión de tests"""
        # Inicializar ID único de corrida
        self.run_id = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        self.reporter = Reporting(run_id=self.run_id)
        
        yield
        
        # Al finalizar la sesión, generar reportes
        self.reporter.generate_run_report()  # HTML individual de la corrida
        self.reporter.generate_consolidated_report()  # HTML histórico
    
    @pytest.fixture(autouse=True)
    def setup_test(self, page, request):
        """Setup automático para cada test"""
        # Inicializar logger para este test específico
        self.logger = LoggerModule(
            run_id=self.run_id,
            test_name=request.node.name,
            page=page  # Para capturas de screenshot
        )
        
        # Configurar página
        self.page = page
        
        yield
        
        # Si el test falló, capturar screenshot final
        if request.node.rep_call.failed:
            self.logger.capture_screenshot("test_final_FAILED")
        
        # Finalizar y guardar JSON del test
        self.logger.finalize()
        self.logger.save_json()  # Guarda {timestamp}_{test_name}.json
    
    def log_step(self, step_name, action, capture_screenshot=False):
        """Helper para logging detallado de pasos"""
        self.logger.log_step_start(step_name, action)
        try:
            result = action()
            self.logger.log_step_success(step_name)
            if capture_screenshot:
                self.logger.capture_screenshot(f"{step_name}_success")
            return result
        except Exception as e:
            self.logger.log_step_failed(step_name, str(e))
            self.logger.capture_screenshot(f"{step_name}_FAILED")  # Automático en fallo
            raise
```

## 📊 Datos a Registrar:

### Por Step (en cada JSON de test):
```json
{
  "run_id": "2025-11-03_11-29-24",
  "test_name": "test_login_exitoso",
  "status": "PASSED",
  "duration_total_ms": 5234,
  "timestamp_inicio": "2025-11-03T11:29:24.129Z",
  "timestamp_fin": "2025-11-03T11:29:29.363Z",
  "steps": [
    {
      "step_number": 1,
      "step_name": "navegar_a_login",
      "timestamp_inicio": "2025-11-03T11:29:24.129Z",
      "timestamp_fin": "2025-11-03T11:29:24.856Z",
      "accion": "Navegar a página de login",
      "selector": null,
      "estado": "exito",
      "duracion_ms": 727,
      "screenshot": "2025-11-03_11-29-24-856_test_login_exitoso_navegar_a_login_success.png",
      "detalles": {
        "url": "https://example.com/login"
      }
    },
    {
      "step_number": 2,
      "step_name": "ingresar_usuario",
      "timestamp_inicio": "2025-11-03T11:29:24.857Z",
      "timestamp_fin": "2025-11-03T11:29:25.234Z",
      "accion": "Ingresar nombre de usuario",
      "selector": "xpath=//*[@id='username']",
      "estado": "exito",
      "duracion_ms": 377,
      "screenshot": null,
      "detalles": {
        "valor_ingresado": "usuario_test"
      }
    },
    {
      "step_number": 3,
      "step_name": "ingresar_password",
      "timestamp_inicio": "2025-11-03T11:29:25.235Z",
      "timestamp_fin": "2025-11-03T11:29:25.512Z",
      "accion": "Ingresar contraseña",
      "selector": "xpath=//*[@name='password']",
      "estado": "exito",
      "duracion_ms": 277,
      "screenshot": null,
      "detalles": {
        "valor_ingresado": "***OCULTO***"
      }
    },
    {
      "step_number": 4,
      "step_name": "click_boton_login",
      "timestamp_inicio": "2025-11-03T11:29:25.513Z",
      "timestamp_fin": "2025-11-03T11:29:27.890Z",
      "accion": "Click en botón de login",
      "selector": "xpath=//*[@id='login-button']",
      "estado": "exito",
      "duracion_ms": 2377,
      "screenshot": "2025-11-03_11-29-27-890_test_login_exitoso_click_boton_login_success.png",
      "detalles": {
        "accion_realizada": "click"
      }
    },
    {
      "step_number": 5,
      "step_name": "verificar_login_exitoso",
      "timestamp_inicio": "2025-11-03T11:29:27.891Z",
      "timestamp_fin": "2025-11-03T11:29:29.363Z",
      "accion": "Verificar que el login fue exitoso",
      "selector": "xpath=//*[@id='welcome-message']",
      "estado": "exito",
      "duracion_ms": 1472,
      "screenshot": "2025-11-03_11-29-29-363_test_login_exitoso_verificar_login_exitoso_success.png",
      "detalles": {
        "valor_esperado": "Bienvenido",
        "valor_actual": "Bienvenido usuario_test",
        "asercion": "passed"
      }
    }
  ],
  "marks": ["banco_patagonia", "qa", "login", "login_exitoso"],
  "environment": "qa",
  "total_screenshots": 3
}
```

### Reporte Individual de Corrida (run_report.json):
```json
{
  "run_id": "2025-11-03_11-29-24",
  "timestamp": "2025-11-03T11:29:24.000Z",
  "environment": "qa",
  "total_tests": 15,
  "passed": 12,
  "failed": 2,
  "skipped": 1,
  "duration_total_ms": 125340,
  "success_rate": 80.0,
  "tests": [
    {
      "test_name": "test_login_exitoso",
      "status": "PASSED",
      "duration_ms": 5234,
      "total_steps": 5,
      "screenshots_captured": 3,
      "json_file": "2025-11-03_11-29-24_test_login_exitoso.json"
    },
    {
      "test_name": "test_transferencia_fallida",
      "status": "FAILED",
      "duration_ms": 8765,
      "total_steps": 8,
      "screenshots_captured": 5,
      "json_file": "2025-11-03_11-32-10_test_transferencia_fallida.json",
      "error": "AssertionError: Saldo insuficiente no detectado"
    }
  ]
}
```

### Reporte Consolidado Histórico (estructura que consume):
```json
{
  "generated_at": "2025-11-03T11:34:00.000Z",
  "total_runs": 50,
  "runs": [
    {
      "run_id": "2025-11-03_11-29-24",
      "date": "2025-11-03",
      "environment": "qa",
      "total_tests": 15,
      "passed": 12,
      "failed": 2,
      "success_rate": 80.0,
      "report_file": "2025-11-03/11-29-24/run_report.html"
    }
  ],
  "trends": {
    "average_success_rate": 85.5,
    "most_unstable_tests": [
      {
        "test_name": "test_transferencia_internacional",
        "total_runs": 50,
        "failures": 15,
        "failure_rate": 30.0
      }
    ]
  }
}
```

## ✅ Buenas Prácticas:

1. **Herencia Obligatoria**: Todos los tests heredan de `TestBase`.
2. **No Desactivar**: El logging/reporting NO puede ser desactivado.
3. **Logs Limpios**: No registrar datos sensibles (passwords, tokens) - usar "***OCULTO***".
4. **Logging Detallado por Step**:
   - Cada paso debe ser registrado individualmente.
   - Incluir número de step, nombre descriptivo, y duración.
5. **Screenshots Estratégicos**:
   - **SIEMPRE** en pasos trascendentales (login, confirmaciones, validaciones).
   - **SIEMPRE y AUTOMÁTICAMENTE** en fallos.
   - Nomenclatura con timestamp para fácil identificación.
6. **Reportes Persistentes**: Guardar en `/reports` con timestamp en nombre de archivo.
7. **Generación Automática**:
   - JSON por cada test al finalizar el test.
   - HTML individual al finalizar la corrida (session teardown).
   - HTML consolidado actualizado después de cada corrida.
8. **Retención de Datos**: Mantener historial de al menos 90 días.
9. **Integración con CI/CD**: 
   - Los reportes HTML individuales como artifacts.
   - El consolidado accesible vía URL estática.
10. **Performance**: 
    - Generación de consolidado debe ser asíncrona.
    - No bloquear finalización de tests por reportes.
    - Screenshots en formato PNG comprimido.

## 📁 Estructura de Archivos Generados:

```
/reports
  2025-11-03_11-29-24_run_report.html           ← Reporte HTML de corrida individual
  2025-11-03_11-29-24_run_report.json           ← Metadata de corrida
  2025-11-03_11-29-24_test_login_exitoso.json   ← JSON de test individual
  2025-11-03_11-29-24_test_login_fallido.json
  2025-11-03_11-29-24_test_transferencia.json
  
  2025-11-03_14-45-30_run_report.html           ← Otra corrida
  2025-11-03_14-45-30_run_report.json
  2025-11-03_14-45-30_test_*.json
  
  2025-11-02_09-15-10_run_report.html           ← Corrida de día anterior
  2025-11-02_09-15-10_run_report.json
  2025-11-02_09-15-10_test_*.json
  
  consolidated_report.html                       ← Reporte consolidado histórico
  consolidated_data.json                         ← Datos del consolidado
  
  /screenshots  ← Carpeta centralizada de screenshots
    2025-11-03_11-29-24-856_test_login_exitoso_navegar_a_login_success.png
    2025-11-03_11-29-27-890_test_login_exitoso_click_boton_login_success.png
    2025-11-03_11-29-29-363_test_login_exitoso_verificar_login_exitoso_success.png
    2025-11-03_11-32-15-789_test_transferencia_step_05_confirmar_FAILED.png
    2025-11-03_14-45-35-123_test_otro_paso_success.png
```

**Nota**: Todos los archivos usan timestamp en el nombre para fácil identificación y ordenamiento cronológico.

## 📊 Estructura de los Reportes:

### 🔵 Reporte Individual de Corrida (run_report.html):
- Encabezado con información de la corrida:
  - Run ID y timestamp
  - Ambiente (dev, qa, prod)
  - Resumen de resultados (total, passed, failed, skipped)
  - Duración total
  - % de éxito
- Tabla de tests ejecutados:
  - Nombre del test
  - Estado (PASSED/FAILED/SKIPPED)
  - Duración
  - Link al JSON con detalles
- Timeline visual de ejecución
- Screenshots de fallos embebidos

### 🔵 Reporte Consolidado Histórico (consolidated_report.html):
- Dashboard con métricas generales:
  - Total de corridas históricas
  - Gráfico de tendencia de éxito (últimas 30 corridas)
  - % promedio de éxito
- Tabla de corridas históricas:
  - Fecha y hora
  - Ambiente
  - Total tests / Passed / Failed
  - % de éxito
  - Link al reporte individual
- Sección de análisis:
  - Tests más inestables
  - Tests con mayor tiempo de ejecución
  - Comparación entre ambientes
- Filtros interactivos:
  - Por rango de fechas
  - Por ambiente
  - Por funcionalidad (marks)
  - Por estado

## 🚫 PROHIBIDO:

- Crear tests que NO hereden de `TestBase`.
- Desactivar logging/reporting en tests individuales.
- Hardcodear rutas de reportes (usar configuración centralizada).
- Olvidar documentar métodos que generan logs.
- Eliminar archivos JSON históricos sin criterio de retención.
- Modificar manualmente los reportes generados.
- Generar reportes consolidados sin consumir todos los JSON disponibles.
- **NO registrar passwords u otros datos sensibles** en logs o screenshots.
- **NO omitir screenshots en fallos** - siempre deben capturarse automáticamente.
- Usar carpetas con timestamps en lugar de nombres de archivo con timestamps.
- **NO crear tests sin los 4 marks obligatorios de pytest** (banco_patagonia, ambiente, funcionalidad, caso).
