# Releases

Record of official releases for Dash2Dock Animated, aligned by GNOME Shell major version.

---

| Release | GNOME Target | Branch | Git Tag | Release Files | Date | Highlights |
|---|---|---|---|---|---|---|
| **v51.0** | GNOME 51 | `g51` | `v51.0` | [`dash2dock-lite-v51.0.zip`](dash2dock-lite-v51.0.zip)<br>`dash2dock-lite@icedman.github.com.zip` | 2026-11-29 | **Fork (D2Dock): GNOME Shell 51 support** — first 51 release. `shell-version` 45–51, St.BoxLayout orientation shim, PopupMenu open/close params shim, overview dash reactivity, hover/magnification fix (#397), off-stage animation guard, Blur my Shell slider fix, D2Dock fork metadata/README/installer. |
| **v50.1** | GNOME 50 | `g50` | `v50.1` | [`dash2dock-lite-v50.1.zip`](dash2dock-lite-v50.1.zip)<br>`dash2dock-lite@icedman.github.com.zip` | 2026-10-15 | Animation rise curve modes, bounce clipping & badge sync fixes, label alignment & initialization robustness. |
| **v50.0** | GNOME 50 | `g50` | `v50.0` | [`dash2dock-lite-v50.0.zip`](dash2dock-lite-v50.0.zip)<br>`dash2dock-lite@icedman.github.com.zip` | 2026-10-07 | Major Milestone: Extensive updates -- hardened by AI. GNOME 50 baseline support, performance fixes, menu overhaul. |

---

## Release Details

### [v51.0] — 2026-11-29 (D2Dock fork)
* **Target GNOME:** 51 (also declares 45–50, same as upstream `g51`)
* **Branch:** `g51`
* **Tag:** `v51.0`
* **Artifacts:**
  - `dash2dock-lite-v51.0.zip` (GitHub Release asset)
  - `dash2dock-lite@icedman.github.com.zip` (EGO-format zip, same content)

#### Changes in this fork release
* Based on upstream `g51` (commit `16019172`) + merged PR #399 (`nilaymallikk/g51-fix`).
* GNOME 51 compatibility: `St.BoxLayout` orientation shim (`setBoxLayoutOrientation`), `PopupMenu.open()/close()` params object shim, overview dash reactivity handling.
* Fixes hover magnification / pointer reactivity regression on GNOME 51 (#397): removed the `reactive = false` line in `setupDashProxy`.
* Guarded off-stage animations (`_beginAnimation` no longer measures the dash before `addToChrome()`), avoiding `St-CRITICAL get_theme_node` spam.
* Blur my Shell 76 dock support: `_slider` is now a real `St.Bin` actor.
* GNOME 49+ compatibility: replaced removed `Meta.Window.get_maximized()` with `is_maximized()` (fixes EGO review error EGO-C49-004).
* `metadata.json`: name `D2Dock`, url `https://github.com/Mukesh-RM/D2Dock`, version `5100`, donations removed, `original-authors` kept (`icedman`), uuid unchanged (`dash2dock-lite@icedman.github.com`).
* README/installer updated for this fork (attribution to icedman, GPL-3.0 preserved).
* Prepared with AI assistance (Hermes/Casey); disclosed here for transparency.
* Verified statically on Node 26: `node --check` on all shipped JS, ESLint (0 errors), `tools/check-settings.py` (0 errors). Runtime verification must be done on a GNOME Shell 51 session (`make smoke` needs `mutter-devkit` + `gnome-shell`).

### [v50.1] — 2026-10-15
* **Target GNOME:** 50
* **Branch:** `g50`
* **Tag:** `v50.1`
* **Artifacts:**
  - `dash2dock-lite-v50.1.zip` (GitHub Release asset)
  - `dash2dock-lite@icedman.github.com.zip` (EGO upload asset)

#### Features
* Animation rise curve options: linear proximity, cosine bell, and smoothstep polynomial.
* Interactive curl installer script.

#### Bug Fixes & Stability
* Dock strut and dwell initialization ordering before creating dash to prevent undefined property access.
* Synchronous label alignment on `showLabel` and robust fallback calculation for transformed size.
* Notification badge translation synchronized with bouncing icon animation.
* Footprint expansion and renderArea sizing to prevent bounce clipping at dock bounds.
* Icon click handling stability improvements.
* Shader effect unification onto `ColorShaderEffect` with pruned redundant shader code.
* Settings reactions data-driven refactoring with coalesced flush.


### [v50.0] — 2026-10-07
* **Target GNOME:** 50
* **Branch:** `g50`
* **Tag:** `v50.0`
* **Artifacts:**
  - `dash2dock-lite-v50.0.zip` (GitHub Release asset)
  - `dash2dock-lite@icedman.github.com.zip` (EGO upload asset)

#### Milestone Note
> **Extensive updates — hardened by AI.** Comprehensive stabilization, leak elimination, lifecycle audit, and GNOME 50 compatibility.

#### Features
* First-class support for GNOME Shell 50.
* Dock item context menu upgrade & polish.
* Custom icons drag/click alignment fixes.

#### Bug Fixes & Stability
* Strict idle CPU budget enforcement (0% wakeups and clean pacing when idle).
* Animator lifecycle teardown cleanup & zero-leak probe compliance.
* Proper cleanup across enable/disable cycles.

#### Changes & Internal
* Cleaned packaging pipeline and automated release orchestration.
* Shipped release helper toolset (`tools/release.sh`, `tools/publish.sh`).
