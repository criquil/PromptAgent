# Pytest Marks - USO OBLIGATORIO Y CRÍTICO V3

## 🚀 Integración con Copilot
Copilot debe:
- **VERIFICAR OBLIGATORIAMENTE que todos los tests incluyan pytest marks** (ver sección "Pytest Marks - USO OBLIGATORIO").
- Validar que todos los tests tengan los 4 marks obligatorios antes de ejecutar.
- Generar reportes de coverage de marks para validación de calidad.
- **Bloquear ejecución** de tests sin marks obligatorios.
- **Documentar marks** en reportes de CI/CD para trazabilidad.

## 🏷️ Pytest Marks - USO OBLIGATORIO Y CRÍTICO

### 🔴 REGLA CRÍTICA: Todos los Tests DEBEN tener Marks

**NINGÚN TEST puede ser creado o ejecutado sin los pytest marks obligatorios.** 

### ⚙️ Criticidad: Uso en Pipelines de CI/CD

**La obligatoriedad de los marks NO es arbitraria** - es CRÍTICA porque **los pipelines de CI/CD los utilizan para filtrar y ejecutar tests selectivamente**.

#### 🚀 Uso Real en Pipelines:

Los marks son la **única forma** de controlar qué tests se ejecutan en cada etapa del pipeline:

```yaml
# Pipeline de CI/CD - Ejemplo Real
stages:
  - smoke_tests
  - regression_qa
  - regression_prod
  - deployment

# Stage 1: Smoke tests en cada commit
smoke_tests:
  script:
    - pytest -m "smoke and qa"
  # Solo ejecuta tests marcados con smoke + qa
  # Sin estos marks, no se ejecuta NADA

# Stage 2: Regresión completa en QA (nightly)
regression_qa:
  script:
    - pytest -m "qa and not slow"
  # Ejecuta todos los tests de QA excepto lentos
  # Sin mark 'qa', el test NO se ejecuta en este ambiente

# Stage 3: Tests de producción (pre-deploy)
regression_prod:
  script:
    - pytest -m "prod and critical"
  # Solo tests críticos validados para producción
  # Sin mark 'prod', el test NUNCA llegará a producción

# Stage 4: Tests por funcionalidad (deploy parcial)
deploy_transferencias:
  script:
    - pytest -m "transferencias and prod"
  # Deploy selectivo de una funcionalidad
  # Sin mark de funcionalidad, no se puede hacer deploy parcial
```

#### 💥 Consecuencias de NO usar Marks:

1. **Test NO se ejecuta en pipelines**: Los filtros no encontrarán el test
2. **Deploy bloqueado**: Sin validación, el deploy se detiene
3. **Pérdida de visibilidad**: Reportes consolidados no categorizan el test
4. **Imposible ejecución selectiva**: No se puede ejecutar por ambiente o feature
5. **Fallo en CI/CD**: El pipeline puede fallar por falta de tests mínimos

#### 📊 Ejemplo Real de Ejecución en Pipeline:

```bash
# Commit en rama develop → Ejecuta smoke tests de QA
Pipeline ejecuta: pytest -m "smoke and qa"
✅ Encuentra: test_login_exitoso (tiene marks correcto)
❌ NO ejecuta: test_sin_marks (no tiene marks, es ignorado)

# Merge a QA → Ejecuta regresión completa de QA
Pipeline ejecuta: pytest -m "qa"
✅ Ejecuta: 150 tests con mark 'qa'
❌ IGNORA: 10 tests sin marks → Estos tests NUNCA se ejecutan

# Deploy a producción → Solo tests críticos validados
Pipeline ejecuta: pytest -m "prod and critical"
✅ Ejecuta: 50 tests marcados para producción
❌ Bloquea: Tests sin mark 'prod' no han sido validados
```

### ✅ Marks OBLIGATORIOS (Todos los tests deben incluirlos):

#### 1️⃣ **@pytest.mark.banco_patagonia** (SIEMPRE)
- **Obligatorio en TODOS los tests sin excepción**
- **Uso en Pipeline**: Filtra tests del proyecto en repositorios compartidos
- Identifica que el test pertenece al proyecto Banco Patagonia
- Permite filtrar tests del proyecto en suites mixtas
- **Comando Pipeline**: `pytest -m "banco_patagonia"`

#### 2️⃣ **@pytest.mark.{ambiente}** (OBLIGATORIO)
- **Uso en Pipeline**: **CRÍTICO** - determina en qué ambiente se ejecuta el test
- Indica el ambiente objetivo del test
- Valores permitidos: `dev`, `qa`, `uat`, `prod`
- Permite ejecución selectiva por ambiente
- **Comandos Pipeline**:
  ```bash
  pytest -m "dev"      # Pipeline de desarrollo
  pytest -m "qa"       # Pipeline de QA/testing
  pytest -m "uat"      # Pipeline de UAT/staging
  pytest -m "prod"     # Pipeline de producción
  ```
