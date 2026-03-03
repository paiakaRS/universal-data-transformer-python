# Universal Data Transformation & Integration Suite (PDF/XLS to Structured Data) 🚀

This repository contains a professional-grade Python engine designed to solve the "Unstructured Data" challenge. As a Senior Engineer with 25+ years of experience in mission-critical ERP systems, I developed these tools to bridge the gap between legacy software exports and modern data architectures.

## 🛠️ The "Problem Solver" Approach

In real-world enterprise environments, data is often "dirty" or trapped in non-standard formats. This suite is engineered to handle:
- **Legacy XLS/HTML:** Using **BeautifulSoup**, I bypass the common "invalid format" errors of standard loaders by parsing Excel exports that are actually HTML-based XML.
- **Complex PDF Reports:** Powered by **Pdfplumber**, extracting high-precision data from unstructured financial and fiscal reports where standard OCR or text-readers fail.
- **Enterprise Robustness:** Integrated with **Traceback** and **Logging** for production-grade debugging and 100% data integrity.

## 🏗️ Technical Capabilities

### 1. XLS/HTML-to-TXT Professional Converter (`excel_to_txt.py`)
- **Engine:** Pandas + BeautifulSoup4.
- **Feature:** Specialized in parsing "XLS" files exported by legacy systems that are internally formatted as HTML/XML. 
- **Output:** Generates clean, delimited **TXT** files ready for SQL Bulk Loading or direct ERP ingestion.

### 2. PDF-to-TXT Intelligence Parser (`pdf_to_txt.py`)
- **Engine:** Pdfplumber.
- **Feature:** Logic-based text extraction using document coordinates to identify specific fields (Invoices, Tax Logs, Inventories).
- **Output:** Transforms visual reports into structured raw data, eliminating manual data entry.

## 📂 Architecture & Integration
These scripts function as a high-performance **ETL Middleware**:
1. **Extract:** Ingests complex XLS, CSV, or PDF files.
2. **Transform:** Sanitizes, maps, and cleanses data using **Pandas**.
3. **Load:** Outputs standardized TXT or SQL-ready formats for **Delphi/Firebird/Oracle** environments.

## 📦 Tech Stack
- **Python 3.x**
- **Pandas** (Data manipulation)
- **BeautifulSoup4** (Legacy XML/HTML parsing)
- **Pdfplumber** (Precision PDF extraction)
- **SQLAlchemy** (Database connectivity)

---
### 💼 Business Use Case
This suite is ideal for companies needing to automate the synchronization of third-party spreadsheets or legacy reports with their central database, ensuring zero data loss and 10x faster processing times.

**Developed by [GEFERSON DIETZE]**  
*Senior Software Engineer | Universal Data Integration & ETL Expert*
