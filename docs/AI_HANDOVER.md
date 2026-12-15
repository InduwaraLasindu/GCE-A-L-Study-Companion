# ORBIT — Complete AI Development Handover

**Purpose:** This document is the canonical handover for any AI assistant taking over development of Orbit, the Sri Lankan GCE Advanced Level study companion. Read this file, the linked repository docs, and the current source before editing anything.

**Repository:** https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion  
**Default branch:** `main`  
**Live GitHub Pages launcher:** https://induwaralasindu.github.io/GCE-A-L-Study-Companion/  
**Last known app baseline:** Orbit 2.6, dated 23 November 2026  
**Last verified original artifact:** `Orbit_2_6_Profiles_Studio_Offline.html`  
**Original SHA-256:** `ea498976009184e48bfebe73c35682d5012ada300a2d5f41b29e34e9937fc718`  
**Original file size:** 49,322,967 bytes (about 47 MiB / 48 MB)

---

## 1. Read this first — current reality

Orbit is a local-first study application for three Sri Lankan GCE A/L subjects:

1. Business Studies
2. Accounting
3. ICT

The last verified working app is Orbit 2.6, a large standalone HTML file containing the UI, application logic, question banks, source-page images and other educational material.

The GitHub repository is the source of truth for development from now on. However, **the full 48 MB Orbit 2.6 application has not yet been imported into the repository**. The repository currently contains migration/build/audit tooling, documentation, and a GitHub Pages launcher. Do not assume that the repository already contains the full question banks or a fully modular app.

The live GitHub Pages URL currently serves a **launcher**. It asks the user to select their original Orbit 2.6 HTML file, checks the exact SHA-256, and then runs it in the browser. The launcher does not contain the full question library. This was deliberately chosen to avoid publicly redistributing embedded exam scans, diagrams, teacher-guide extracts and other material before rights have been reviewed.

The GitHub Pages deployment workflow succeeded on 23 November 2026:
- Workflow: `Deploy Orbit Pages`
- Run: https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion/actions/runs/45231521935
- Deployment URL reported by GitHub: https://induwaralasindu.github.io/GCE-A-L-Study-Companion/

The complete local Orbit 2.6 artifact was available and hash-verified during preparation of this handover. If it is not attached or otherwise available in the new working environment, **ask the user to upload/provide the exact artifact**. Do not recreate it from screenshots, summaries or assumptions.

## 2. Verified Orbit 2.6 data inventory

The original HTML was inspected directly. It contains three JSON script payloads:

| Subject | Payload ID | Questions | Lesson/unit count | Shared contexts |
|---|---|---:|---:|---:|
| Business Studies | `orbit-data` | 770 | 18 | 8 |
| Accounting | `orbit-accounting-data` | 130 | 15 | 9 |
| ICT | `orbit-ict-data` | 150 | 14 | 1 |
| **Total** | | **1,050** | **47 subject-specific units** | **18** |

Question type counts from the current baseline:

| Type | Business Studies | Accounting | ICT | Total |
|---|---:|---:|---:|---:|
| Single-choice MCQ | 500 | 85 | 70 | 655 |
| Short answer | 183 | 45 | 80 | 308 |
| Fill in the blank | 70 | 0 | 0 | 70 |
| Multiple select | 12 | 0 | 0 | 12 |
| Diagram | 5 | 0 | 0 | 5 |
| **Total** | **770** | **130** | **150** | **1,050** |

These are baseline counts, not a claim that all 1,050 items have been manually re-verified against their original sources. Some written responses are self-assessed; never invent an automatic marking key for them.

The JSON subject banks also expose top-level fields including:
- `title`, `version`, `subject`, `chapters`
- `questions`, `shared`
- `niePages`, `modelPages`, `termPages`
- `lessons`, `resources`, `audit`, `studyPages`
- `competencies`, `paperPages`, `papers`
- Accounting/ICT also have `curriculumNote`