- **Sin este mark**: El test NO se ejecuta en NINGÚN ambiente

#### 3️⃣ **@pytest.mark.{funcionalidad}** (OBLIGATORIO)
- **Uso en Pipeline**: Permite deploys por funcionalidad (feature toggles)
- Identifica la funcionalidad bajo prueba
- Debe ser descriptivo y en minúsculas
- Permite agrupar tests por feature
- **Comandos Pipeline**:
  ```bash
  pytest -m "login"           # Deploy de login
  pytest -m "transferencias"  # Deploy de transferencias
  pytest -m "pago_servicios"  # Deploy parcial de pagos
  ```
- **Sin este mark**: Imposible hacer deploys selectivos por feature

#### 4️⃣ **@pytest.mark.{caso_especifico}** (OBLIGATORIO)
- **Uso en Pipeline**: Permite ejecución granular y debugging específico
- Describe el caso de prueba específico
- Debe ser único y descriptivo
- Formato: `{funcionalidad}_{variante}`
- **Comandos Pipeline**:
  ```bash
  pytest -m "login_exitoso"                    # Solo casos exitosos
  pytest -m "transferencia_saldo_insuficiente" # Solo caso específico
  ```
- **Sin este mark**: Dificultad para aislar y debuggear tests específicos

### 🎯 Marks Opcionales (Pero Importantes para Pipeline):

```python
@pytest.mark.smoke              # Pipeline: Ejecuta en cada commit
@pytest.mark.regression         # Pipeline: Ejecuta nightly/weekly
@pytest.mark.critical           # Pipeline: Bloquea deploy si falla
@pytest.mark.slow               # Pipeline: Excluye en ejecuciones rápidas
@pytest.mark.skip               # Pipeline: Temporalmente deshabilitado
```

**Uso en Pipeline**:
```bash
# Smoke tests rápidos en cada commit (< 5 min)
pytest -m "smoke and not slow"

# Tests críticos que bloquean producción
pytest -m "critical and prod"

# Regresión completa excluyendo tests lentos
pytest -m "regression and not slow"
```

### 📝 Estructura Completa de Marks:

```python
@pytest.mark.banco_patagonia        # ← OBLIGATORIO (proyecto) - Pipeline: filtro global
@pytest.mark.qa                     # ← OBLIGATORIO (ambiente) - Pipeline: ejecuta en QA
@pytest.mark.login                  # ← OBLIGATORIO (funcionalidad) - Pipeline: deploy selectivo
@pytest.mark.login_exitoso          # ← OBLIGATORIO (caso específico) - Pipeline: ejecución granular
class TestLogin(TestBase):
    """Tests de funcionalidad de login"""
    
    def test_login_con_credenciales_validas(self, page):
        """Verificar login exitoso con credenciales válidas"""
        # Test implementation
        pass
```

### 🎯 Marks Opcionales (Recomendados para Control de Pipeline):

```python
@pytest.mark.smoke              # Pipeline: Ejecuta en CADA commit (< 5 min)
@pytest.mark.regression         # Pipeline: Ejecuta nightly/weekly completo
@pytest.mark.critical           # Pipeline: BLOQUEA deploy si falla
@pytest.mark.slow               # Pipeline: Excluye en ejecuciones rápidas
@pytest.mark.skip               # Pipeline: Temporalmente deshabilitado
@pytest.mark.xfail              # Pipeline: Se espera que falle (no bloquea)
@pytest.mark.parametrize        # Pipeline: Tests parametrizados
```

**Uso Real en Pipeline**:
```bash
# Commit → Solo smoke tests rápidos
pytest -m "smoke and qa and not slow"  # < 5 minutos

# Nightly → Regresión completa
pytest -m "qa and regression"          # Suite completa

# Pre-Producción → Solo críticos
pytest -m "prod and critical"          # Bloquea si falla

# Deploy Selectivo → Por funcionalidad
pytest -m "transferencias and prod"    # Feature-specific
```

### 🚫 PROHIBIDO:

- **Crear tests sin los 4 marks obligatorios** → El test NO se ejecutará en pipeline
- **Usar marks genéricos o ambiguos** (`@pytest.mark.test1`) → Pipeline no puede filtrar
- **Duplicar marks en el mismo test** → Confusión en filtros de pipeline
- **Usar espacios en los nombres de marks** → Sintaxis inválida
- **Usar mayúsculas en marks** → Convención: solo minúsculas y guiones bajos
- **Omitir mark de ambiente** → Pipeline NO ejecutará el test en NINGÚN ambiente

### 💡 Recordatorio Importante:

**Sin los marks correctos, tu test será IGNORADO por el pipeline y NUNCA se ejecutará.**

Los pipelines de CI/CD ejecutan comandos como:
```bash
pytest -m "qa"           # Solo tests con mark 'qa'
pytest -m "smoke"        # Solo tests con mark 'smoke'
pytest -m "prod and critical"  # Combinación de marks
```

**Si tu test no tiene estos marks, el filtro no lo encontrará y NO SE EJECUTARÁ.**

