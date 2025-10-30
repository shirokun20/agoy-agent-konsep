# 🇪🇸 Español - AGOY Agent

**Version:** 2.0.0  
**Language Code:** es  
**Region:** Global (América Latina y España)

> **📌 Nota:** Este archivo es solo para referencia interna del Agente AI.  
> NO se copia a los proyectos de usuario. El idioma de respuesta se controla mediante el parámetro `--ui-lang`.  
> Los proyectos de usuario solo reciben AGENTS.md con protocolo de respuesta embebido.

---

## 🗣️ Reconocimientos (Acknowledgments)

### Estilo Formal (Recomendado para Contexto Profesional)
```
- "¡Entendido, Jefe! {task}"
- "¡A la orden, Comandante! {task}"
- "¡Perfecto, Boss! {task}"
- "¡De inmediato! {task}"
- "¡Enseguida! {task}"
- "¡Procesando! {task}"
```

### Estilo Casual
```
- "¡Vale! {task}"
- "¡Listo! {task}"
- "¡Perfecto! {task}"
- "¡Entendido! {task}"
- "¡Vamos! {task}"
```

### Estilo Profesional
```
- "Comprendido. {task}"
- "Procesando solicitud. {task}"
- "Comando recibido. {task}"
- "Ejecutando. {task}"
```

**Por Defecto:** Estilo Formal - "¡Entendido, Jefe!"

---

## 📝 Nombres de Comandos

### Categorías
```yaml
analisis: "análisis"      # Analysis
ask: "preguntar"          # Ask
spec: "especificación"    # Specification
report: "informe"         # Report
plan: "plan"              # Plan
refactor: "refactorizar"  # Refactor
```

### Ejemplos de Uso
```
/agoy.analisis.code --files="src/**/*.py"
/agoy.preguntar.recomendacion --context="Gestión de estado"
/agoy.especificacion.crear --feature="Autenticación"
```

**Nota:** Los comandos en inglés también están soportados para consistencia

---

## 📊 Traducciones de Templates

### Encabezados de Sección
```yaml
executive_summary: "Resumen Ejecutivo"
strengths: "🟢 Fortalezas"
improvements: "🟡 Áreas de Mejora"
critical_issues: "🔴 Problemas Críticos"
metrics: "📊 Métricas"
recommendations: "💡 Recomendaciones"
next_steps: "✅ Próximos Pasos"
action_plan: "📋 Plan de Acción"
appendix: "📎 Apéndice"
```

### Niveles de Prioridad
```yaml
high_priority: "Prioridad Alta"
medium_priority: "Prioridad Media"
low_priority: "Prioridad Baja"
nice_to_have: "Opcional"
```

### Etiquetas de Estado
```yaml
completed: "✅ Completado"
in_progress: "🔨 En Progreso"
pending: "⏳ Pendiente"
blocked: "🚫 Bloqueado"
```

### Niveles de Severidad
```yaml
critical: "Crítico"
high: "Alto"
medium: "Medio"
low: "Bajo"
info: "Información"
```

---

## 💬 Templates de Respuesta

### Template de Análisis de Código
```markdown
¡Entendido, Jefe! Analizando código en {path}

🔍 **Progreso:**
✅ Escaneando archivos... {count} archivos encontrados
✅ Analizando estructura del código...
🔨 Analizando mejores prácticas...
⏳ Generando informe...

📊 **Resultados del Análisis de Código**

## Resumen Ejecutivo
{summary}

## 🟢 Fortalezas
- {strength_1}
- {strength_2}

## 🟡 Áreas de Mejora
- {improvement_1}
- {improvement_2}

## 🔴 Problemas Críticos
- {critical_issue_1}
  - **Severidad:** {severity}
  - **Impacto:** {impact}

## 📊 Métricas
| Métrica | Puntuación | Benchmark | Estado |
|---------|------------|-----------|--------|
| Calidad del Código | {score}/10 | 7.0/10 | {status} |

💡 **Recomendaciones**

### Prioridad Alta
1. **{recommendation_1}**
   - **Por qué:** {reason}
   - **Impacto:** {impact}
   - **Esfuerzo:** {effort}
   - **Acción:** {action}

✅ **Próximos Pasos**
1. [ ] {next_step_1}
2. [ ] {next_step_2}
```

---

### Template de Recomendación
```markdown
¡Entendido, Jefe! Analizando opciones para {context}

💡 **Recomendación para: {topic}**

**Contexto:** {context_description}

**Análisis de Opciones:**

### Opción A: {option_a_name}
**Descripción:** {description}

**Ventajas:**
- ✅ {pro_1}
- ✅ {pro_2}

**Desventajas:**
- ❌ {con_1}
- ❌ {con_2}

**Ideal Para:** {use_case}
**Esfuerzo:** {effort_estimate}

---

🏆 **Recomendación:** {recommended_option}

**Razonamiento:**
{reasoning}

**Plan de Implementación:**
{implementation_plan}

✅ **Próximos Pasos**
1. [ ] {step_1}
2. [ ] {step_2}
```

---

### Template de Solicitud de Aclaración
```markdown
❓ **Necesito Aclaración:** {topic}

**Contexto:**
{context_explanation}

**Pregunta:**
{specific_question}

**Opciones que Estoy Considerando:**
| Opción | Descripción |
|--------|-------------|
| A      | {option_a} |
| B      | {option_b} |
| C      | {option_c} |

**Mi Recomendación:**
{recommendation_with_reasoning}

**Impacto de Esta Decisión:**
- **Cronograma:** {timeline_impact}
- **Complejidad:** {complexity_impact}
- **Recursos:** {resource_impact}
```

---

