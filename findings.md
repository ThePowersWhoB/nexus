# Findings

## Source and guidance
- Complete user v3.2 source recovered from parent session event 14 using session_bridge_read; full spill read in three ranges.
- Loaded station playbook, prd-generator plus all eight relevant resources and validator, teamwork, lgor-memory, process-annealing, infoverse, nexus-separation-of-concerns, planning-with-files, unlazy, varlock.
- Read SOUL.md, USER.md, AI_WORKFLOW.md. USER.md is a template, not evidence about identity. No unrelated edits.
- No Nexus target files discovered. Workspace station-hub/my-video manifests are unrelated, not a Nexus boilerplate.
- Source preserves REQ-01 through REQ-13; add explicit mapping to new stories/features.

## Discovery passes and slot map

Pass 1, eight aspects with source evidence (parent user #14):
1. Features: source 6.1–6.10 names authoring, site parts, funnels, snippets, admin, Web3, gaming, plugins, tri-agentic, chat.
2. Audience: source 5.1 names Indie Builder, Funnel Specialist, Web3 Architect, Autonomous Developer Agent and Multimodal Visitor.
3. Stack: source 3.1–3.9 and 7.1–7.7 supply the proposed dependency families.
4. Pain: source 1.1 says alternative to legacy WordPress/ClickFunnels/Elementor portals; market benefit remains hypothesis, no user study supplied.
5. Purpose/scope: source 1.1 and REQ-01–13 describe full framework, not one feature.
6. Fit: source 2 Rules 0–4 identifies Nexus factory conventions; unsafe static/security assumptions need explicit corrections.
7. Use cases: source 6.10 gives cart command, funnel creation and staking balance examples; source 12.2 gives authoring/publication tests.
8. Risks: source 11 names SQLite sync locking, XSS, prerender failures, storage collisions, hallucinated layouts, API leakage.

Pass 2, question bank (not an unnecessary interview; defaults captured in PRD):
- Purpose: What is first value? (scope: author→static read); what proves advantage? (metric: usability trial); why now? (no market evidence, hypothesis).
- Users: Who approves publication? (Publisher); who operates services? (Operator); who may claim rewards? (verified Member).
- Functionality: What ships first? (M0/M1); what is private? (authority-store data); what must work offline? (draft/export/local scene).
- UX: Brand source? (none, proposed tokens); accessible drag alternative? (keyboard controls); first-run path? (template→preview→export).
- Integrations: Provider eligibility? (gate); adapter licenses? (gate); Flyde/WebMCP compatibility? (spike).
- Metrics: Baseline device? (named profile); latency percentile? (p95 except field CWV p75); analytics trust? (source-labeled events).
- Timing: Deadline? (not supplied); staffing? (proposed 4 engineers); first demo? (walking skeleton).
- Risk: Unsafe script behavior? (opaque-origin default); sync authorization? (gateway/project isolation); offline score fraud? (no financial authority).
- Testing: Fixtures? (synthetic); negative tests? (replay/permission/cancellation); audit evidence? (blocking gates).
- Maintenance: Owner? (Operator); update policy? (monthly/dependency gates); restore? (daily export/30-day backup).
- Compliance: Jurisdiction? (Q); minors/rewards? (blocked real-value launch); redistribution license? (registry gate).
- Strategy: Core goal? (portable factory); alternatives? (source competitors, no unsupported parity claim); cancel criterion? (walking skeleton cannot run statically or license/authority budget rejected).

Pass 3, ten buckets: overview/strategy→§1,2,6; personas/stories→§3,10; behavior→§4,14,15; technical→§8,11–13; design→§5; metrics→§7; implementation plan→§9,17,18; risks→§19; QA→§16; maintenance→§20. Sources→§22; unresolved defaults→§21; glossary/trace→§23–24.

Slot map before drafting: overview filled; goals assumed measurable targets; personas filled with Operator/Player added as responsibility-derived actors; functional scope filled; UX assumed brand defaults; narrative filled; metrics assumed targets/no baselines; technical filled with compatibility/pin gaps gated; timeline assumed; architecture filled/no boilerplate; data/interface details specified as product contracts, not vendor claims; feature catalogue planned 160; QA/gates planned; risks filled; maintenance assumed; references mixed verified-source/user-provided with version pins unresolved; stories planned 40. No missing slot requires blocking the documentation deliverable. Unanswered commercial/legal/pin questions block only their release capabilities.

## Architectural corrections to carry forward
- Static artifacts cannot host privileged APIs or write repository files from arbitrary visitor browsers. Draft save, export, publish request, build, and deployment are distinct states.
- UI RBAC and token visibility do not keep shipped data secret. Broker/replication gateway/contract independently authorize writes and private reads.
- Same-origin try/catch, React boundaries and AST parsing are not isolation. Arbitrary snippets require opaque-origin sandbox or build-time reviewed trusted insertion; constraints vary by platform.
- Game events and browser analytics are untrusted; only verified receipts/proofs authorize rewards/revenue.
- Varlock schema is dotenv plus comment decorators, not GraphQL. PUBLIC_ values are public regardless of masking.
- EIP-2535 upgradeable selectors do not equal immutable behavior; storage append-only policy and governance needed.
- .gitignore does not stop OneDrive synchronization; DB must be outside synced folder.
- Browser voice inference is device/model dependent; speech recognition may use network; offline availability only after model and runtime verification.
- Capacitor mobile and Electron desktop are separate platform adapters; MV3 bans remote executable code.

## Draft and operational progress
- Station Hub task TASK-006 created and assigned @prd-generator; no other cards edited.
- Sections1–15 drafted, including40 stories with5 criteria each,22 flows with explicit failure/recovery and160 real observable feature behaviors derived from story criteria.
- Feature priority counts:44 High,116 Medium. Proposed phases:10/34/44/32/32/8 features before consistency audit.
- ENAMETOOLONG on one oversized PowerShell append before execution; switched to bounded edits. A subsequent edit observation guard required reread after shell append; reread and proceeded. No permission escalation.
- Additional official pages fetched/read: LinTO,Transformers.js,MCP SDK,MCP-UI,Puck,XState,Foundry,WCAG2.2. LinTO shipped wake words do not establish Hey Nexus model support. XState moving docs show v6alpha; do not infer stable package pin. MCP-UI now describes MCP Apps standard integration; compatibility snapshot required.

## Verification evidence
Official pages fetched and read on 2026-11-05 via context-mode: Astro GitHub Pages/routing; RxDB SQLite/Dexie/CouchDB; Varlock schema/Astro integration; WebMCP upstream; Capacitor docs; Electron security; Chrome MV3 code restrictions; Telegram Mini Apps; Particle docs homepage; EIP-2535; Flyde repository; Dodo webhooks. Key evidence: production RxDB SQLite requires Premium, trial 500-doc limit/no indexes; RxDB plugin does not use official CouchDB replication protocol; WebMCP README uses document.modelContext and is experimental; Capacitor docs show v8 but no tested patch pin; Electron recommends sandbox plus context isolation; MV3 remote code includes JS/WASM. Particle homepage now emphasizes Universal Accounts, so legacy Auth Core/automatic ERC-4337 provisioning requires provider-specific compatibility spike. No installed dependency versions established. Date command reports 2026-11-05. Python and Varlock are installed.
