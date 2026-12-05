# Adeptus Factorium Art Factory for Codex

The Art Factory and Art Investigator use unique skill IDs so they do not collide with generic skills named `art-factory` or `art-investigator`:

- `$adeptus-factorium-art-investigator`
- `$adeptus-factorium-art-factory`

## Install

Install each skill from a published repository ref containing these names. The `skill-installer` helper renames the destination folder but does not rewrite `SKILL.md` metadata; keep the folder name and frontmatter `name` aligned.

```powershell
$skillInstaller = Join-Path $env:USERPROFILE '.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py'
$codexSkills = Join-Path $env:USERPROFILE '.codex\skills'
$repo = 'denni1cd/adeptus_factorium'
$ref = '<published-ref-containing-this-change>'

python $skillInstaller --repo $repo --path skills/art-investigator --ref $ref --name adeptus-factorium-art-investigator --dest $codexSkills
python $skillInstaller --repo $repo --path skills/art-factory --ref $ref --name adeptus-factorium-art-factory --dest $codexSkills
```

Start a new Codex turn after installation, then explicitly invoke `$adeptus-factorium-art-factory` for a game-art task. The Factory pairs with the Factorium Art Investigator when the target game's envelope is missing or stale.

## Required target-game preflight

Before production work, confirm and report:

1. The active Factorium skill IDs and the exact target repository root, branch, and source revision.
2. The requested mode and authorized visual scope from the user's direction.
3. The target game's `.adeptus_factorium/art/ART_ENVELOPE.md`, `ART_INVENTORY.md`, `ART_DIRECTION.md`, `ART_AUDIT.md`, and `ART_PROGRESS.json`. If discovery artifacts are missing, run the Factorium Art Investigator against the exact target worktree before production.
4. A baseline image from the real game or its actual render path, the stable player-facing objective, and the scene-level visual acceptance test.
5. A run record for time spent, tools used, approaches attempted, and whether the integrated capture shows meaningful improvement.

Do not silently substitute another skill with a similar name. Generated assets, candidate counts, passing mechanics checks, and documentation do not count as visual progress without a meaningful integrated scene comparison. If the preflight cannot establish the requested Factory and Renaissance mode, stop and report the blocker.
