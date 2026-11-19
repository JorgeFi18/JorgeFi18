import json
from pathlib import Path

workspace_root = Path(WORKSPACES[0]) if WORKSPACES else Path.cwd()
brief_path = workspace_root / ".agents" / "state" / "profile_brief.json"
report_path = workspace_root / ".agents" / "state" / "review_report.md"
readme_en_path = workspace_root / "README.md"
readme_es_path = workspace_root / "README.es.md"

phase("1. Load Planner Brief")
if not brief_path.exists():
    raise RuntimeError(
        f"Planner brief not found at {brief_path}. Run the Planner interview first."
    )

brief_text = brief_path.read_text(encoding="utf-8")
brief_data = json.loads(brief_text)
log(f"Loaded Planner brief for: {brief_data.get('headline', {}).get('name', 'Jorge Figueroa')}")

draft_schema = {
    "type": "object",
    "properties": {
        "language": {"type": "string"},
        "markdown": {"type": "string"},
        "design_notes": {"type": "string"},
    },
    "required": ["language", "markdown", "design_notes"],
}

goldfish_schema = {
    "type": "object",
    "properties": {
        "score": {"type": "integer"},
        "approved": {"type": "boolean"},
        "ten_second_impression": {"type": "string"},
        "cliches_or_fluff_found": {
            "type": "array",
            "items": {"type": "string"},
        },
        "visual_and_markdown_issues": {
            "type": "array",
            "items": {"type": "string"},
        },
        "surgical_fixes": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": [
        "score",
        "approved",
        "ten_second_impression",
        "cliches_or_fluff_found",
        "visual_and_markdown_issues",
        "surgical_fixes",
    ],
}

elephant_schema = {
    "type": "object",
    "properties": {
        "score": {"type": "integer"},
        "approved": {"type": "boolean"},
        "hallucinations_or_unverified_claims": {
            "type": "array",
            "items": {"type": "string"},
        },
        "missing_brief_requirements": {
            "type": "array",
            "items": {"type": "string"},
        },
        "bilingual_parity_issues": {
            "type": "array",
            "items": {"type": "string"},
        },
        "surgical_fixes_en": {
            "type": "array",
            "items": {"type": "string"},
        },
        "surgical_fixes_es": {
            "type": "array",
            "items": {"type": "string"},
        },
    },
    "required": [
        "score",
        "approved",
        "hallucinations_or_unverified_claims",
        "missing_brief_requirements",
        "bilingual_parity_issues",
        "surgical_fixes_en",
        "surgical_fixes_es",
    ],
}


def build_writer_prompt(lang: str, brief_json: str, prev_draft: str = "", feedback: str = "") -> str:
    is_en = lang == "en"
    target_file = "README.md (Default English Profile)" if is_en else "README.es.md (Spanish Profile)"
    switch_bar = (
        "**🇺🇸 English** | [🇬🇹 Leer en Español](./README.es.md)"
        if is_en
        else "[🇺🇸 Read in English](./README.md) | **🇬🇹 Español**"
    )
    lang_instructions = (
        "Write in crisp, high-impact, natural technical English tailored for international engineering teams, recruiters, and open-source collaborators."
        if is_en
        else "Escribe en español técnico, natural, moderno y directo (sin traducciones literales acartonadas), manteniendo los términos universales de ingeniería (Full-Stack, Cloud, Agentic Workflows, CI/CD) donde suenen naturales."
    )

    refinement_block = ""
    if prev_draft and feedback:
        refinement_block = f"""
## Previous Draft to Refine
```markdown
{prev_draft}
```

## Critical Feedback from Elephant & Goldfish Reviewers (MUST FIX ALL)
{feedback}
"""

    return f"""Produce the complete GitHub Profile Markdown for `{target_file}`.

## Language & Style Rule
{lang_instructions}

## Mandatory Top Language Switcher
At the very top of the Markdown (inside or right above the header), include this exact language switcher:
{switch_bar}

## Strict Rules
1. Use ONLY factual information from the Planner Brief JSON below. NEVER invent companies, degrees, metrics, or links not in the brief.
2. Remove outdated template comments (`<!-- Here are some ideas... -->`) and broken/obsolete gifs unless requested in the brief.
3. Structure for immediate 10-second scanning:
   - Clean Header (Name, Role Title, Value Tagline, Location, Language Switcher, and Quick Contact Badges/Links)
   - About / Current Focus (Concise, high-signal bullets showing current work, architecture focus, and AI/Agentic systems interest)
   - Tech Stack & Toolbox (Grouped logically: Core Languages, Frontend/Mobile, Backend/Architecture, Cloud/DevOps/AI with clean Shields.io badges or scannable tables)
   - Featured Work / Highlights (Concrete projects or engineering focus areas from the brief)
   - Let's Connect section
4. Return ONLY valid JSON via the `finish` tool matching the required schema (`language`, `markdown`, `design_notes`). Do NOT modify files on disk yourself.

## Planner Brief JSON (Single Source of Truth)
```json
{brief_json}
```
{refinement_block}
"""


