[🇺🇸 Read in English](./ABOUT.md) | **🇬🇹 Español**

# 🤖 Sobre Este Repositorio: Arquitectura Multi-Agente para Portada de GitHub

Este repositorio (`JorgeFi18/JorgeFi18`) no solo aloja la portada pública de GitHub de **Jorge Figueroa** ([`README.md`](./README.md) en inglés y [`README.es.md`](./README.es.md) en español), sino que funciona como un **sistema multi-agente en producción** construido con **Google Antigravity**.

En lugar de editar manualmente dos archivos Markdown y correr el riesgo de que las versiones en inglés y español pierdan paridad, sufran de ruido visual o contengan información inconsistente, este repositorio utiliza una **tubería agéntica (*Agentic Workflow*)** basada en una fuente única de verdad (*Single Source of Truth*) y en el método de revisión crítica **Elephant & Goldfish**.

---

## 🏗️ Arquitectura General del Agentic Workflow

```mermaid
flowchart TD
    User["👤 Jorge Figueroa"] <-->|"1. Entrevista / Prompt de actualización"| Planner["🧭 Agente 1: profile-planner\n(Planificador y Entrevistador)"]
    Planner -->|"Actualiza y valida contra brief_schema.json"| Brief[("📄 .agents/state/profile_brief.json\n(Single Source of Truth)")]

    subgraph Factory["⚙️ workflows/profile_factory.py (run_workflow)"]
        Brief -->|"parallel()"| WriterEN["✍️ Agente 2A: writer-en\n(Redactor Inglés)"]
        Brief -->|"parallel()"| WriterES["✍️ Agente 2B: writer-es\n(Redactor Español)"]

        WriterEN --> DraftEN["Borrador README.md"]
        WriterES --> DraftES["Borrador README.es.md"]

        DraftEN & DraftES -->|"Sin acceso al Brief\n(Amnesia intencional)"| Goldfish["🐠 Agente 3A: goldfish-critic\n(Pensamiento Aislado / Contexto Cero)"]
        DraftEN & DraftES & Brief -->|"Con Brief + Memoria multi-turno"| Elephant["🐘 Agente 3B: elephant-critic\n(Memoria Completa / Cero Alucinaciones)"]

        Goldfish & Elephant --> Gate{"¿Ambos aprueban\n(Score >= 90)?"}
        Gate -->|"No: Feedback quirúrgico"| WriterEN & WriterES
        Gate -->|"Sí: Publicación local"| Files["✅ README.md\n✅ README.es.md\n📊 .agents/state/review_report.md"]
    end

    Files --> Publisher["🚀 Agente 4: github-publisher\n(workflows/publish_and_verify.py)"]
    Publisher -->|"git commit + git push + Verificación API/RAW"| GitHub["🌐 github.com/JorgeFi18\n(Verificado en vivo)"]
```

---

## 🧩 Rol de Cada Agente

El sistema divide el trabajo cognitivo en **roles especializados con permisos y contextos diferenciados**:

| Agente | Identificador (`type_name`) | Acceso al Brief | Memoria entre Turnos | Responsabilidad Principal |
| :--- | :--- | :---: | :---: | :--- |
| **1. Planificador** | `profile-planner` | ✅ Lectura/Escritura | Persistente | Audita el perfil actual, entrevista al usuario para extraer datos verificados y actualiza [`.agents/state/profile_brief.json`](./.agents/state/profile_brief.json) validándolo contra [`brief_schema.json`](./.agents/skills/github-profile-agents/references/brief_schema.json). |
| **2A. Redactor EN** | `writer-en` | ✅ Solo Lectura | Efímero por ronda | Corre **en paralelo** con `writer-es`. Redacta [`README.md`](./README.md) en inglés técnico de alto impacto, con jerarquía escaneable en 10 segundos y selector hacia `./README.es.md`. |
| **2B. Redactor ES** | `writer-es` | ✅ Solo Lectura | Efímero por ronda | Corre **en paralelo** con `writer-en`. Redacta [`README.es.md`](./README.es.md) con voz técnica natural en español (no una traducción literal robótica) y selector hacia `./README.md`. |
| **3A. Crítico Goldfish** | `goldfish-critic` | ❌ **Bloqueado** | ❌ **Cero Memoria** | **Método Goldfish (Contexto Aislado)**: No sabe qué preguntas respondió Jorge ni qué dice el JSON. Evalúa los `README` en frío como un *Principal Engineer* o *Hiring Manager* que entra al perfil por primera vez durante 10 segundos. Detecta repeticiones, clichés, ruido visual o mal formato Markdown/HTML. |
| **3B. Crítico Elephant** | `elephant-critic` | ✅ Solo Lectura | ✅ **Stateful Multi-Turno** | **Método Elephant (Memoria Completa)**: Recuerda todo el `profile_brief.json` y las rondas previas. Garantiza **cero alucinaciones** (ningún dato inventado), paridad 1:1 entre inglés y español, y verifica en la Ronda 2 que las correcciones solicitadas realmente se hayan aplicado sin borrar datos clave. |
| **4. Publicador y Verificador** | `github-publisher` | Solo lectura repo | Persistente | Empaqueta los cambios en un commit semántico, ejecuta `git push origin main` y comprueba en vivo contra la API REST de GitHub y `raw.githubusercontent.com` que el nuevo SHA y ambos `README` ya estén publicados. |

