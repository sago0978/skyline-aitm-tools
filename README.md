# skyline-aitm-tools
Open-source Python automation tools for automotive modification engineering workflows, technical document verification, and TSE/AİTM compliance checklists.
## Overview

`skyline-aitm-tools` is a growing collection of open-source Python scripts designed to streamline repetitive workflows for automotive modification engineers preparing technical approval dossiers under Turkish regulations (AİTM) and standards body requirements (TSE).

The goal is to reduce manual data-entry errors, keep technical document archives structured, and standardize compliance checklists before final engineering review.

## Planned & Current Modules

- **Archive Organizer (`archive_tools`)**: Classifies technical documents (UYB, CoC, project approvals, translations), detects duplicates via SHA-256 hashing, and enforces consistent `BRAND/MODEL` folder structures.
- **Document Verification (`doc_check`)**: Compares key technical fields across registration documents, invoices, and approval certificates to flag mismatches or missing data.
- **Compliance Checklists (`checklists`)**: Generates standardized dossier checklists tailored to modification categories (e.g., LPG conversion, towing hook, body conversion, caravan, seat removal).
- **Template Helpers (`templates`)**: Assists with populating recurring Word/Excel/PDF reporting structures without altering approved layouts.

## Privacy & Disclaimer

- **No Personal or Client Data**: All examples, sample files, and test templates in this repository are anonymized. Real license plates, VINs, customer records, and registration documents are never included.
- **Engineering Responsibility**: These tools are workflow assistants only. Final technical verification, regulatory compliance, and engineering sign-off remain the sole responsibility of the authorized engineer.

## Getting Started

> This repository is under active initial setup. Individual scripts and usage guides are being documented and migrated incrementally.

### Requirements

- Python 3.10+

### Installation

```bash
git clone [https://github.com/sago0978/skyline-aitm-tools.git](https://github.com/sago0978/skyline-aitm-tools.git)
cd skyline-aitm-tools
