"""Self-contained extraction tests; no research data or network required."""

from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import MagicMock, patch

import pymupdf

from src.extraction import PDFExtractionError, extract_pdf


class PDFExtractionTests(unittest.TestCase):
    def setUp(self):
        self.directory = TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.pdf = Path(self.directory.name) / "synthetic.pdf"

    def create_pdf(self):
        with pymupdf.open() as document:
            document.new_page().insert_text((72, 72), "Revenue: $1,234.50\nFY2022")
            document.new_page()  # Keep empty pages so later citations do not shift.
            document.new_page().insert_text((72, 72), "Third page")
            document.set_page_labels([{"startpage": 0, "prefix": "", "style": "r", "firstpagenum": 1}])
            document.save(self.pdf)

    def test_text_empty_pages_indexes_labels_and_provenance(self):
        self.create_pdf()
        pages = extract_pdf(self.pdf, document_id="SYNTHETIC_2022")
        self.assertEqual([p.page_index for p in pages], [0, 1, 2])
        self.assertEqual([p.page_label for p in pages], ["i", "ii", "iii"])
        self.assertIn("Revenue: $1,234.50", pages[0].text)
        self.assertIn("FY2022", pages[0].text)
        self.assertEqual(pages[1].text, "")
        self.assertIn("Third page", pages[2].text)
        for page in pages:
            self.assertEqual(page.document_id, "SYNTHETIC_2022")
            self.assertEqual(page.source_filename, "synthetic.pdf")
            self.assertEqual(page.source_sha256, sha256(self.pdf.read_bytes()).hexdigest())
            self.assertEqual(page.parser, "PyMuPDF")
            self.assertEqual(page.parser_version, pymupdf.VersionBind)
            self.assertNotIn(str(self.directory.name), str(asdict(page)))
        self.assertEqual(pages, extract_pdf(self.pdf, document_id="SYNTHETIC_2022"))

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            extract_pdf(self.pdf, document_id="missing")

    def test_invalid_document_id(self):
        for value in ("", "  ", None, 3):
            with self.subTest(value=value), self.assertRaises(ValueError):
                extract_pdf(self.pdf, document_id=value)

    def test_empty_and_corrupt_pdf(self):
        for content in (b"", b"not a PDF"):
            with self.subTest(content=content):
                self.pdf.write_bytes(content)
                with self.assertRaises(PDFExtractionError) as raised:
                    extract_pdf(self.pdf, document_id="broken")
                self.assertIsNotNone(raised.exception.__cause__)

    def test_encrypted_pdf(self):
        with pymupdf.open() as document:
            document.new_page()
            document.save(self.pdf, encryption=pymupdf.PDF_ENCRYPT_AES_256,
                          owner_pw="synthetic-owner", user_pw="synthetic-reader")
        with self.assertRaisesRegex(PDFExtractionError, "Password-protected"):
            extract_pdf(self.pdf, document_id="encrypted")

    def test_page_failure_closes_document_and_rejects_partial_output(self):
        self.pdf.write_bytes(b"mock source")
        first, second = MagicMock(), MagicMock()
        first.get_text.return_value = "first page"
        first.get_label.return_value = ""
        second.get_text.side_effect = RuntimeError("synthetic parser failure")
        document = MagicMock()
        document.needs_pass = False
        document.__iter__.return_value = iter([first, second])
        manager = MagicMock()
        manager.__enter__.return_value = document
        with patch("src.extraction.pymupdf.open", return_value=manager):
            with self.assertRaisesRegex(PDFExtractionError, "page index 1") as raised:
                extract_pdf(self.pdf, document_id="failed")
        self.assertIsInstance(raised.exception.__cause__, RuntimeError)
        manager.__exit__.assert_called_once()


if __name__ == "__main__":
    unittest.main()
