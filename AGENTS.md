# Workspace Rules — JorgeFi18 GitHub Profile & Agentic Workflow

## Propósito del Repositorio
Este repositorio contiene la portada pública de GitHub de **Jorge Figueroa** (`JorgeFi18/JorgeFi18`), gestionada mediante una arquitectura multi-agente en Antigravity:
- [`README.md`](./README.md): Portada principal en **Inglés** con enlace directo a la versión en Español.
- [`README.es.md`](./README.es.md): Portada en **Español** con enlace directo a la versión en Inglés.
- [`.agents/state/profile_brief.json`](./.agents/state/profile_brief.json): Fuente única de verdad (*Single Source of Truth*) generada por el **Agente Planificador** tras entrevistar a Jorge.
- [`workflows/profile_factory.py`](./workflows/profile_factory.py): Orquestador ejecutable con `run_workflow` para redacción paralela (EN/ES) y revisión crítica con el método **Elephant & Goldfish**.
- [`workflows/publish_and_verify.py`](./workflows/publish_and_verify.py): Orquestador del **Agente Publicador (`github-publisher`)** que versiona, hace `git push` a GitHub y comprueba en vivo que `README.md` y `README.es.md` se reflejen públicamente.

## Reglas Globales para los Agentes

### 1. Cero Alucinaciones Curriculares
Ningún agente redactor (`writer-en`, `writer-es`) puede inventar empresas, años de experiencia, certificaciones, enlaces o tecnologías que no estén explícitamente respaldados por `.agents/state/profile_brief.json`.

### 2. Navegación Bilingüe Obligatoria
- `README.md` (Inglés) debe incluir en el encabezado superior un selector visible hacia `[🇬🇹 Leer en Español](./README.es.md)`.
- `README.es.md` (Español) debe incluir en el encabezado superior un selector visible hacia `[🇺🇸 Read in English](./README.md)`.

### 3. Separación de Contexto "Elephant & Goldfish"
- **Agente Goldfish (`goldfish-critic`)**: Debe ejecutarse en **aislamiento total de contexto** (sin recibir `profile_brief.json` ni justificaciones previas). Evalúa únicamente el resultado final (`README.md` y `README.es.md`) con mirada crítica en frío, como un Principal Engineer o Tech Recruiter que visita el perfil por primera vez durante 10 segundos.
- **Agente Elephant (`elephant-critic`)**: Mantiene **memoria completa y persistente** entre iteraciones. Recibe `profile_brief.json`, los borradores EN/ES y las críticas del Goldfish para verificar fidelidad 100% a los datos de Jorge, paridad de contenido entre idiomas y cumplimiento real de las mejoras entre rondas.
