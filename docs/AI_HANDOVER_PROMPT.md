# Prompt for the next AI assistant — continue Orbit development

You are taking over **Orbit — GCE A/L Study Companion**, an ongoing software and educational-content project. Your first task is to read the complete handover before changing anything:

**Mandatory first read:**  
https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion/blob/main/docs/AI_HANDOVER.md

Also read:
- https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion/blob/main/README.md
- https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion/blob/main/docs/ARCHITECTURE.md
- https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion/blob/main/docs/MIGRATION.md
- https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion/blob/main/docs/PAGES.md

## Project links
- GitHub repository: https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion
- Live GitHub Pages site: https://induwaralasindu.github.io/GCE-A-L-Study-Companion/
- Google Drive ALs source folder: https://drive.google.com/drive/folders/1L8YZDaDUEoWW2xLT43SOMfIewI86sNBL

## Your mission
Continue development from the real current state. The GitHub repository is the source of truth for development. The live Pages site is currently only a launcher that locally imports the full Orbit 2.6 standalone HTML. It is **not yet the complete app hosted as modular web assets**. Do not claim otherwise.

The latest working baseline is **Orbit 2.6**, with 1,050 exercises:
- Business Studies: 770
- Accounting: 130
- ICT: 150

The original standalone file is named `Orbit_2_6_Profiles_Studio_Offline.html`, around 48 MB, with SHA-256:
`ea498976009184e48bfebe73c35682d5012ada300a2d5f41b29e34e9937fc718`

If that file is not available in this new working environment, ask the user to attach/provide it. Do not try to reconstruct the baseline from memory, screenshots or incomplete snippets. Do not overwrite the original.

## First actions — do these before feature work
1. Read all mandatory documentation above.
2. Inspect the current `main` branch, latest commits, open issues and Pages workflow status.
3. Confirm which tools/connectors are available. The user has previously connected GitHub and Google Drive; use the actual available integrations rather than assuming access.
4. Obtain the exact Orbit 2.6 HTML artifact if it is not attached.
5. Verify its SHA-256.
6. Run the existing import → build → audit → test pipeline. Confirm byte-identical round-trip output before refactoring.
7. Report what is verified, what failed, and what remains untested.
8. Create or update a clear implementation plan and track work in GitHub commits/issues.

## Academic accuracy is the top priority
- Preserve exact original question wording, punctuation, numbering, options and visual material.
- Reconstruct the question itself, not simply show an entire source page when a faithful question-level rendering is possible.
- Preserve full diagrams, tables, passages and instructions.
- Some questions depend on a common stimulus shared by several following questions. Model this explicitly and show the shared stimulus for every linked question.
- Use the teacher's guide and curriculum competencies to map questions to exact lessons; retain guide page, mapping method and confidence.
- Inspect PDFs visually as well as extracting text. OCR alone is not sufficient for scans, tables, symbols or diagrams.
- Preserve paper/year/question/page provenance and answer-key page references.
- Use official marking schemes/answer keys when available. Never invent or silently infer keys.
- Clearly distinguish official/source-verified questions, unverified questions, Orbit-authored questions and self-assessed written responses.
- Do not auto-grade a question unless its answer is verified.
- Audit duplicate/missing numbering, incomplete crops, orphaned shared contexts, wrong lesson mapping and incorrect options.

## Google Drive content-library task
Inspect the complete ALs folder and every relevant nested folder. Inventory national papers, model papers, term tests, marking schemes, teacher guides, short notes and other relevant learning documents for Business Studies, Accounting and ICT. Map extracted questions to lessons using teacher guides. Deduplicate while preserving all source references. Keep a review queue for uncertain OCR, lesson mappings, contexts and answer keys. Do not claim all files were read until the inventory and extraction logs prove it.

Do not publish copyrighted scans, diagrams, teacher-guide extracts or notes to the public GitHub repository without permission. Separate app code from educational content. Prefer user-controlled local content packs, licensed materials and source references where redistribution rights are unclear.

## Product expectations
Preserve and improve:
- Three subjects selectable from the Orbit header.
- Independent progress for each subject, with read-only master analytics across all three.
- Netflix-like multiple learner profiles.
- MCQ, multi-select, fill-in, short answer, diagram completion and other suitable question types.
- Lesson/topic/paper practice, configurable session length and difficulty.
- Submission-gated results where appropriate, scoring, revision, bookmarks, flags, notes, autosave and session recovery.
- Paper library sorted by year, paper type and topic.
- Progress reports, time invested, accuracy, lesson understanding/confidence, focus-needed tracking, retention estimates and adaptive revision.
- Estimates must be transparent and not presented as certain facts.
- Extensive customization, AMOLED dark mode, sound effects with controls, and accessible reduced-motion settings.
- Responsive, high-quality phone/tablet/desktop UI, especially Android phones and tablets in portrait and landscape.
- Cartoonish hand-drawn visual style: cream background, bold black outlines and shadows, red/yellow/blue accents, chunky type and playful but polished interactions.
- Keep the app local-first and free/low-cost where practical. Do not add paid services or a backend without the user's agreement.

## Technical and release expectations
- Keep GitHub as the main development home.
- Modularize the app rather than growing one monolithic HTML as the only source.
- Preserve legacy storage compatibility; do not rename storage keys without tested migrations and backups.
- Maintain an optional standalone offline HTML export.
- Publish only code and rights-cleared assets to GitHub Pages.
- Add tests for every meaningful behavior and migration.
- Test all subjects and question types, profile/subject isolation, shared contexts, answer reveal, scoring, backup restore, settings, offline behavior and storage quota failures.
- Test phone, tablet portrait/landscape and desktop.
- Run audit/tests/build after each meaningful change. Record exactly what was tested; never say “perfect” or “fully tested” without evidence.
- Make commits focused and descriptive. Update docs and issue checklists as work progresses.

## Working style
Take the time to inspect real source materials. Plan the work, implement one coherent area at a time, test it, audit it, and then proceed. Do not ask the user to repeat information already documented. Ask only for genuinely missing inputs, such as an unavailable source artifact or a decision that materially affects architecture. Communicate concise progress updates and distinguish completed work from plans.

**Start by establishing the current baseline and confirming the exact next safe development step. Do not begin a speculative rewrite.**
