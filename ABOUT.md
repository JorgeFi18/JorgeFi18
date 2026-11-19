**🇺🇸 English** | [🇬🇹 Leer en Español](./ABOUT.es.md)

# 🤖 About This Repository: Multi-Agent GitHub Profile Architecture

This repository (`JorgeFi18/JorgeFi18`) not only hosts **Jorge Figueroa's** public GitHub profile ([`README.md`](./README.md) in English and [`README.es.md`](./README.es.md) in Spanish), but also operates as a **production multi-agent system** powered by **Google Antigravity**.

Instead of manually editing two separate Markdown files—risking language drift, visual clutter, or outdated facts—this repository uses an **Agentic Workflow** driven by a Single Source of Truth and audited through the **Elephant & Goldfish** critical review method.

---

## 🏗️ Agentic Workflow Architecture

```mermaid
flowchart TD
    User["👤 Jorge Figueroa"] <-->|"1. Interview / Update Prompt"| Planner["🧭 Agent 1: profile-planner\n(Planner & Interviewer)"]
    Planner -->|"Updates & validates against brief_schema.json"| Brief[("📄 .agents/state/profile_brief.json\n(Single Source of Truth)")]

    subgraph Factory["⚙️ workflows/profile_factory.py (run_workflow)"]
        Brief -->|"parallel()"| WriterEN["✍️ Agent 2A: writer-en\n(English Content Writer)"]
        Brief -->|"parallel()"| WriterES["✍️ Agent 2B: writer-es\n(Spanish Content Writer)"]

        WriterEN --> DraftEN["Draft README.md"]
        WriterES --> DraftES["Draft README.es.md"]

        DraftEN & DraftES -->|"Zero Brief access\n(Intentional Amnesia)"| Goldfish["🐠 Agent 3A: goldfish-critic\n(Isolated Thinking / Zero Context)"]
        DraftEN & DraftES & Brief -->|"Full Brief + Multi-turn Memory"| Elephant["🐘 Agent 3B: elephant-critic\n(Full Memory / Zero Hallucinations)"]

        Goldfish & Elephant --> Gate{"Both Approved\n(Score >= 90)?"}
        Gate -->|"No: Surgical feedback loop"| WriterEN & WriterES
        Gate -->|"Yes: Local publication"| Files["✅ README.md\n✅ README.es.md\n📊 .agents/state/review_report.md"]
    end

    Files --> Publisher["🚀 Agent 4: github-publisher\n(workflows/publish_and_verify.py)"]
    Publisher -->|"git commit + git push + Live API/RAW check"| GitHub["🌐 github.com/JorgeFi18\n(Verified Live)"]
```

---

## 🧩 Agent Roles & Context Separation

The workflow splits cognitive work across **specialized agent roles with distinct permissions and memory boundaries**:

| Agent | Identifier (`type_name`) | Brief Access | Cross-Turn Memory | Core Responsibility |
| :--- | :--- | :---: | :---: | :--- |
| **1. Profile Planner** | `profile-planner` | ✅ Read/Write | Persistent | Audits the existing profile, interviews the user for verified facts, and updates [`.agents/state/profile_brief.json`](./.agents/state/profile_brief.json) validated against [`brief_schema.json`](./.agents/skills/github-profile-agents/references/brief_schema.json). |
| **2A. English Writer** | `writer-en` | ✅ Read-Only | Ephemeral per round | Runs **in parallel** with `writer-es`. Crafts [`README.md`](./README.md) in crisp, high-signal technical English designed for 10-second scanning, including the top language switcher linking to `./README.es.md`. |
| **2B. Spanish Writer** | `writer-es` | ✅ Read-Only | Ephemeral per round | Runs **in parallel** with `writer-en`. Crafts [`README.es.md`](./README.es.md) in natural, high-impact technical Spanish (never a robotic literal translation), including the top language switcher linking to `./README.md`. |
| **3A. Goldfish Critic** | `goldfish-critic` | ❌ **Blocked** | ❌ **Zero Memory** | **Goldfish Method (Isolated Context)**: Has zero knowledge of the interview answers or the JSON brief. Evaluates the resulting `README` files cold—like a skeptical Principal Engineer or Hiring Manager landing on the profile for 10 seconds. Flags repetition, fluff, clichés, visual clutter, or broken Markdown/HTML. |
| **3B. Elephant Critic** | `elephant-critic` | ✅ Read-Only | ✅ **Stateful Multi-Turn** | **Elephant Method (Full Memory)**: Remembers the entire `profile_brief.json` and all previous review rounds. Enforces **zero hallucinations** (no unverified claims), 1:1 bilingual parity between English and Spanish, and verifies on subsequent rounds that previous feedback was fixed without dropping required facts. |
| **4. GitHub Publisher** | `github-publisher` | Repo Read/Git | Persistent | Packages approved changes into a semantic commit, runs `git push origin main`, and verifies live against the GitHub REST API and `raw.githubusercontent.com` that the new commit SHA and bilingual `README` files are publicly visible. |

---

## 🧠 Why the "Elephant & Goldfish" Method?

When a single agent writes and reviews its own output, it suffers from **confirmation bias and sunk-cost fallacy**: because its context window contains all prior instructions and reasoning, it rationalizes repetitive or cluttered sections.

In [`workflows/profile_factory.py`](./workflows/profile_factory.py), we eliminate this blind spot by combining two `run_workflow` primitives:

