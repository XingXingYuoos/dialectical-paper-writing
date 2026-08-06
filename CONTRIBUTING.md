# Contributing

Contributions are welcome when they improve concrete agent behavior.

## Principles

- Preserve the evidence-bounded dialectical core.
- Keep reference, user, synthesis, and new AI ideas distinguishable.
- Add a rule only when it changes a decision or prevents a recurring failure.
- Prefer concise instructions and conditional references over a larger `SKILL.md`.
- Do not add promotional academic language, forced contradiction, or experiment inflation.
- Keep claims, methods, experiments, results, and boundaries aligned.

## Development

1. Edit the Skill or a directly linked reference.
2. Add or update a behavioral or structural test when applicable.
3. Run:

   ```bash
   python -m unittest discover -s tests -v
   ```

4. Confirm that `SKILL.md` remains below 500 lines and contains no placeholders.
5. Describe which observable behavior changes and why.

## Pull requests

Keep each pull request focused. Include:

- the behavior or failure mode addressed;
- the instruction or resource changed;
- tests performed;
- any new trade-off or limitation introduced.
