# Cost review findings

Date: 2026-11-06 (host date). Executed by lead directly; no subagents.

## Verified primary-source findings
- https://rxdb.info/premium/ — core is free/open-source; published Pro starts USD99/month billed annually (USD1188/year arithmetic), Pro Plus USD239/month billed annually (USD2868/year arithmetic), Corporate USD4800/year. Premium SQLite/OPFS/filesystem and performance features are commercial. Do not say all RxDB requires payment. Pricing is a dated source observation, not a quote or approval.
- https://rxdb.info/rx-storage-dexie.html — free Dexie RxStorage exists; vendor recommends premium for professional performance. This recommendation is not evidence a free adapter is legally barred from production. Need exact release licence and observed collection constraints; paid pricing grid extraction includes icons that do not preserve inclusion semantics.
- https://dexie.org/docs/Dexie.js — direct Dexie wraps IndexedDB, offers live query and transactional APIs. It does not automatically replicate with CouchDB. https://dexie.org/pricing distinguishes Dexie Cloud (3 free production seats, paid seats/storage, paid on-prem offerings) from local library; do not call self-hosted Dexie Cloud free.
- https://pouchdb.com/faq.html and https://pouchdb.com/guides/conflicts.html — PouchDB implements CouchDB replication; immediate409 and eventual revision conflicts need app policy; deterministic winning revision is not user-approved merge. FAQ contains legacy browser quota claims, which are not adopted as current platform facts.
- https://pouchdb.com/adapters.html — browser IndexedDB and Node LevelDB defaults; old Cordova/Node WebSQL examples are not evidence of supported Capacitor native SQLite. Use browser storage on webview until separately tested.
- https://www.sqlite.org/copyright.html — deliverable SQLite code/documentation public domain; separate bindings/plugins/encryption/support may have their own costs/licences.
- https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits — GitHub Pages prohibited as free host for online business/ecommerce/commercial SaaS primary purpose. Retain static portability/demo target, not commercial default. Published1GB,soft100GB/month bandwidth,10min deploy timeout.
- https://developers.cloudflare.com/workers/platform/pricing — static asset requests free/unlimited under stated product terms; Workers Free100000requests/day and10msCPU; paid base USD5/month plus usage. Durable DB/storage/queues/egress billed separately; a worker cannot host a local CouchDB disk.
- https://developers.cloudflare.com/pages/platform/limits/ — Pages Free20000files,25MiB per asset; speech models often need external permitted storage/chunking. Build quota must be checked.
- https://dodopayments.com/pricing — standard USD4%+0.40 fee, international surcharge1.5%,subscription surcharge0.5% shown; eligibility/country/payment-method/refund/dispute/FX terms remain project-specific. Do not treat competitor's struck-through numbers as vendor rates.
- https://developer.apple.com/programs/whats-included — USD99/member-year; store commissions separate and region/program-dependent.
- https://playcanvas.com/pricing — hosted Editor Free public projects; Personal USD15/month private projects; Organization USD50/seat/month. Engine source and hosted authoring plan are distinct. Free should never imply private assets may be published without approval.
- https://elevenlabs.io/pricing/api — volatile model/billing/offer pricing; no single per-turn fixed rate adopted. Cloud speech disabled pending provider licence and budget approval.
- https://sqlite.org/wasm/doc/trunk/persistence.md — OPFS/worker/header/runtime constraints differ by VFS. Do not impose one universal COOP/COEP statement or promise wallets/iframes still function; not baseline browser DB.

## Review decisions under preparation
Prefer PouchDB for the sync-capable default because CouchDB-compatible replication is already required; use one store and existing replication rather than reimplementing sync for free Dexie. Retain direct Dexie as lighter no-sync profile, free RxDB as costed alternative, SQLite direct behind local/service ports. No adapter is a drop-in replacement. Need explicit PouchDB multi-document atomicity/uniqueness caveats and private transactional authority store.

## Errors/limitations
- One web_search call rejected >4 queries; split into two valid batches. No research result was fabricated.
- https://dexie.org/docs/License returns a soft404 despite HTTP200; not licence evidence. Use repository LICENSE.
- Prior delegated Varlock denial not treated as current scan success.

## Preservation baseline
Archived complete v3.3 at 100_master_prd.v3.3.0.baseline.md before mutation; SHA2561EABAEAA1AACB1FAC5E1445604D7005BA413490EEC6E4DA1F0DEFCACBB6C30EA. Machine baseline includes430unique stable IDs and59unique URLs. Original v3.2 exact URLs will be separately enumerated and checked, including links missing in v3.3 registry.
