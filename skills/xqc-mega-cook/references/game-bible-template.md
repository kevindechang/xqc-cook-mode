# Project Bible — [Project Name]

> Living ground-truth workspace for all sessions and subagents. Read this before making
> structural changes, and update it whenever a core decision, prototype, or visual direction
> changes.

## 1. Core Fantasy & Fun Loop ("Is It Fun?")
- **One-line pitch:** [What makes this immediately fun to play or use?]
- **Core 30-second loop:** [Action -> Feedback -> Reward -> Escalation]
- **Target platform / engine:** [e.g., Web / Three.js / Unreal Engine 5 / Roblox / Python]

## 2. Visual & Audio References ("References, References, References")
- **Reference images / URLs / clips:**
  - [Link or local path + what to copy: lighting, shaders, camera angle, UI]
- **Art style & vocabulary board:**
  - [e.g., stylized low-poly, volumetric fog, cel-shaded, high-contrast rim lighting]
- **Known model boundaries:**
  - [e.g., use pre-built character rigs for faces; generate environments & props]

## 3. Tunable Constants (`F5` DJ Panel)
Expose these live in the in-app debug overlay so feel can be iterated without re-prompting:
- `gravity`: [default]
- `acceleration`: [default]
- `damping_or_friction`: [default]
- `camera_smoothing`: [default]

## 4. Active Prototypes & Experiments
| Prototype | Direction / Hypothesis | Status | Fun Verdict |
| :--- | :--- | :--- | :--- |
| `proto-1` | [Core loop baseline] | In Progress | [TBD] |

## 5. Saved Spells (Recurring Corrections & Rules)
- [Rule learned from user feedback — never repeat this mistake]

## 6. Handover Log (Git Checkpoints)
- **Last known-good commit:** `[commit-hash or branch]`
- **What works right now:** [List]
- **What is broken / next up:** [List]
