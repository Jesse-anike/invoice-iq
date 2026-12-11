import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import extract_invoice
class InvoiceIQTests(unittest.TestCase):
 def test_extracts_fields(self):
  r=extract_invoice("ACME Ltd\nInvoice No: INV-22\nDate: 2026-12-10\nSubtotal: 100.00\nTax: 7.50\nTotal: 107.50")
  self.assertEqual(r["invoice_number"],"INV-22"); self.assertTrue(r["arithmetic_valid"])
 def test_flags_mismatch(self): self.assertFalse(extract_invoice("Subtotal: 50.00\nTax: 5.00\nTotal: 70.00")["arithmetic_valid"])
 def test_missing_total_needs_review(self): self.assertTrue(extract_invoice("ACME Ltd")["needs_review"])