phase("2. Parallel Bilingual Drafting (EN & ES)")
languages = [
    {"code": "en", "role": "Content Writer (English - README.md)", "type": "writer-en"},
    {"code": "es", "role": "Content Writer (Español - README.es.md)", "type": "writer-es"},
]

initial_drafts = await parallel(
    languages,
    lambda item: agent(
        build_writer_prompt(item["code"], brief_text),
        schema=draft_schema,
        role=item["role"],
        type_name=item["type"],
    ),
)

draft_en = initial_drafts[0]["markdown"]
draft_es = initial_drafts[1]["markdown"]
log(f"Initial drafts completed: EN ({len(draft_en)} chars), ES ({len(draft_es)} chars)")

# Instantiate the STATEFUL Elephant Critic (keeps full memory across iterations)
elephant_critic = agent(
    f"""You are the ELEPHANT CRITIC (Full-Memory & Factual Fidelity Auditor).
Unlike the Goldfish Critic, you NEVER forget the user's Planner Brief or previous review iterations.
Your job across every iteration is to verify:
1. ZERO HALLUCINATIONS: Every single claim, technology, project, and link in both README.md (EN) and README.es.md (ES) is strictly backed by the Planner Brief.
2. COMPLETENESS: Nothing important that Jorge shared in the Planner Brief was omitted.
3. BILINGUAL PARITY & NAVIGATION: README.md links to `./README.es.md`, README.es.md links to `./README.md`, and both versions carry equivalent depth and facts.
4. ITERATION MEMORY: On subsequent turns, verify that all previously reported flaws were genuinely fixed without introducing regressions.

## Planner Brief (Single Source of Truth)
```json
{brief_text}
```""",
    schema=elephant_schema,
    role="Elephant Critic (Full-Memory Stateful Auditor)",
    type_name="elephant-critic",
)

review_history = []
max_iterations = 2

