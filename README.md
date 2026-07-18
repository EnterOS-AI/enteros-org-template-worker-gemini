# molecule-worker-gemini (retired)

> **Retired:** this template was removed from the Molecule AI template
> registry by control-plane migration
> [031_remove_dropped_runtimes](https://git.moleculesai.app/molecule-ai/molecule-controlplane/src/branch/main/migrations/031_remove_dropped_runtimes.up.sql).
> It is not available in the Canvas and is not supported for new
> organizations. The repository remains only as a historical schema-v1
> reference; do not install or deploy it.

The template previously described a full hierarchy of Gemini/deepagents
workspaces. That runtime combination is outside the maintained runtime set.

## Structure
- `org.yaml` — historical org definition (workspaces, roles, plugins, schedules)
- Per-role directories contain `system-prompt.md` files for each workspace role.

The retained reference contains no native `channels:` workspace field. Current
channel providers are SDK plugins and are not configured through org-template
YAML.

## Schema version
`template_schema_version: 1` records the historical template format. It is not
a statement of compatibility with the current platform.

## License
Business Source License 1.1 — © Molecule AI.
