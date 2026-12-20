# Baseline verification — 2026-12-20

The original supplied Orbit 2.6 offline HTML was verified: SHA-256 `ea498976009184e48bfebe73c35682d5012ada300a2d5f41b29e34e9937fc718`; 49,322,967 bytes. The original importer/build produced an exact byte-for-byte match. After a literal replacement regression fix, the build still matched exactly. Seven Node tests passed; structural audit returned zero errors and one warning (Accounting `acc26-11`, no automatic grading key). Counts: 770 Business Studies, 130 Accounting, 150 ICT; shared contexts 8, 9, 1. No academic correctness or full interactive workflow claim is made.

GitHub Pages was incorrectly configured to build from the root of main. Switched publishing source to GitHub Actions, manually ran [Deploy Orbit Pages #5](https://github.com/InduwaraLasindu/GCE-A-L-Study-Companion/actions/runs/50611086831) (success), and verified both the live site root and setup URL show the expected launcher. The hosted app still requires local verified HTML import; no restricted embedded educational material was published.

The original app remains a private, immutable rollback artifact. The public source inventory is at [knowledge/README.md](../knowledge/README.md).
