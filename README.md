# Python Data Transformation Suite (Legacy System Integration) 🚀

This repository contains professional-grade Python scripts designed to automate **ETL processes** (Extract, Transform, Load) between unstructured files and legacy ERP environments.

As a Senior Engineer, I developed these tools to handle complex data formats that legacy systems cannot process natively, converting them into structured, high-performance **Flat Files (TXT)**.

## 🛠️ Included Tools

### 1. XLS-to-TXT Professional Converter (`excel_to_txt.py`)
- **Use Case:** High-speed extraction of data from multi-sheet Excel spreadsheets.
- **Feature:** Sanitizes legacy formatting, handles data types (dates, decimals), and exports fixed-width or delimited TXT files ready for **SQL Bulk Loading** or **Delphi TStringList** consumption.

### 2. PDF-to-TXT Intelligence Parser (`pdf_to_txt.py`)
- **Use Case:** Parsing non-structured PDF reports (Invoices, Tax documents, or Logs).
- **Feature:** Uses logic-based extraction to identify specific data fields within a document layout, converting visual reports into structured raw data for ERP integration.

## 🏗️ The Hybrid Integration Workflow
These scripts act as a **Middleware Layer**:
1. **Python:** Handles the complex parsing of modern/unstructured formats (XLS/PDF).
2. **Output:** Generates a standardized, clean **TXT** file.
3. **Legacy Ingestion:** The final system (Delphi/SQL) consumes the TXT file with 100% data integrity, avoiding the overhead of direct PDF/XLS library dependencies in the legacy core.

## 📦 Requirements
- **Pandas** (Data manipulation)
- **OpenPyXL** (Excel engine)
- **PyPDF2 / PDFPlumber** (PDF extraction)

---
**Developed by [GEFERSON DIETZE]**  
*Senior Software Engineer | Universal Data Integration & ETL Expert*