1. **Context Isolation (`Goldfish`)**:
   Every review round spawns a brand-new, single-use agent (`await agent(goldfish_prompt, ...)`) that **never receives `profile_brief.json`**. If the draft repeats the same technology list three times or contains a duplicate link, the *Goldfish* flags it ruthlessly because it only judges what a first-time visitor sees on screen.
2. **Stateful Persistence (`Elephant`)**:
   A single agent instance is created outside the loop (`elephant_critic = agent(...)`) and called across rounds (`await elephant_critic(turn_prompt, ...)`). It retains its conversation history across iterations to ensure that while the writers fix the *Goldfish's* stylistic critiques, they never hallucinate metrics or omit facts from the brief.

---

## 📁 Repository Structure

```text
JorgeFi18/
├── README.md                                  # Default English GitHub Profile (generated by writer-en)
├── README.es.md                               # Secondary Spanish GitHub Profile (generated by writer-es)
├── ABOUT.md                                   # Multi-agent architecture documentation in English (this file)
├── ABOUT.es.md                                # Multi-agent architecture documentation in Spanish
├── AGENTS.md                                  # Global workspace rules loaded automatically by Antigravity
├── .agents/
│   ├── skills/
│   │   └── github-profile-agents/
│   │       ├── SKILL.md                       # Skill runbook that activates the multi-agent pipeline
│   │       └── references/
│   │           └── brief_schema.json          # Formal JSON Schema contract for the Planner Brief
│   └── state/
│       ├── profile_brief.json                 # Single Source of Truth (Jorge's verified profile data)
│       └── review_report.md                   # Round-by-round audit log from Goldfish & Elephant critics
└── workflows/
    ├── profile_factory.py                     # Python orchestrator (parallel EN/ES + Elephant/Goldfish loop)
    └── publish_and_verify.py                  # Python orchestrator for GitHub publishing & live verification
```

---

## 🛠️ Walkthrough Example: Adding a New Work Experience

Suppose Jorge takes on a new role or project (for example, **"Principal AI & Platform Architect at Acme Corp"**) or delivers a new conference talk, and wants to update his bilingual GitHub profile.

### Step 1: Request the update in natural language (Planner Phase)

In Antigravity, simply provide a prompt like:

> *"Update my profile to add a new work experience: starting November 2026 I am **Principal AI & Platform Architect at Acme Corp**, designing multi-agent developer platforms with MCP, Go, and Next.js, and update my Itti role dates to Aug 2025 — Nov 2026. Run the full agent workflow and publish it to GitHub."*

### Step 2: The `profile-planner` Agent updates `.agents/state/profile_brief.json`

The **Profile Planner** checks if any clarifying details are needed (tech tags or URLs) and updates only the Single Source of Truth in [`.agents/state/profile_brief.json`](./.agents/state/profile_brief.json) following [`brief_schema.json`](./.agents/skills/github-profile-agents/references/brief_schema.json):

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

And appends or updates the corresponding entry under `featured_projects_or_achievements`:

```json
{
  "name": "Acme Corp — Multi-Agent Platform Architecture (2026 — Present)",
  "description_en": "Architecting enterprise agentic workflows with MCP, Go microservices, and Next.js.",
  "description_es": "Arquitectura de flujos agénticos empresariales con MCP, microservicios en Go y Next.js.",
  "tech": ["MCP", "Agentic Workflows", "Go", "Next.js", "TypeScript"],
  "url": "https://www.jorgefi.site/en#projects"
}
```

### Step 3: Execute the Orchestrator (`workflows/profile_factory.py`)

The coordinator invokes `run_workflow` with [`workflows/profile_factory.py`](./workflows/profile_factory.py):

1. **Parallel Bilingual Drafting (`Phase 2`)**:
   - `writer-en` and `writer-es` read the updated `profile_brief.json` concurrently.
   - `writer-en` updates `Current Role`, `Track Record`, and `Featured Work` in English.
   - `writer-es` updates the matching sections in Spanish.
2. **Elephant & Goldfish Critical Audit (`Phase 3`)**:
   - 🐠 **`goldfish-critic`** reviews both Markdown drafts with zero access to the brief: verifies that the new *Acme Corp* experience scans cleanly in 10 seconds and does not repeat sentences from the *Itti* section.
   - 🐘 **`elephant-critic`** audits both drafts against `profile_brief.json`: verifies that *Itti* now displays `2025 — 2026` in both languages, *Acme Corp* lists the exact same technologies in EN and ES, and no speaking engagements or contact links were dropped.
   - If either critic flags an issue, the workflow automatically runs a parallel refinement round before writing [`README.md`](./README.md), [`README.es.md`](./README.es.md), and [`.agents/state/review_report.md`](./.agents/state/review_report.md).

### Step 4: Live Publishing & Verification (`github-publisher`)

Finally, the `github-publisher` agent (or [`workflows/publish_and_verify.py`](./workflows/publish_and_verify.py)):
1. Runs `git add`, `git commit -m "feat(profile): add Acme Corp experience"`, and `git push origin main`.
2. Verifies that the local commit SHA matches `https://api.github.com/repos/JorgeFi18/JorgeFi18/commits/main`.
3. Fetches `https://raw.githubusercontent.com/JorgeFi18/JorgeFi18/main/README.md` and `README.es.md` to confirm the new role is live on `https://github.com/JorgeFi18`.
