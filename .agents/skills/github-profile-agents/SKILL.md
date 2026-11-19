---
name: github-profile-agents
description: >-
  Multi-agent workflow for planning, drafting (English & Spanish in parallel),
  and critically reviewing a GitHub Profile README using the Elephant and Goldfish method.
  Activate this skill whenever the user wants to interview, update, generate, or audit
  their GitHub profile README.md and README.es.md.
---

# GitHub Profile Multi-Agent System (Planner + EN/ES + Elephant & Goldfish)

Esta skill define el protocolo completo de 4 roles agénticos para diseñar, redactar y auditar la portada bilingüe de GitHub (`README.md` en inglés y `README.es.md` en español).

## Arquitectura de los 4 Roles

1. **Agente Planificador (`profile-planner`)**:
   - Inspecciona el `README.md` actual para detectar información obsoleta.
   - Realiza una entrevista estructurada al usuario (rol actual, seniority/enfoque, stack tecnológico vigente, proyectos o logros destacados, intereses actuales como AI/Agentic Workflows, canales de contacto y estilo visual).
   - Consolida las respuestas en `.agents/state/profile_brief.json` siguiendo el esquema [brief_schema.json](./references/brief_schema.json).

2. **Agentes Redactores Bilingües en Paralelo (`writer-en` y `writer-es`)**:
   - Se ejecutan de manera concurrente mediante `parallel()` dentro de `run_workflow`.
   - `writer-en` produce `README.md` (portada por defecto en inglés) con enlace superior a `./README.es.md`.
   - `writer-es` produce `README.es.md` (versión en español con redacción natural y técnica, no traducción robótica) con enlace superior a `./README.md`.

3. **Agente Revisor Crítico "Elephant & Goldfish" (`goldfish-critic` + `elephant-critic`)**:
   - **Goldfish (Pensamiento Aislado / Contexto Cero)**: Instancia efímera (`await agent(...)`) que **no tiene acceso** al `profile_brief.json` ni a la entrevista. Evalúa únicamente los `README` resultantes como un lector crítico externo que entra por primera vez al perfil durante 10 segundos. Detecta ruido visual, frases genéricas, problemas de jerarquía o enlaces rotos.
   - **Elephant (Memoria Completa y Stateful)**: Instancia con estado (`elephant = agent(...)` llamada con `await elephant(...)` a través de las iteraciones) que **sí conoce** el `profile_brief.json` completo y recuerda las rondas anteriores. Audita que no existan datos inventados (cero alucinaciones), que haya paridad exacta entre inglés y español, y que las observaciones del Goldfish se corrijan sin omitir requisitos del usuario.

4. **Agente Publicador y Verificador en Vivo (`github-publisher`)**:
   - Empaqueta los cambios aprobados en un commit semántico y ejecuta `git push origin main`.
   - Comprueba en tiempo real contra GitHub (`git ls-remote`, GitHub API y `raw.githubusercontent.com`) que el nuevo SHA y las portadas `README.md` y `README.es.md` estén publicadas y visibles en `github.com/JorgeFi18`.

## Pasos de Ejecución

1. **Entrevista y Brief**:
   Ejecuta la entrevista del Planificador y guarda el JSON resultante en `.agents/state/profile_brief.json`.
2. **Orquestación con `run_workflow` (Redacción + Crítica)**:
   Invoca la herramienta `run_workflow` apuntando al script:
   `ScriptPath="/Users/usuario/Documents/Personal/JorgeFi18/workflows/profile_factory.py"`
3. **Verificación Local**:
   Revisa el reporte consolidado en `.agents/state/review_report.md` y confirma que `README.md` y `README.es.md` hayan sido generados y aprobados por ambos críticos.
4. **Publicación y Verificación en Vivo en GitHub**:
   Invoca al subagente `github-publisher` o ejecuta `run_workflow` con:
   `ScriptPath="/Users/usuario/Documents/Personal/JorgeFi18/workflows/publish_and_verify.py"`