---

## 🧠 ¿Por qué usar el Método "Elephant & Goldfish"?

Cuando un mismo agente redacta y revisa su propio texto, sufre de **sesgo de confirmación y falacia del costo hundido**: como tiene en su ventana de contexto todas las instrucciones previas, justifica párrafos repetitivos o confusos.

En [`workflows/profile_factory.py`](./workflows/profile_factory.py) resolvemos esto combinando dos primitivas de `run_workflow`:

1. **Aislamiento de Contexto (`Goldfish`)**:
   En cada ronda se instancia un agente nuevo (`await agent(goldfish_prompt, ...)`) al que **jamás se le pasa `profile_brief.json`**. Si el documento repite tres veces la misma lista de tecnologías o tiene un enlace duplicado, el *Goldfish* lo penaliza sin piedad porque solo juzga lo que un visitante externo ve en pantalla.
2. **Persistencia de Estado (`Elephant`)**:
   Se instancia un único agente fuera del bucle (`elephant_critic = agent(...)`) y se le invoca como función en cada ronda (`await elephant_critic(turn_prompt, ...)`). Así mantiene su historial conversacional entre iteraciones para asegurar que, al arreglar las críticas de estilo del *Goldfish*, los redactores no inventen métricas ni eliminen requisitos del brief.

---

## 📁 Estructura del Repositorio

```text
JorgeFi18/
├── README.md                                  # Portada principal en Inglés (generada por writer-en)
├── README.es.md                               # Portada secundaria en Español (generada por writer-es)
├── ABOUT.md                                   # Documentación de la arquitectura multi-agente en Inglés
├── ABOUT.es.md                                # Documentación de la arquitectura multi-agente en Español (este archivo)
├── AGENTS.md                                  # Reglas globales del workspace cargadas por Antigravity
├── .agents/
│   ├── skills/
│   │   └── github-profile-agents/
│   │       ├── SKILL.md                       # Runbook de la skill que activa el flujo de los agentes
│   │       └── references/
│   │           └── brief_schema.json          # Contrato JSON Schema del Brief
│   └── state/
│       ├── profile_brief.json                 # Single Source of Truth (datos reales de Jorge)
│       └── review_report.md                   # Bitácora de auditoría de Goldfish & Elephant por ronda
└── workflows/
    ├── profile_factory.py                     # Orquestador Python (parallel EN/ES + loop Elephant/Goldfish)
    └── publish_and_verify.py                  # Orquestador Python de publicación y verificación en GitHub
```

---

## 🛠️ Ejemplo Práctico: Cómo Agregar una Nueva Experiencia de Trabajo

Supongamos que Jorge asume un nuevo rol o proyecto (por ejemplo, **"Principal AI & Platform Architect en Acme Corp"**) o imparte una nueva charla, y quiere actualizar su portada bilingüe de GitHub.

### Paso 1: Pedir la actualización en lenguaje natural (Fase del Planificador)

En Antigravity, solo necesitas escribir un prompt como este:

> *"Quiero actualizar mi perfil agregando una nueva experiencia laboral: desde noviembre 2026 soy **Principal AI & Platform Architect en Acme Corp**, donde diseño plataformas multi-agente con MCP, Go y Next.js, y mi rol en Itti pasa a tener fechas Ago 2025 — Nov 2026. Ejecuta el flujo completo de agentes y publícalo en GitHub."*

