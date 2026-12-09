# Cost and preservation review plan

Owner: lead agent, executing directly at the user's explicit request. No subagents or expert delegation.
Scope: revise the master PRD only as a specification; preserve the full product scope, all prior stable IDs, original URLs, and important source details. No app implementation, purchases, provider activation, or global-skill edits.

## Acceptance gates
- [ ] Archive the read v3.3 master byte-for-byte and record its hash, stable IDs and URLs before mutation.
- [ ] Verify RxDB free versus commercial scope and compare PouchDB, direct Dexie and direct SQLite with replication/engineering trade-offs.
- [ ] Specify one default local store per profile; no accidental duplicate databases or custom-sync cost hidden by a free licence.
- [ ] Cost model covers licences, infrastructure, AI, replication, assets, payment/gas, builds, stores, security and engineering/operations; figures are sourced prices or explicitly proposed budgets.
- [ ] Add server-enforced project-wide budgets and failure behavior; per-user caps alone are insufficient.
- [ ] Preserve existing stable IDs, all URLs from the archived master and all exact supplied v3.2 dependency/documentation URLs; record source-detail mapping and intentional supersession.
- [ ] Run supplied PRD validator and a deterministic ID/URL/detail preservation and consistency audit. Report link/secret-scan limitations honestly.

## Work stages
1. Baseline/source ingestion: complete. Read full v3.3 master (2547 lines), prior findings, plan, gates and relevant guidance. Original v3.2 provided again by user. Archived master and machine baseline: 430 stable IDs, 59 URLs. Enumerated 54 exact original dependency URLs. Red documentation check ran: 5 checks passed, 16 failed; nine original exact URLs absent from v3.3 (several had been replaced with documentation URLs). These must be restored alongside newer sources, not normalized away.
2. Official-source research: in progress. RxDB pricing/core/Dexie distinction, PouchDB replication, Dexie and SQLite docs fetched. Need bounded hosting/AI/platform pricing evidence.
3. Revision: pending. Default and alternative decisions to be clearly labelled; retain full advanced vision rather than removing expensive features.
4. Validation and delivery: pending.

## Known prior limitations
Previous Varlock scan hit an installed-CLI access denial in the delegated sandbox. No secret-scan pass inherited. No graph index or persistent memory was available in the earlier review; project findings are the local source record. Do not read raw secret files.