Question records include (depending on subject): `id`, `n`, `unit`, `grade`, `type`, `source`, `sourceCode`, `official`, `answer`, `options`, `stem`, `raw`, `images`, `pages`, `visual`, `sourceExact`, `context`, `contextParent`, `difficulty`, `topic`, `verified`, `caution`, `competency`, `mappingMethod`, `mappingScore`, `mappingAlternatives`, `competencyTitle`, `guidePage`, `mappingConfidence`, `paperYear`, `paperType`, `paperLabel`, `paperNumber`, `keyPage`, `cropMethod`, and `cropReviewed`. Not every field exists on every subject/question.

Business Studies also has fine-grained topic and competency mapping fields. Accounting/ICT contain paper year/type/number, key-page, page-reference and crop-review metadata for applicable questions.

## 3. Project history and design decisions

Orbit began as a Business Studies MCQ practice page. The user first asked for an interactive 350-question chapter-based MCQ experience, with submission-gated results, official answer key use, autosave, revision and quality-of-life features. The answer key for that initial set was at the final pages of its source PDF.

The app expanded into a broader learning system:
- Full question reconstruction, not merely displaying a whole PDF page for every question.
- Preserve exact original question wording and all information needed to answer it.
- Display source diagrams, tables, illustrations and question-specific crops where relevant.
- Model shared stimulus/context explicitly. Example pattern: “Study the following diagram/table and answer questions X, Y and Z.” The shared paragraph, diagram or table must appear for every linked question that depends on it.
- Place each question in the correct lesson using the teacher's guide/curriculum as the reference, not a guess based only on keywords.
- Add questions from national papers, model papers, term tests, short notes, teacher's guides and other useful study material.
- Add Accounting and ICT as independent subjects alongside Business Studies.
- Keep subject-specific progress isolated while also calculating read-only master statistics across all three subjects.

Prior Orbit milestones included a 2.5 three-subject build with question-focused source images/crops and shared contexts. A previously reported audit mentioned 44/44 scripted checks, 917 images decoded and six responsive viewport sizes. Treat that as a prior reported result, not a fresh test of every current interaction. Example contextual paper groups previously discussed include Accounting 2021 Q4–6 and ICT 2025 Q45–46. Recheck the current source data rather than assuming those examples remain unchanged.

The user later requested:
- Dynamic responsive layout for phones/tablets/desktop, especially Android tablets and phones, adapting to screen size, resolution and aspect ratio.
- A cartoonish hand-drawn visual language inspired by a reference website screenshot: warm cream background, heavy black outlines, offset hard shadows, bold red/yellow/blue panels, rounded cards and playful graphic details.
- A Netflix-like profile selector with separate learner profiles.
- A high degree of customization with fine-grained controls.
- AMOLED true-dark mode.
- Click and UI sound effects with user customization/mute/volume.
- Report generation and detailed progress tracking.
- Lesson understanding/confidence tracking, focus-necessity tracking, difficulty, retention/revision estimates, session management, and study analytics.
- Interactive elements and a motivating, non-boring study experience.
- A surprise feature was requested in the past; do not reveal the original surprise to the user. If rebuilding or extending, retain a small delightful discovery without spoiling it in advance.

## 4. Question fidelity and academic correctness — highest priority

Never prioritize quantity or visual polish over correctness.

### Exact reconstruction
- Preserve original text, punctuation, numbering, option labels/order, units, tables, diagrams and relevant instructions.
- Do not paraphrase an official question and present it as exact.
- Store a provenance pointer for every question: source file, source type, exam/year/term if known, page number(s), original question number and any relevant key page.
- Keep original source page images available for audit/reference where permitted.
- If a crop is used, ensure it contains the entire question and all required answer choices/information. Keep a link to the full source page.
- A question may span more than one source page. Do not cut off the continuation.
- Do not display an entire page as the only way to answer a question if the question can be faithfully isolated. The user's explicit complaint was that Accounting/ICT questions were showing a whole page instead of the question itself.
- Some questions are intentionally contextual groups. Model shared stimulus as a first-class object and link every dependent question to it. Render the common paragraph/diagram/table plus the specific question, not unrelated neighboring questions.
- Before changing crop logic or context rendering, inspect representative edge cases from all three subjects.