for iteration in range(1, max_iterations + 1):
    phase(f"3.{iteration} Elephant & Goldfish Critical Review (Round {iteration})")

    # Goldfish prompt intentionally receives ZERO context from the brief or previous rounds!
    goldfish_prompt = f"""You are the GOLDFISH CRITIC (Zero-Context, Isolated Critical Thinker).
You have ZERO knowledge of the author's intentions, interview answers, or how much effort went into writing these drafts.
Pretend you are a skeptical Principal Engineer / Hiring Manager landing on this GitHub profile for the very first time for 10 seconds.

Critique both the English (`README.md`) and Spanish (`README.es.md`) drafts ruthlessly and objectively:
1. 10-Second Test: Is it immediately clear who this engineer is, what their seniority/focus is, and why they stand out?
2. Fluff & Cliché Detector: Call out generic buzzwords, weak verbs, or filler sentences that add zero signal.
3. Visual & Markdown Audit: Check hierarchy, table/badge readability, broken HTML/Markdown tags, and language switcher clarity.
4. Score strictly from 0 to 100. Set `approved: true` ONLY if score >= 90 and there are no critical flaws.

## Candidate Draft 1: README.md (English)
```markdown
{draft_en}
```

## Candidate Draft 2: README.es.md (Español)
```markdown
{draft_es}
```"""

    elephant_turn_prompt = f"""Audit Round {iteration} of the bilingual drafts against the Planner Brief in your memory.
Check for any hallucinated facts, missing brief details, broken cross-links (`./README.es.md` and `./README.md`), or parity gaps between English and Spanish.
Score strictly from 0 to 100. Set `approved: true` ONLY if score >= 90 and there are zero hallucinations or missing core requirements.

## Round {iteration} Draft 1: README.md (English)
```markdown
{draft_en}
```

## Round {iteration} Draft 2: README.es.md (Español)
```markdown
{draft_es}
```"""

    async def run_critic(kind: str):
        if kind == "goldfish":
            # Fresh isolated agent every round (amnesia by design)
            return await agent(
                goldfish_prompt,
                schema=goldfish_schema,
                role=f"Goldfish Critic — Zero Context (Round {iteration})",
                type_name="goldfish-critic",
            )
        else:
            # Stateful multi-turn agent call (retains memory across rounds)
            return await elephant_critic(elephant_turn_prompt, elephant_schema)

    goldfish_res, elephant_res = await parallel(["goldfish", "elephant"], run_critic)

    log(
        f"Round {iteration} Scores -> Goldfish (Isolated): {goldfish_res['score']}/100 (approved={goldfish_res['approved']}) | "
        f"Elephant (Stateful): {elephant_res['score']}/100 (approved={elephant_res['approved']})"
    )

    review_history.append(
        {
            "round": iteration,
            "goldfish": goldfish_res,
            "elephant": elephant_res,
        }
    )

    both_approved = (
        goldfish_res["approved"]
        and elephant_res["approved"]
        and goldfish_res["score"] >= 90
        and elephant_res["score"] >= 90
    )

    if both_approved or iteration == max_iterations:
        if not both_approved and iteration == max_iterations:
            log("Applying final polish round based on Round 2 Elephant & Goldfish feedback...")
            combined_feedback_en = json.dumps(
                {
                    "goldfish_isolated_critique": goldfish_res,
                    "elephant_factual_fixes": elephant_res["surgical_fixes_en"],
                    "hallucinations_to_remove": elephant_res["hallucinations_or_unverified_claims"],
                    "missing_requirements": elephant_res["missing_brief_requirements"],
                },
                indent=2,
                ensure_ascii=False,
            )
            combined_feedback_es = json.dumps(
                {
                    "goldfish_isolated_critique": goldfish_res,
                    "elephant_factual_fixes": elephant_res["surgical_fixes_es"],
                    "hallucinations_to_remove": elephant_res["hallucinations_or_unverified_claims"],
                    "missing_requirements": elephant_res["missing_brief_requirements"],
                },
                indent=2,
                ensure_ascii=False,
            )
            polished = await parallel(
                [
                    {
                        "code": "en",
                        "role": "Content Writer EN (Final Polish)",
                        "type": "writer-en",
                        "draft": draft_en,
                        "fb": combined_feedback_en,
                    },
                    {
                        "code": "es",
                        "role": "Content Writer ES (Final Polish)",
                        "type": "writer-es",
                        "draft": draft_es,
                        "fb": combined_feedback_es,
                    },
                ],
                lambda item: agent(
                    build_writer_prompt(item["code"], brief_text, item["draft"], item["fb"]),
                    schema=draft_schema,
                    role=item["role"],
                    type_name=item["type"],
                ),
            )
            draft_en = polished[0]["markdown"]
            draft_es = polished[1]["markdown"]
        break

    # Otherwise refine both drafts in parallel for the next round
    phase(f"3.{iteration}b Parallel Refinement (Applying Goldfish + Elephant Feedback)")
    feedback_for_en = json.dumps(
        {
            "goldfish_blind_spots_and_fixes": goldfish_res["surgical_fixes"]
            + goldfish_res["cliches_or_fluff_found"]
            + goldfish_res["visual_and_markdown_issues"],
            "elephant_factual_and_parity_fixes": elephant_res["surgical_fixes_en"]
            + elephant_res["hallucinations_or_unverified_claims"]
            + elephant_res["missing_brief_requirements"]
            + elephant_res["bilingual_parity_issues"],
        },
        indent=2,
        ensure_ascii=False,
    )
    feedback_for_es = json.dumps(
        {
            "goldfish_blind_spots_and_fixes": goldfish_res["surgical_fixes"]
            + goldfish_res["cliches_or_fluff_found"]
            + goldfish_res["visual_and_markdown_issues"],
            "elephant_factual_and_parity_fixes": elephant_res["surgical_fixes_es"]
            + elephant_res["hallucinations_or_unverified_claims"]
            + elephant_res["missing_brief_requirements"]
            + elephant_res["bilingual_parity_issues"],
        },
        indent=2,
        ensure_ascii=False,
    )

    refined_drafts = await parallel(
        [
            {
                "code": "en",
                "role": f"Content Writer EN (Refinement Round {iteration})",
                "type": "writer-en",
                "draft": draft_en,
                "fb": feedback_for_en,
            },
            {
                "code": "es",
                "role": f"Content Writer ES (Refinement Round {iteration})",
                "type": "writer-es",
                "draft": draft_es,
                "fb": feedback_for_es,
            },
        ],
        lambda item: agent(
            build_writer_prompt(item["code"], brief_text, item["draft"], item["fb"]),
            schema=draft_schema,
            role=item["role"],
            type_name=item["type"],
        ),
    )

    draft_en = refined_drafts[0]["markdown"]
    draft_es = refined_drafts[1]["markdown"]

