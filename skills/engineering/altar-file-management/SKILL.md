---
name: altar-file-management
description: Organize, review, hand off, and safely retain Altar After Effects projects and media across Mac and Windows hosts. Route files to the right system, verify host roots and private remote previews, track approval-based Clip Bank copies, schedule only one-time post-decision retention checks, and clean up without losing sources or dependencies. Use for Altar file organization, cross-machine handoff, project structure, review previews, Clip Bank filing, or retention cleanup; not for host rollout, bulk sync, or media production.
---

# Manage Altar files

This skill is the SOP for file decisions. It does not own host rollout, AE authoring, rendering, media production, or bulk sync. Never claim a transfer, upload, share, playback, approval, rejection, or deletion without evidence from the relevant surface.

## Non-negotiable gates

- One machine edits a project at a time. Before handoff, finish local work, sync the source project through the host's verified workflow, and verify the receiving host before another edit.
- Resolve and confirm the existing Altar root on every host. Never guess a path, create a replacement root, or use a literal path from another machine. Keep host-specific paths out of shared notes.
- On the MBP, Hugo syncs manually. A local save, timestamp, or path is not cloud-freshness evidence; never silently trigger bulk sync.
- If the handoff or ownership is uncertain, pause that project and flag it. Unrelated projects may continue.
- A remote review preview is a separate private upload, not a side effect of project sync. No public links or sharing.
- Unknown ownership, references, dependencies, or rebuildability means preserve the files and ask. No recursive or bulk deletion.

## Route each file

| File | System of record |
|---|---|
| AE projects, creative assets, project media | Verified `Projects/Altar` root in My Drive |
| Code, docs, scripts, small regression fixtures | GitHub |
| Optimized web files | GitHub or R2 |
| SOPs and decisions | Notion |

Do not put code in Drive, project masters in GitHub, optimized web files in an unverified personal folder, or SOPs in a project scratch directory.

## Start with an inventory

Record, without private account IDs or unverified paths:

- project name, product/month, source project and comp;
- current host and editor; another active editor or pending handoff;
- verified root on this host and the intended remote destination;
- sync state as observed, not inferred;
- dependencies: footage, fonts, effects, linked comps, shared media and approved clips;
- review copy status, decision status, and any existing reminder reference.

Resolve the root using the host's current Drive/file browser or documented setup. Confirm that the existing root contains the expected project before editing. If it is absent or ambiguous, stop; do not make a new root to continue.

## Project structure

Use one product master rather than numbered project copies:

```text
[verified root]/Products/Glow/Altar Glow.aep
[verified root]/Products/Glow/01 Docs/
[verified root]/Products/Glow/02 Product Page/
[verified root]/Products/Glow/03 Showreel/
[verified root]/Products/Glow/04 Experiments/
[verified root]/Products/Glow/05 Shared Comps/
[verified root]/Products/Glow/06 Assets/
[verified root]/Products/Glow/Exports/
```

Put standout clips in `03 Showreel`. Put product recordings in that product's `06 Assets`; put finished renders in `Exports`. Keep reusable media once in `Library`, with source and license information, and prefer relative paths.

For social, use one monthly project:

```text
[verified root]/Social/YYYY/MM Month/Altar - Month YYYY.aep
[verified root]/Social/YYYY/MM Month/Assets/
[verified root]/Social/YYYY/MM Month/Exports/
```

`Brand` is identity. `References` is inspiration. `Research` is comparisons. `Releases` is launch kits. `Archive` is worthwhile retired work. Keep AE Auto-Save and caches local; do not put them in the shared project tree.

## Handoff and sync

1. Confirm the project lock and the verified source root.
2. Work locally in the existing project; keep the master and shared dependencies intact.
3. On handoff, save and close the project, then use the host's explicit sync workflow. Do not infer completion from local metadata.
4. Confirm the remote or receiving host sees the intended project version and dependencies before releasing the lock.
5. Record who owns the next edit and the evidence used. A conflict or uncertain version pauses only the affected project.

The skill never performs an unrequested bulk sync or invents a Mac mini/Windows path. Each host must independently prove its root and receipt.

## Review previews

### Local review

Open the comp in After Effects. Render only when requested. Reopen the changed project before finishing and check missing media, fonts, and effects.