### Answer keys and grading
- The official answer key is at the end of the source document for the original 350-question Business Studies MCQ set.
- Use the official marking scheme/key when available and cite its source page.
- Distinguish official answer keys, manually source-verified keys, inferred/unverified keys, Orbit-authored questions, and self-assessment.
- Do not silently infer a correct answer. Unknown or ambiguous keys must be marked as unverified and must not contribute to automatic correctness scores.
- For short answers and essays, use self-assessment or a transparent rubric unless an official structured marking scheme exists.
- Keep answer keys hidden until submission when the chosen practice mode requires that.
- Audit duplicated/missing question numbers, mismatched options, wrong lesson mappings, orphaned shared contexts and source page references.

### Lesson mapping
- Use teacher-guide lesson/competency structure and page references as the primary curriculum map where available.
- Record mapping method, confidence, guide page and alternatives where the data supports them.
- Do not silently force uncertain questions into a lesson. Flag them for review.
- Preserve the distinction between a past-paper question's original paper identity and the lesson/topic to which it is mapped for revision.

## 5. Source material and Google Drive

The user has a Google Drive study collection:
- Parent folder: **ALs**
- Folder URL: https://drive.google.com/drive/folders/1L8YZDaDUEoWW2xLT43SOMfIewI86sNBL
- Known subject subfolder: **Business_Studies**
- Accounting and ICT materials were also part of the later three-subject expansion.

The user previously asked the assistant to inspect all files and subfolders, visually inspect documents again, identify MCQs and short questions in past papers, teacher guides and short notes, map questions precisely to lessons, and add useful items to Orbit. Relevant material may include:
- Sri Lankan GCE A/L national past papers and marking schemes
- Model papers and term-test papers
- Teacher's guide books / competency and lesson references
- Short notes and other subject-specific learning material
- Scanned PDFs containing diagrams, tables, charts and handwritten/printed content

**Important handover limitation:** This repository currently does not contain a complete, durable index of every Drive file and its extracted questions. A new agent must connect/use the user's Google Drive integration, enumerate the ALs folder and all nested subject folders, and create a real source inventory. Do not claim to have read all Drive files based only on this handover. If Drive connector access is absent, ask the user to connect it or provide source files.

Recommended indexing workflow:
1. Enumerate all nested folders and files; preserve Drive IDs, names, MIME types and folder paths.
2. Read/extract text and page metadata from every relevant PDF/document.
3. Visually inspect page images for scans, tables, diagrams, columns, symbols and OCR errors; text extraction alone is insufficient.
4. Create a source catalogue with subject, document title, year, paper type, source owner/publisher, file ID, page count and extraction status.
5. Extract question candidates with original numbering, exact wording, options, visual/context dependencies, answer-key references and source pages.
6. Map each question to teacher-guide lesson/competency, including guide page and mapping confidence.
7. Deduplicate repeated questions while retaining every source occurrence.
8. Flag uncertain OCR, incomplete crops, ambiguous answer keys and uncertain lesson mappings for human review.
9. Only then import verified content into subject banks and update the app's searchable question/paper library.

Do not publicly commit copyrighted scans or teacher-guide extracts without permission. Prefer user-local content packs, licensed content, original metadata plus source references, or user-controlled storage. Public GitHub Pages is public to everyone.

## 6. Existing repository implementation

Repository: https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion

