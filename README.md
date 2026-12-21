# Orbit — GCE A/L Study Companion

A local-first learning application for Sri Lankan GCE A/L **Business Studies, Accounting, and ICT**.

## Development status

The latest verified local application is **Orbit 2.6** (23 November 2026). This repository is now the source of truth **for development going forward**.

**Migration is in progress.** The existing 48 MB Orbit 2.6 standalone HTML has **not** been published in this repository. It contains embedded source-page images and third-party educational material whose redistribution permissions require review. Do not mistake this repository's migration tools for a completed hosted release.

### Existing Orbit 2.6 features

- 1,050 exercises across three subjects.
- Question-focused original-paper images and linked shared contexts.
- Separate learner profiles, separate subject progress, and a master dashboard.
- Paper practice, answer-key scoring, self-assessed written responses, and reports.
- Offline notes, reading search, adaptive revision, AMOLED mode, sounds, and responsive UI.

## Getting started with the repository

Requires **Node.js 20 or later**. No package installation, cloud account, paid runner, or build service is required.

1. Clone this repository.
2. Download the existing Orbit 2.6 HTML from the original ChatGPT project conversation.
3. Put that HTML at a path on your computer. Do not commit it to a public repository until its content and licenses have been reviewed.
4. Run the following in the repository:

~~~sh
npm run import:legacy -- "/path/to/Orbit_2_6_Profiles_Studio_Offline.html"
npm run build
npm run audit
npm test
~~~

The importer splits the exact HTML into a template and three JSON subject banks. The builder reconstructs a single offline file in dist/orbit.html. After importing the unchanged original, its SHA-256 must match the source artifact's hash (see docs/MIGRATION.md).

**Expected original SHA-256:**
ea498976009184e48bfebe73c35682d5012ada300a2d5f41b29e34e9937fc718

## Repository layout

- scripts/lib/legacy.mjs — reversible extraction and bank validation
- scripts/import-legacy.mjs — one-time import from an existing HTML build
- scripts/build.mjs — produces a standalone HTML
- scripts/audit.mjs — checks question IDs, keys, and contexts
- tests/legacy.test.mjs — executable pipeline tests
- docs/ARCHITECTURE.md — target architecture and storage design
- docs/MIGRATION.md — import instructions, limitations, and safeguards

Generated source banks and dist/ are ignored for now, pending a content-rights review. Existing Orbit 2.6 remains usable separately.

## Development rules

- Preserve the original question wording, source provenance, and shared information.
- Never auto-grade a question with an unverified answer.
- Keep all learners and all subjects' progress isolated.
- Export/import backups before migrations.
- Keep the interface usable on small phones, tablets, and desktops.
- Make changes testable and document what was **actually** verified.

Read the [complete AI development handover](docs/AI_HANDOVER.md) and use the [copy-ready prompt for the next AI assistant](docs/AI_HANDOVER_PROMPT.md) before continuing development. It records the verified baseline, data inventory, academic-fidelity rules, Drive indexing workflow, Pages status, architecture, roadmap and release standards. See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for architecture details.


## Orbit Cloud — private original application

**Site:** https://induwaralasindu.github.io/GCE-A-L-Study-Companion/

The original, SHA-256-verified Orbit 2.6 application is stored (gzip-compressed in two parts) in the separate private repository `InduwaraLasindu/Orbit-Private`. The public Pages repository contains only the authentication and synchronization client. No exam scans or learner data are published here.

### Owner setup

- On GitHub, create a fine-grained token scoped to **Orbit-Private** alone, with Contents read/write and Metadata read. Choose an appropriate expiration and renew before expiry.
- Enter the token and generate a strong random master password on the Orbit site. Keep the password in your password manager.
- The setup page generates an AES-256-GCM encrypted access configuration using PBKDF2-SHA-256 (600,000 iterations and a random salt). It stores only ciphertext locally. Deploy that ciphertext as `docs/orbit-access.json` once to enable master-password login from any device. Never commit a plaintext token or password.
- Token scope is restricted to the private repository. Revoking the token invalidates its encrypted configuration. A public encrypted configuration can be attacked offline, so use a randomly generated master password with high entropy.

### Cloud persistence

After authentication, Orbit retrieves the private app, verifies the original source hash and loads its original interface. Orbit storage is bridged to a private GitHub `progress.json` file, with autosaves, optimistic SHA checks, a save indicator, retry and backup. Writes are asynchronous and require an internet connection. Wait for **Saved to GitHub** before closing the tab or moving to another device. Concurrent changes trigger a warning rather than silently overwriting remote progress; use one active study device at a time. Old offline progress must be imported via Orbit's existing backup/import feature.

GitHub Pages has no server runtime. The secure gate protects the private app and data using GitHub repository access and a strong encrypted credential. The login page itself is public. This deployment requires owner setup and real GitHub authentication testing before it can be considered fully operational.
