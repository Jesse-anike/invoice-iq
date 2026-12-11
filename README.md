# INVOICE IQ — Invoice Data Extractor & Validator

InvoiceIQ converts text-based invoices into structured records, then checks arithmetic so finance teams can review exceptions quickly.

## Features
- Extract invoice numbers, vendors, dates, subtotal, tax and total.
- Validate subtotal + tax against the stated total.
- Optional LLM JSON extraction for irregular layouts.

## Run
```bash
python -m unittest discover -s tests -v
python main.py extract samples/invoice.txt
python main.py extract samples/invoice.txt --ai
```
Scanned PDFs require OCR upstream. Set `AI_API_KEY` for optional LLM extraction. Always verify values against the source invoice before payment. Python 3.10+.

Author: Anike-Moses Melie Jesse. MIT License.