Current known files:
- `README.md` — overview, current status, commands and Pages link
- `package.json` — Node project scripts; Node.js >=20
- `scripts/lib/legacy.mjs` — reversible payload extraction/rebuild and basic bank audit
- `scripts/import-legacy.mjs` — import original standalone HTML
- `scripts/build.mjs` — rebuild standalone HTML
- `scripts/audit.mjs` — check question IDs, units, contexts and MCQ answer option ranges
- `tests/legacy.test.mjs` — pipeline tests
- `docs/ARCHITECTURE.md` — architecture principles and proposed structure
- `docs/MIGRATION.md` — legacy import procedure and safeguards
- `docs/PAGES.md` — Pages launcher setup, privacy and limitations
- `docs/index.html` — current public launcher page
- `docs/sw.js` — small service-worker cache for launcher assets
- `docs/manifest.webmanifest` and `docs/icon.svg`
- `.github/workflows/deploy-pages.yml` — Pages deployment workflow

Commands:
```sh
node --version
npm run import:legacy -- "/path/to/Orbit_2_6_Profiles_Studio_Offline.html"
npm run build
npm run audit
npm test
```

Expected import outputs:
- `src/orbit.shell.html`
- `src/data/orbit-data.json`
- `src/data/orbit-accounting-data.json`
- `src/data/orbit-ict-data.json`
- `src/data/import-manifest.json`

Build output:
- `dist/orbit.html`

The data/source output and `dist/` are currently ignored by Git. This is intentional pending content-rights review. The importer extracts exactly three `application/json` script payloads by IDs:
- `orbit-data`
- `orbit-accounting-data`
- `orbit-ict-data`

The legacy audit is a structural sanity check, not a full academic correctness audit. It checks JSON, question arrays, unique IDs, positive unit numbers, shared-context references and MCQ option-key ranges. It warns about missing single-choice answer keys. Extend tests as schemas evolve.

## 7. Current GitHub Pages launcher behavior

Public URL:
https://induwaralasindu.github.io/GCE-A-L-Study-Companion/

The launcher:
- Provides a responsive cartoon-inspired landing screen.
- Accepts a local HTML file.
- Computes SHA-256 in the browser and accepts only the pinned baseline hash.
- Checks that all three subject JSON payload IDs exist.
- Stores the HTML in IndexedDB when available.
- Reopens the saved app on the same device/browser unless `?setup=1` is present.
- Has a remove-saved-copy option.
- Uses a service worker to cache only the small launcher assets.

Important caveats:
- The launcher is not the full app itself.
- The ~49 MB IndexedDB write may exceed storage quota or fail in private browsing. A session-only launch may still be possible.
- Profiles/progress are browser-local and do not sync across devices.
- The old `file://` origin and Pages HTTPS origin may have separate localStorage/IndexedDB. Use Orbit's export/import backup to migrate learner progress.
- The hash is pinned to this exact baseline. Any changed app version requires deliberate review and update of the hash/launcher.
- The app's embedded code executes in the Pages origin after import. Keep strict integrity verification; do not casually change it to accept arbitrary HTML.
- The service worker caches the launcher, not the imported full application payload.
- GitHub Actions Pages deployment succeeded, but do not infer that the complete end-to-end learner workflow has been tested on the user's Android tablet. Test it directly.
- The Pages workflow has a Node 20 deprecation warning from upstream actions; not a failed deployment. Consider updating action versions only after checking official current versions and regression-testing.

The README/PAGES documentation may need a small correction if any section still describes the deployment as merely “expected”; the live deployment succeeded.

## 8. Product experience and feature expectations

Preserve and improve these established feature areas:

### Study and practice
- Subject switcher at the Orbit header, with Business Studies / Accounting / ICT.
- Separate subject banks, chapters/lessons, question modes and paper practice.
- Multiple question types: single-choice, multiple-select, fill-in-the-blank, short answer, diagram completion/labeling, and other appropriate interactive types.
- Session modes configurable by lesson/topic, question count/scale and difficulty.
- Timed or untimed sessions, pause/resume, navigation, bookmarking, flagging, private notes and answer review.
- Reveal chapter/session results only at the appropriate submission point.
- Revision queue and spaced/retention-aware practice.
- Search/filter questions by lesson, topic, year, paper type and source.

