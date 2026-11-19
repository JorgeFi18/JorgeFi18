import json

publish_schema = {
    "type": "object",
    "properties": {
        "commit_sha": {"type": "string"},
        "commit_message": {"type": "string"},
        "remote_sha_matched": {"type": "boolean"},
        "live_readme_en_verified": {"type": "boolean"},
        "live_readme_es_verified": {"type": "boolean"},
        "verification_details": {"type": "string"},
    },
    "required": [
        "commit_sha",
        "commit_message",
        "remote_sha_matched",
        "live_readme_en_verified",
        "live_readme_es_verified",
        "verification_details",
    ],
}

phase("5. Publish to GitHub & Verify Live Profile")
result = await agent(
    """Publish the updated GitHub profile and multi-agent workflow files to `origin main`, then verify live on GitHub that the changes are publicly reflected:
1. Run `git status` to inspect modified and untracked files (`README.md`, `README.es.md`, `AGENTS.md`, `.agents/`, `workflows/`).
2. Stage the files with `git add README.md README.es.md AGENTS.md .agents workflows`, create a clean semantic commit (e.g. `feat(profile): renew bilingual GitHub profile via Elephant & Goldfish multi-agent workflow`), and push to `origin main`.
3. Verify live on GitHub using `git ls-remote origin refs/heads/main` and `curl -sL` against `https://api.github.com/repos/JorgeFi18/JorgeFi18/commits/main`, `https://raw.githubusercontent.com/JorgeFi18/JorgeFi18/main/README.md`, and `https://raw.githubusercontent.com/JorgeFi18/JorgeFi18/main/README.es.md` to confirm the new headline and bilingual switcher appear live.
4. Return the verification report via `finish` matching the schema.""",
    schema=publish_schema,
    role="5. GitHub Publisher & Live Verifier",
    type_name="github-publisher",
)

log(
    f"Published commit {result['commit_sha']} | Remote matched: {result['remote_sha_matched']} | "
    f"EN live: {result['live_readme_en_verified']} | ES live: {result['live_readme_es_verified']}"
)
print(json.dumps(result, indent=2, ensure_ascii=False))
