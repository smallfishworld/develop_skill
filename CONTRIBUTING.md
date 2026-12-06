# Contributing

Keep each skill independent, portable and small. Use a lowercase hyphenated directory name under `skills/`, matching `name` in the skill's YAML frontmatter. Put trigger conditions in `description` and essential instructions in `SKILL.md`; move optional domain material to directly linked `references/`. Add client metadata in `agents/openai.yaml` and avoid unnecessary dependencies or executable scripts.

For each new or updated skill:

1. Add concrete evaluation scenarios to `tests/<name>/` covering positive cases, protected behavior, and scope boundaries.
2. Run `python -m pip install PyYAML` and `python scripts/validate_skills.py` from the repository root.
3. Run relevant skill scenarios with a real agent when possible; report actual results and limitations in the PR. Structural validation is not proof of model behavior.
4. Update the README catalog and the individual skill's version using semantic versioning. Do not version unrelated skills together merely for convenience.
5. Open a focused PR. Do not include secrets, private code, generated archives or unrelated changes.

Keep user-facing documentation clear and prefer bilingual catalog summaries. Preserve the MIT license; attribute any third-party material and verify its license before reuse.