### Paso 2: El Agente `profile-planner` actualiza `.agents/state/profile_brief.json`

El **Agente Planificador** verifica si falta algún detalle (tecnologías o enlace) y actualiza únicamente la fuente única de verdad en [`.agents/state/profile_brief.json`](./.agents/state/profile_brief.json) respetando [`brief_schema.json`](./.agents/skills/github-profile-agents/references/brief_schema.json):

```diff
--- a/.agents/state/profile_brief.json
+++ b/.agents/state/profile_brief.json
@@ -11,8 +11,8 @@
   "about": {
     "bio_en": "More than 10 years building web products with backend architecture in Node.js, Go, Python, and .NET...",
     "bio_es": "Más de 10 años construyendo productos web con backend en Node.js, Go, Python y .NET...",
-    "current_work_en": "Technical Lead at Itti (Aug 2025 — Present): Leading a headless ecommerce architecture...",
-    "current_work_es": "Líder Técnico en Itti (Ago 2025 — Actualidad): Liderando un ecommerce headless...",
+    "current_work_en": "Principal AI & Platform Architect at Acme Corp (Nov 2026 — Present): Designing multi-agent developer platforms with MCP, Go microservices, and Next.js.",
+    "current_work_es": "Principal AI & Platform Architect en Acme Corp (Nov 2026 — Actualidad): Diseñando plataformas multi-agente con MCP, microservicios en Go y Next.js.",
```

Y agrega o actualiza la entrada correspondiente en `featured_projects_or_achievements`:

```json
{
  "name": "Acme Corp — Multi-Agent Platform Architecture (2026 — Present)",
  "description_en": "Architecting enterprise agentic workflows with MCP, Go microservices, and Next.js.",
  "description_es": "Arquitectura de flujos agénticos empresariales con MCP, microservicios en Go y Next.js.",
  "tech": ["MCP", "Agentic Workflows", "Go", "Next.js", "TypeScript"],
  "url": "https://www.jorgefi.site/en#projects"
}
```

### Paso 3: Ejecución del Orquestador (`workflows/profile_factory.py`)

El coordinador invoca `run_workflow` con [`workflows/profile_factory.py`](./workflows/profile_factory.py):

1. **Redacción Bilingüe en Paralelo (`Fase 2`)**:
   - `writer-en` y `writer-es` leen el nuevo `profile_brief.json` al mismo tiempo.
   - `writer-en` actualiza `Current Role`, `Track Record` y `Featured Work` en inglés.
   - `writer-es` actualiza las secciones equivalentes en español.
2. **Auditoría Crítica Elephant & Goldfish (`Fase 3`)**:
   - 🐠 **`goldfish-critic`** revisa los dos archivos resultantes sin ver el brief: comprueba que la nueva experiencia en *Acme Corp* se entienda en los primeros 10 segundos y no duplique texto con la entrada de *Itti*.
   - 🐘 **`elephant-critic`** compara ambos borradores contra el nuevo `profile_brief.json`: verifica que *Itti* ahora muestre el rango `2025 — 2026` en ambos idiomas, que *Acme Corp* tenga las mismas tecnologías en EN y ES, y que no se haya perdido ninguna charla ni enlace de contacto.
   - Si algún crítico reporta un ajuste, el bucle lanza automáticamente una ronda de refinamiento paralelo antes de escribir [`README.md`](./README.md), [`README.es.md`](./README.es.md) y [`.agents/state/review_report.md`](./.agents/state/review_report.md).

### Paso 4: Publicación y Verificación en Vivo (`github-publisher`)

Finalmente, el agente `github-publisher` (o el workflow [`workflows/publish_and_verify.py`](./workflows/publish_and_verify.py)):
1. Ejecuta `git add`, `git commit -m "feat(profile): add Acme Corp experience"` y `git push origin main`.
2. Comprueba que el commit SHA local coincida con `https://api.github.com/repos/JorgeFi18/JorgeFi18/commits/main`.
3. Descarga `https://raw.githubusercontent.com/JorgeFi18/JorgeFi18/main/README.md` y `README.es.md` para confirmar que la nueva experiencia ya es visible públicamente en `https://github.com/JorgeFi18`.