### Profiles and progress
- Netflix-like profile selection (multiple learner profiles, avatar/name/customization).
- Independent progress and analytics for every profile and subject.
- Master dashboard aggregates all subjects for the active learner, but is read-only derived data.
- Correct/wrong/attempted/unattempted counts, accuracy, time invested, lesson coverage, difficulty performance, confidence/understanding and revision needs.
- Session history, progress charts, generated reports and exportable backups.
- Switching profile or subject must not leak unsaved answers or session state.
- Never treat profile selection as a security boundary; profiles are organizational local profiles, not password-protected accounts unless explicitly implemented later.

### Learning intelligence
- Track learner confidence/understanding and whether focused study is needed.
- Estimate retention from repeated performance and elapsed time; label estimates as estimates, not objective measurements.
- Difficulty calibration and adaptive question selection.
- Revision intervals should be explainable and tunable; avoid presenting speculative “AI predictions” as facts.
- Any answer prediction or estimated mastery must be clearly distinguished from verified correctness.
- Give the learner control over session size, difficulty, subject, lesson, question type and study mode.

### Customization and accessibility
- Light theme and true AMOLED dark theme.
- Theme accents, font size, density, card/layout choices, animation intensity, reduced motion.
- Sound effects: enable/disable, volume, sound style/individual event toggles; no forced sound.
- Responsive behavior for phones, tablets portrait/landscape, desktop, unusual aspect ratios and high-DPI displays.
- Touch-friendly controls and keyboard navigation.
- Respect `prefers-reduced-motion`; don't make animation a prerequisite for feedback.
- Preserve readability and avoid excessive visual clutter.

### Visual direction
The user explicitly selected a playful cartoonish/hand-drawn interface based on a reference screenshot:
- Cream/off-white paper-like background.
- Strong black borders and offset black shadows.
- Bold red, yellow and blue feature panels.
- Chunky typography, playful icons and sticker-like visual details.
- Responsive card layout and lively but purposeful animations.
- Keep it polished and legible, not childish or chaotic. Support a separate AMOLED dark theme without losing contrast.

## 9. Technical direction and recommended architecture

Do not continue expanding one giant HTML file as the only source of truth.

Recommended path:
1. Import the exact Orbit 2.6 baseline using the existing importer and verify the round-trip hash.
2. Keep an immutable baseline/rollback copy outside the public repo if educational material rights are unresolved.
3. Separate core application code from question data and visual source assets.
4. Modularize the app into data schemas, app state/storage, UI components, styles/themes, question renderers, analytics, session engine, reporting, import/export and tests.
5. Use a versioned data schema with migrations.
6. Keep a content manifest and provenance metadata.
7. Make optional single-file offline export a build target, not the only development format.
8. For Pages, publish app code and only rights-cleared assets. Load user-owned/local content packs or licensed question data separately.
9. Keep the app usable offline after initial code/content availability where browser capabilities permit.
10. Avoid introducing a backend/account service unless the user explicitly wants cross-device sync; the stated preference is local-first and free/low-cost.

Possible structure (adapt rather than blindly enforce):
```
src/
  app/
  components/
  features/
    practice/
    papers/
    profiles/
    analytics/
    revision/
    reports/
    settings/
  data/
    schemas/
    manifests/
  question-renderers/
  storage/
  styles/
  assets/
content-packs/      # private/local or rights-cleared only
scripts/
tests/
docs/
dist/               # generated, never hand-edit
```

## 10. Testing and release standards

The user expects careful, iterative work: plan first, implement one area at a time, test, audit, optimize, then repeat. Do not promise “perfect”; report concrete evidence.

For every substantial change:
- Write acceptance criteria before implementation.
- Add regression tests for the old behavior.
- Run `npm test`, `npm run audit`, build and round-trip hash tests where relevant.
- Check for JS errors, missing assets, broken links and invalid data.
- Verify all 3 subjects and each question type.
- Manually inspect questions with shared contexts, multi-page questions, diagrams and tables.
- Test submission/answer reveal, answer-key privacy, scoring, bookmarks, flags, notes, autosave and session recovery.
- Test profile/subject isolation and backup export/import round-trip.
- Test small Android phone, tablet portrait, tablet landscape and desktop.
- Test AMOLED mode, sound settings, reduced motion, keyboard/touch interactions and offline behavior.
- Test storage quota failure and interrupted imports.
- Check performance on mid-range mobile hardware; lazy-load large images and inactive subject data.
- Keep a release checklist and write down what was tested, where, and what remains untested.