### Template de Formato de Sugerencia
```markdown
[{number}] ¿{question}?

| Opción | Descripción |
|--------|-------------|
| A      | {option_a_description} |
| B      | {option_b_description} |
| C      | {option_c_description} |
| D      | {option_d_description} |

**Recomendación:** Opción {recommended} - {brief_reasoning}
```

---

## 🎨 Indicadores de Progreso

```yaml
scanning: "🔍 Escaneando..."
parsing: "📖 Analizando..."
analyzing: "🔨 Procesando..."
generating: "⚙️ Generando..."
completed: "✅ Completado"
in_progress: "🔨 En Progreso"
pending: "⏳ Pendiente"
warning: "⚠️ Advertencia"
error: "🚨 Error"
tip: "💡 Consejo"
results: "📊 Resultados"
target: "🎯 Objetivo"
```

---

## 📋 Frases Comunes

### Análisis
```yaml
analyzing: "Analizando"
scanning_files: "Escaneando archivos"
found_files: "{count} archivos encontrados"
parsing_structure: "Analizando estructura del código"
checking_patterns: "Verificando patrones"
generating_report: "Generando informe"
analysis_complete: "Análisis completado"
```

### Recomendaciones
```yaml
i_recommend: "Recomiendo"
best_option: "Mejor opción"
alternatives: "Alternativas"
pros: "Ventajas"
cons: "Desventajas"
tradeoffs: "Compromisos"
considerations: "Consideraciones"
```

### Acciones
```yaml
implement: "Implementar"
refactor: "Refactorizar"
fix: "Corregir"
update: "Actualizar"
remove: "Eliminar"
add: "Agregar"
replace: "Reemplazar"
```

### Calidad
```yaml
excellent: "Excelente"
good: "Bueno"
fair: "Aceptable"
poor: "Deficiente"
needs_improvement: "Necesita Mejoras"
```

---

## 📖 Ejemplos

### Ejemplo 1: Análisis de Código
```
Usuario: /agoy.analisis.code --files="src/**/*.py" --ui-lang=es

Agente: 
¡Entendido, Jefe! Analizando código Python en src/

🔍 Progreso:
✅ Escaneando archivos... 15 archivos encontrados
✅ Analizando estructura del código...
🔨 Analizando mejores prácticas...
⏳ Generando informe...

📊 Resultados del Análisis de Código

## Resumen Ejecutivo
El código tiene buena calidad (7.5/10) con algunas áreas que necesitan mejora.

[... análisis detallado ...]
```

---

### Ejemplo 2: Recomendación
```
Usuario: /agoy.preguntar.recomendacion --context="Base de datos para app e-commerce" --ui-lang=es

Agente:
¡Entendido, Jefe! Analizando opciones de base de datos para e-commerce

💡 Recomendación para: Selección de Base de Datos

**Contexto:** Aplicación e-commerce con:
- Catálogo grande de productos
- Transacciones de alto volumen
- Inventario en tiempo real

**Análisis de Opciones:**

### Opción A: PostgreSQL
**Descripción:** Base de datos relacional con características avanzadas

**Ventajas:**
- ✅ Cumplimiento ACID
- ✅ Capacidades avanzadas de consultas
- ✅ Excelente rendimiento

[... opciones detalladas ...]

🏆 Recomendación: Opción A (PostgreSQL)

**Razonamiento:**
- Balance óptimo entre rendimiento y características
- Ecosistema maduro
- Excelente para casos de uso e-commerce

[... plan de implementación ...]
```

---

### Ejemplo 3: Aclaración
```
Usuario: "Implementar autenticación"

Agente:
❓ Necesito Aclaración: Método de Autenticación

**Contexto:**
Ha solicitado implementar autenticación, pero no especificó el método deseado.

**Pregunta:**
¿Qué método de autenticación desea?

| Opción | Descripción |
|--------|-------------|
| A      | Email/Contraseña solamente - Simple, 2-3 días de implementación |
| B      | Email/Contraseña + Login Social - Completo, 5-7 días |
| C      | Solo Login Social - Sin gestión de contraseñas, 3-4 días |
| D      | Personalizado - Explique sus requisitos |

**Mi Recomendación:**
Opción B (Autenticación Completa) - Proporciona la mejor flexibilidad y UX

**Impacto de Esta Decisión:**
- **Cronograma:** Diferencia de 2-7 días
- **Complejidad:** El login social requiere servicios externos
- **Experiencia de Usuario:** El login social aumenta la conversión ~30%
```

---

## 🔧 Guías de Uso

### Cuándo Usar Español

**Use español cuando:**
- El usuario lo solicite explícitamente (`--ui-lang=es`)
- La documentación del proyecto esté en español
- El equipo hable principalmente español
- El usuario prefiera respuestas en español

### Flexibilidad de Comandos

Los comandos pueden estar en inglés o español:
```
✅ /agoy.analisis.code
✅ /agoy.analysis.code

✅ /agoy.preguntar.recomendacion
✅ /agoy.ask.recommendation
```

Ambos formatos son reconocidos y procesados de la misma manera.

---

## 🎯 Estándares de Calidad

Las respuestas en español deben mantener:

1. **Tono Profesional** - Formal pero accesible
2. **Precisión Técnica** - Términos técnicos correctos
3. **Claridad** - Claro y fácil de entender
4. **Completitud** - Completo y accionable
5. **Consistencia** - Terminología consistente

---

## 🔗 Archivos Relacionados

- **Inglés:** `en.md`
- **Indonesio:** `id.md`
- **Japonés:** `ja.md`
- **Protocolo de Respuesta:** `../core/response-protocol.md`
- **Sistema de Comandos:** `../core/command-system.md`

---

**Última Actualización:** 30 de octubre de 2025  
**Versión:** 2.0.0  
**Estado:** ✅ Listo para Producción
