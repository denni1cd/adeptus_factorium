---
name: adeptus-factorium-art-investigator
description: Discover an existing game's 2D and 3D artwork, gameplay context, dependencies, rendering requirements, and reachable production tools. Produce an evidence-backed Art Envelope and compact Art Inventory for Art Factory; do not make unauthorized artistic decisions.
---

# Art Investigator

## Mission

Investigate the actual target game before Art Factory acts. Discover what assets and scenes exist, how they are used in play, what the production pipeline requires, which visual conventions appear intentional, and how changes propagate across dependencies. Map both 2D and 3D systems where present. This is a discovery skill, not an image generator or an autonomous art director.

Treat the game as evidence. Do not assume a genre, art style, engine, sprite format, character model, rendering pipeline, or available generation tool. Concentrate on the user-selected scope and expand only when cross-cutting references matter.

## Working files (in the target game, not in Adeptus Factorium)

- .adeptus_factorium/art/ART_ENVELOPE.md — compact, sourced map of the project's art systems, visual conventions, production constraints, and uncertainties.
- .adeptus_factorium/art/ART_INVENTORY.md — navigational asset index, dependencies, source references, revisions, and coverage; never an unnecessary complete duplicate of every image.
- .adeptus_factorium/art/ART_DIRECTION.md — user-controlled desired visual destination, scope, references, preservation rules, and approvals. Read if present, but do not fabricate or approve it.
- .adeptus_factorium/art/ART_AUDIT.md — maintained primarily by Art Factory; read when earlier changes affect discovery.

If ART_DIRECTION.md is absent, record that gap and use only the explicit task scope; Art Factory defaults to Conservation Mode and may make reversible, identity-preserving repairs. Offer the starter template as an optional aid, not a prerequisite for useful work. Ask only when a material direction or protected-identity decision is missing. Clearly distinguish observations from desired direction; do not elevate existing artwork, recent model output, or genre conventions into an approved target.

## Discovery workflow

### 1. Locate art systems

Read project instructions and structure, then trace representative assets through manifests, engine imports, code references, scene declarations, animation configurations, UI layouts, atlases, procedural art systems, and build steps. Find the actual assets used by the game, including generated or packed intermediates. Identify ignored or obsolete assets where the evidence allows; do not presume that every file in an images folder is active.

Group according to the game's real systems: scenes, levels, characters, costumes, enemies, environments, modular kits, materials, shaders, lighting, effects, UI, cutscenes, icons, animation, or other useful families. Map actual 2D, 3D, procedural, and runtime-rendered pipelines where present. Mark unsupported or unverified toolchains distinctly; do not prefer one medium by default.

### 2. Establish visual evidence

Observe representative source images using available visual tools, not filenames alone. Record palette, silhouette, proportions, line quality, shading, lighting, composition, resolution, texture, perspective, expression, UI legibility, or other qualities where relevant. Distinguish repeated conventions from exceptions, intentional differences, placeholders, and one-off flaws.

Use project design notes and developer-approved references as intent evidence. Treat existing production art as a baseline and context, not an aspirational target unless the direction says to preserve it. In Renaissance work, help establish a scene-level baseline and capture route as well as representative asset views. Record contradictions and uncertainties. Never infer a desired overhaul, realism, detail, or photorealism from genre or implementation alone.

Identify credible visual examples and deliberate exceptions for each relevant family. ART_DIRECTION.md controls whether examples are preservation anchors or intent references; a reference does not require exact reproduction unless specified. Generated outputs are not automatically promoted into canonical references.

### 3. Map functional constraints and dependencies

For each relevant family, trace formats, dimensions, sprite-sheet layout, transparency, alpha premultiplication if pertinent, color space, anchors/pivots, animation frames, collision assumptions, nine-slice rules, scaling, atlas packing, import steps, naming, paths, script references, and platform constraints **only where supported by the game**.

Capture dependency relationships. A character redesign may affect sprites, portraits, expressions, outfit variants, animation frames, icons, narrative stills, and effects. Record which assets move together, what code/config would need a narrow change, and the safest validation method.

Do not claim successful gameplay integration from source inspection alone.

### 4. Assess execution environment

Identify which tools can actually be invoked in this run: image creation/editing, image inspection, asset conversion, testing/build tooling, and remote or local rendering backends. An installed local ComfyUI mentioned in previous context is not proof that this Work session can access it.

For each candidate toolchain record accessible/unavailable/unverified, supported 2D or 3D operations, formats, import/render path, necessary credentials or bridge, and realistic limits. Verify availability in the current production environment. A hybrid handoff is acceptable when demonstrated. An untested handoff or theoretical model capability is NOT executable feasibility.

Avoid installing tools, spending money, authorizing services, or changing external systems without the applicable user permission.

### 5. Build the envelope and inventory incrementally

Keep ART_ENVELOPE.md a concise guide that points to evidence. Suggested sections, adapted to the actual game:

- project/engine/art pipeline and authoritative evidence paths;
- scenes and asset families, observed conventions, direction references, deliberate exceptions;
- technical constraints, integration mechanisms, gameplay contexts, and test paths;
- dependencies and propagation risks;
- tool availability and unverified bridges;
- contradictions, gaps, and scope limits.

Keep ART_INVENTORY.md navigational, with entries at the asset family, scene, character, atlas, folder, or file level as useful. For each entry include source path/stable ID, dependencies, evidence, status (mapped/sampled/reviewed/unexamined/unknown), and version/commit or file fingerprint if available. Mark which kinds of checks were performed, so a style review cannot be mistaken for an integration test.

Never block on a complete per-file listing before useful work can begin. Preserve verified prior entries and update only affected regions when source or direction changes. A direction change may require re-evaluating a broad visual area, but generally should not force a fresh map of unchanged engine wiring.

### 6. Adversarial discovery check

Before completing discovery, actively look for exceptions outside obvious asset folders: animation definitions, inherited or synthesized sprites, generated effects, packed atlases, platform-specific files, UI scaling rules, localization-specific graphics, hidden costumes, and shared source images. Challenge any confident generalization based on too few examples.

Record what's actually inspected, what's merely inferred, and what cannot be verified. Do not mark all assets as visually reviewed because their directory was scanned.

## Handoff to Art Factory

Provide the envelope and inventory paths, discovered boundaries, visual contradictions, dependencies, available tooling, direction gaps, and representative scenes/assets for the authorized mode. Do not decide the desired style. Art Factory applies the developer's approved scope, selects production methods within it, and obtains independent review of coherent substantive batches without adding a repeated user-approval gate.

## Scope exclusions

Do not perform licensing, copyright, provenance, or commercial-rights auditing as part of this workflow. Do not build a dedicated asset database or permanent model-specific automation unless the target game or user requires it. Do not invent a global runtime or batch limit; use the implementing environment's limits.

## Completion standard

A downstream agent can use the envelope and inventory to find actual asset sources and runtime scenes, identify dependencies and preserved requirements, capture a baseline, choose representative tests, and see which 2D/3D tools and visual/technical claims are verified versus unknown. Discovery is useful without claiming exhaustive coverage.