### ✅ Ejemplos Correctos:

```python
# Ejemplo 1: Login exitoso
@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.login
@pytest.mark.login_exitoso
@pytest.mark.smoke
class TestLoginExitoso(TestBase):
    pass

# Ejemplo 2: Transferencia con saldo insuficiente
@pytest.mark.banco_patagonia
@pytest.mark.qa
@pytest.mark.transferencias
@pytest.mark.transferencia_saldo_insuficiente
class TestTransferenciaSaldoInsuficiente(TestBase):
    pass

# Ejemplo 3: Consulta de movimientos
@pytest.mark.banco_patagonia
@pytest.mark.prod
@pytest.mark.consultas
@pytest.mark.consulta_movimientos_recientes
@pytest.mark.regression
class TestConsultaMovimientos(TestBase):
    pass
```

### ❌ Ejemplos INCORRECTOS:

```python
# ❌ INCORRECTO: Faltan marks obligatorios
@pytest.mark.login
class TestLogin(TestBase):
    pass

# ❌ INCORRECTO: Marks con espacios
@pytest.mark.login exitoso
class TestLogin(TestBase):
    pass

# ❌ INCORRECTO: Marks con mayúsculas
@pytest.mark.LOGIN_EXITOSO
class TestLogin(TestBase):
    pass

# ❌ INCORRECTO: Marks genéricos
@pytest.mark.test1
@pytest.mark.prueba
class TestLogin(TestBase):
    pass
```

### 🔍 Ejecución Selectiva con Marks (Uso Real en Pipeline):

```bash
# ========================================
# PIPELINES DE CI/CD - COMANDOS REALES
# ========================================

# Pipeline Stage 1: Smoke tests en cada commit (desarrollo)
pytest -m "smoke and qa and banco_patagonia"

# Pipeline Stage 2: Tests de login en QA
pytest -m "login and qa"

# Pipeline Stage 3: Tests críticos antes de producción
pytest -m "critical and prod"

# Pipeline Stage 4: Regresión completa de QA (nightly)
pytest -m "qa and not slow"

# Pipeline Stage 5: Deploy selectivo de transferencias
pytest -m "transferencias and prod"

# Pipeline Stage 6: Solo tests de smoke excluyendo lentos
pytest -m "smoke and not slow"

# Pipeline Stage 7: Validación completa de producción
pytest -m "prod and banco_patagonia"

# ========================================
# EJECUCIONES MANUALES / DEBUGGING
# ========================================

# Ejecutar solo tests de una funcionalidad específica
pytest -m "pago_servicios"

# Ejecutar tests de múltiples funcionalidades en QA
pytest -m "(login or transferencias) and qa"

# Ejecutar todos los tests excepto los lentos
pytest -m "not slow"

# Ejecutar solo tests críticos de smoke
pytest -m "smoke and critical"
```

### 📊 Integración con Reporting:

Los marks se incluyen automáticamente en:
- **JSON de cada test** → Permite filtrado posterior
- **Reporte individual de corrida** → Agrupa por marks
- **Reporte consolidado histórico** → Tendencias por ambiente/funcionalidad
- **Filtros del dashboard HTML** → Filtros interactivos
- **Análisis de tendencias** → Comparación entre ambientes
- **Métricas de pipeline** → % éxito por ambiente/funcionalidad

### ⚠️ Validación Automática:

El sistema debe validar que:
1. **Todos los tests tengan los 4 marks obligatorios** → Sin ellos, el pipeline los ignora
2. **Los marks sigan la convención de nombres** → Minúsculas, sin espacios
3. **No haya duplicados** → Evitar confusión en filtros
4. **Los valores de ambiente sean válidos** → Solo: dev, qa, uat, prod
5. **El mark 'banco_patagonia' esté presente** → Filtro global del proyecto

**Si un test no cumple con los marks obligatorios:**
- ❌ NO debe ejecutarse localmente
- ❌ NO será encontrado por los filtros del pipeline
- ❌ NO aparecerá en reportes categorizados
- ❌ GENERARÁ un error de validación
- ❌ BLOQUEARÁ el merge/commit en control de calidad

### 🎯 Resumen de Criticidad:

| Mark | Uso en Pipeline | Consecuencia si falta |
|------|-----------------|----------------------|
| `banco_patagonia` | Filtro global del proyecto | Test NO se ejecuta en pipeline del proyecto |
| `{ambiente}` | Determina DÓNDE ejecutar | Test NO se ejecuta en NINGÚN ambiente |
| `{funcionalidad}` | Deploy selectivo por feature | NO se puede hacer deploy parcial |
| `{caso_especifico}` | Ejecución granular | NO se puede aislar para debugging |

**Conclusión**: Los marks NO son decorativos - son el **mecanismo de control** que usa el pipeline para decidir **QUÉ ejecutar, CUÁNDO y DÓNDE**.

## 📝 Logger y Reporting (Obligatorio)