del elephant_critic

phase("4. Publish Bilingual READMEs & Audit Report")
readme_en_path.write_text(draft_en.strip() + "\n", encoding="utf-8")
readme_es_path.write_text(draft_es.strip() + "\n", encoding="utf-8")

report_lines = [
    "# Reporte de Auditoría Crítica: Método Elephant & Goldfish",
    "",
    f"- **Portada Principal (Inglés)**: [`README.md`](../../README.md) ({len(draft_en)} caracteres)",
    f"- **Portada Secundaria (Español)**: [`README.es.md`](../../README.es.md) ({len(draft_es)} caracteres)",
    "",
]

for entry in review_history:
    r = entry["round"]
    gf = entry["goldfish"]
    el = entry["elephant"]
    report_lines.extend(
        [
            f"## Ronda {r}",
            "",
            f"### 🐠 Goldfish Critic (Contexto Aislado / Impresión en 10s) — **{gf['score']}/100** (`approved={gf['approved']}`)",
            f"- **Primera impresión en frío**: {gf['ten_second_impression']}",
            "- **Clichés o relleno detectado**: "
            + (", ".join(gf["cliches_or_fluff_found"]) if gf["cliches_or_fluff_found"] else "Ninguno"),
            "- **Observaciones visuales / Markdown**: "
            + (", ".join(gf["visual_and_markdown_issues"]) if gf["visual_and_markdown_issues"] else "Ninguna"),
            "- **Mejoras quirúrgicas solicitadas**: "
            + (", ".join(gf["surgical_fixes"]) if gf["surgical_fixes"] else "Ninguna"),
            "",
            f"### 🐘 Elephant Critic (Memoria Completa / Fidelidad al Brief) — **{el['score']}/100** (`approved={el['approved']}`)",
            "- **Alucinaciones o datos no verificados**: "
            + (
                ", ".join(el["hallucinations_or_unverified_claims"])
                if el["hallucinations_or_unverified_claims"]
                else "Cero alucinaciones"
            ),
            "- **Requisitos del Brief faltantes**: "
            + (", ".join(el["missing_brief_requirements"]) if el["missing_brief_requirements"] else "Ninguno"),
            "- **Paridad Bilingüe (EN/ES)**: "
            + (", ".join(el["bilingual_parity_issues"]) if el["bilingual_parity_issues"] else "Paridad verificada"),
            "",
        ]
    )

report_path.parent.mkdir(parents=True, exist_ok=True)
report_path.write_text("\n".join(report_lines), encoding="utf-8")
log("Successfully wrote README.md, README.es.md, and .agents/state/review_report.md")
print(json.dumps({"readme_en": str(readme_en_path), "readme_es": str(readme_es_path), "report": str(report_path)}))