### Remote review

For a remote review, upload an explicit private `Review` preview immediately and independently of project sync:

- default: 1080p H.264 MP4 or PNG/JPEG;
- MOV only for alpha or a high-quality intermediate;
- use a distinct Review copy, not the project master or a cloud placeholder.

Before sending a link, verify all of these on the actual remote surface:

1. intended private location and intended recipient access;
2. non-public sharing;
3. completed remote upload and the resulting version;
4. actual remote playback for video or image load for stills;
5. the link points to that verified copy.

A copied file, link creation, local sync, or placeholder is not upload proof. If upload, access, privacy, version, or playback cannot be verified, stop before sharing. Never make the preview public. Send the verified link in Orca only after these checks.

## Clip Bank and decision reminder

Only after Hugo approves a reusable MP4, file one copy in `Clip Bank/<product>/`, for example `glow_demo_neon-logo_v1.mp4`. Record its source project and comp in `index.csv`. Do not file rejected or unapproved media as approved reusable clips.

After an actual approval **or rejection**, schedule one one-time reminder for the specific Review copy, exactly seven days after that decision. The countdown starts at the decision timestamp, never at upload time. No decision means no countdown and no reminder.

The reminder is a scoped dependency/retention check. It must prompt inspection of the Review copy's retention, source-project protection, approved Clip Bank copy, shared dependencies, and essential evidence. It must not blindly delete anything.

### Current Orca scheduling recipe

Discover the current capabilities before scheduling; do not rely on remembered flags:

```text
orca automations create --help
orca automations trigger-options --bot <bot-name>
```

The current CLI discovery supports a bot one-shot with an explicit ISO-8601 deadline:

```text
orca automations create \
  --name "Review retention check: <review-copy>" \
  --bot <bot-name> \
  --once --by <decision-time-plus-7-days-with-offset> \
  --prompt "Check retention for <review-copy>; protect <source-project> and <approved-clip-or-state>; do not delete without verification." \
  [--item <orchestration-item>]
```

Use the actual local decision time plus seven calendar days, and include its numeric offset in `--by` (for example, `2026-12-21T15:30:00-05:00`). Do not use a recurring `--trigger`; `--timezone` is for recurring schedules, while the one-shot deadline is unambiguous through its ISO offset. The prompt names the exact Review copy, source project/comp, decision (approval or rejection), and evidence reference.

Before creating one, inspect existing automations:

```text
orca automations list --json
orca automations show <automation-id>
```

If an equivalent pending reminder already names that Review copy, do not create a duplicate. Verify its deadline and decision reference; edit the existing automation with the current one-shot deadline only if needed. Record the automation ID, exact deadline with offset, decision timestamp, and creation/edit confirmation. If scheduling fails or receipt cannot be verified, flag manual follow-up honestly and do not pretend a reminder exists.

Do not create this reminder while developing or validating this skill.

## Finish and clean up

Reopen changed projects and check missing media, fonts, and effects. Keep test sources, settings, results, and essential proof. Put large regression inputs in `Fixtures`; put useful examples in the relevant product master.

Delete or trash only with a narrow, verified decision:

| Candidate | Required proof |
|---|---|
| Reproducible render | Rebuildability verified first |
| Failed export | Confirm it is not evidence or a needed source |
| Obsolete scratch | Confirm no open dependency or review reference |
| Unused duplicate | Confirm ownership, dependents, and approved-clip status |

Check dependents across product, monthly, and shared projects before removal. Preserve source projects, approved Clip Bank copies, shared dependencies, and essential evidence. Unknown ownership or rebuildability means preserve and ask. Never use recursive/bulk deletion or bypass review retention and sync verification.

## Report

Return a compact evidence ledger:

- route and verified host root (redacted to a non-private description);
- editor lock and handoff owner;
- project/version and dependency checks;
- review upload/access/privacy/playback proof, or the exact blocked gate;
- approval/rejection status and Review-copy reference;
- reminder ID/deadline/receipt, or manual follow-up flag;
- cleanup candidates kept or removed and the proof for each;
- simulation versus live host/remote coverage.

Never include secrets, personal account identifiers, private Drive/document IDs, or an unverified link in tracked files or an Orca handoff.
