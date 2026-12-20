# Private source extraction

Use Python 3, PyMuPDF, Tesseract (English), and optional OCRmyPDF. Run the extractor with an exact local source file and private metadata:

```sh
python scripts/knowledge/ingest.py input.pdf orbit-private/extracted/SOURCE.json --metadata '{"key":"SOURCE","subject":"Accounting"}' --ocr --searchable-pdf orbit-private/searchable/SOURCE.pdf
```

Omit `--ocr` for the fast native-text and visual inventory pass. Each PDF page is rendered and fingerprinted, native text and word geometry are retained, and raster-image bounds are recorded. Sparse text or significant image coverage queues OCR; `--ocr` uses full-page OCR and stores separate native text, OCR text and TSV word positions/confidences. Optional OCRmyPDF output skips native-text pages to avoid damaging searchable text and verifies page counts. OCR on image-containing native-text pages remains separately searchable in JSON; it is not silently inserted into native PDF text. OCR English is a first pass; check all other language text and numerals manually. Non-PDF source CSV/TXT content is extracted in text form.

The tool emits only a non-content public summary to stdout. The JSON output holds private source content and must stay outside public Git. Generated PDFs, OCR strings, original files and provider IDs must remain private until redistribution rights are established.

Important: rendering, text extraction, and OCR are not equivalent to visual/academic review. All pages start with visual and academic review pending. Use teacher guides and exact page references to map lessons, and official keys to verify scoring. Document exceptions (including OCR skips/errors) and maintain a review queue.

Tests: the baseline source extractor was exercised on actual Drive files, including teacher guides, notes and scanned paper pages. A single-page sample produced OCR text and a readable searchable PDF. Full corpus OCR and manual review are separate acceptance criteria.