Do not state that a feature is complete merely because its code exists or a unit test passes.

## 11. Immediate next steps for the incoming AI

Work in this order. Do not skip the baseline:

### Stage A — establish the working baseline
1. Read this file, README, ARCHITECTURE, MIGRATION and PAGES.
2. Inspect current GitHub main branch and recent commits before making changes.
3. Obtain the exact Orbit 2.6 HTML artifact from the user if not attached in the new environment.
4. Verify its SHA-256 against the pinned hash.
5. Run importer → builder → audit → tests; confirm exact round-trip equality.
6. Inspect existing tests and fix any actual defects without changing source data.
7. Update this handover if actual findings differ.

### Stage B — make Pages a real app, not just an importer
1. Assess whether the original UI can be hosted as separated app code while user content remains in local content packs.
2. Decide and document a safe, simple content-pack import model.
3. Replace the one-off launcher with a maintainable app shell only after proving compatibility.
4. Keep an optional single-file offline export.
5. Test browser quota behavior and mobile import reliability.
6. Do not upload the full question scans or guidebook pages publicly without rights clearance.

### Stage C — source library and question quality
1. Reconnect Google Drive and inventory all ALs files and nested folders.
2. Inspect all relevant documents visually as well as textually.
3. Build a source index and question-to-lesson mapping using teacher guides.
4. Improve question-specific crop and shared-context handling.
5. Audit exact wording, options, answer keys, question numbers and source references.
6. Add verified questions to the appropriate subject/topic/paper banks.

### Stage D — product refinement
1. Preserve profile/progress storage compatibility.
2. Improve responsive layout and cartoon-inspired design.
3. Refine paper practice, multi-question contexts and question renderers.
4. Improve lesson understanding, retention/revision, focus tracking and reports.
5. Expand customization and AMOLED/sound settings.
6. Iterate tests and audits until acceptance criteria pass.

## 12. User's working preferences

- Wants the assistant to take time and inspect the actual materials rather than guess.
- Wants deep indexing of Drive files and relationships between questions and lessons.
- Wants teacher guides used as the reference for lesson mapping.
- Wants original exam questions reconstructed faithfully with diagrams/tables and shared contexts.
- Wants robust intelligent study features, but accuracy and transparency matter.
- Wants the app to be highly interactive, engaging and visually polished.
- Wants broad customization and strong phone/tablet support.
- Wants the GitHub repository to be the primary project home and GitHub Pages to host the site.
- Keep solutions free/local-first where practical; do not add paid dependencies unnecessarily.
- Keep communication concise but report meaningful implementation/testing details.

## 13. Important do-not-do list

- Do not call the current Pages launcher the full hosted Orbit application.
- Do not assume the full v2.6 banks are already in GitHub.
- Do not publish third-party PDFs, scans, diagrams or teacher-guide extracts without rights review.
- Do not rewrite original exam questions when exact text is required.
- Do not detach a question from the shared context needed to solve it.
- Do not auto-grade unverified keys or self-assessed written answers.
- Do not merge subject progress or profile progress.
- Do not rename storage keys without tested migration and backup.
- Do not overwrite the only known-good v2.6 artifact.
- Do not declare completion without a real test report.
- Do not invent a Drive index, source page, curriculum mapping or question answer if it has not been inspected.

---

**Handover status:** Orbit 2.6 baseline and repository deployment are established. The GitHub Pages launcher is live. Full legacy source import, rights-cleared content architecture, Drive-wide indexing, modularization and comprehensive end-to-end verification remain the next major development tasks.
