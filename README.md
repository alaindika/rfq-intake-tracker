# RFQ Intake Tracker

**An email-to-register workflow for quotation-request intake, built with Power Automate, Outlook, OneDrive and Excel.**

Independent demonstration by **Alain Dika**, built and tested on **December 6, 2026** using fictional documents.

## The business task

A quotation request arrives by email. Someone has to save its documents, record the request and notice missing attachments. This workflow handles that intake step and leaves a reviewable register for the team. It does not price bids, interpret drawings or extract fields from the PDF contents.

## What happens

```mermaid
flowchart TD
    A["RFQ-DEMO email arrives"] --> B["Look up its MessageId in Excel"]
    B --> C{"Already logged?"}
    C -->|Yes| D["End without new files or row"]
    C -->|No| E["Retrieve and save any attachments"]
    E --> F["Write one register row"]
    F --> G["Ready for review, or flag missing attachments"]
```

- Saves attachments to OneDrive with unique file names.
- Records the email ID, sender, received time, subject, attachment count, file names, authenticated file URLs, review status and logging time.
- Flags requests without attachments rather than silently dropping them.
- Stops a replay of an already logged email before creating more files or another row.
- Processes runs sequentially to reduce conflicting writes to Excel.

## Evidence from completed runs

| Check | Observed outcome |
| --- | --- |
| One PDF | One stored file and one register entry, marked `Ready for review`. |
| Two PDFs in one email | Two stored files and one entry with an attachment count of two. |
| Original filename reused in a later email | Different generated names; the earlier file remained intact. |
| No attachments | An entry marked `Needs review - no attachments`. |
| Replay of an already logged email | The duplicate branch ended successfully; file handling and the register write were skipped. |
| Downloaded-file integrity | All three generated PDFs matched their source files byte for byte. |

The run outcomes were observed in Power Automate and recorded in [test_results.csv](test_results.csv). This repository does not contain raw run-history exports. The three downloaded output PDFs and their [SHA-256 manifest](file_integrity.json) let a reviewer independently repeat the file-integrity check:

```bash
python verify_evidence.py
```

This command checks the published files. It does not execute or retest the live Microsoft 365 workflow.

## Inspect or rebuild it

- [Step-by-step build guide](BUILD.md): actions, configuration and field mappings.
- [Power Automate expressions](EXPRESSIONS.md): duplicate check, file handling and review status.
- [Test procedure and boundaries](TESTING.md): how to repeat the scenarios.
- [Blank Excel register](RFQ_Register.xlsx) and [fictional RFQ PDFs](RFQ-2026-101.pdf).
- [Downloaded-file manifest](file_integrity.json) and [recorded checks](test_results.csv).

**Package status:** the live flow was saved and tested in Power Automate. An importable flow export is not included here. Use the build guide to recreate it with your own Microsoft 365 connections. The Excel template is blank; it is not the populated live register.

## Why these choices

**Message-level duplicate check.** Checking the email ID before file creation prevents the same logged email being processed again. It does not identify the same RFQ sent as a new email.

**Unique file names.** A generated prefix prevents two different requests containing `RFQ.pdf` from overwriting each other.

**Human review.** `Ready for review` means intake completed, not that the quotation is complete, correct or approved.

**Simple components.** The demonstration uses the Office 365 Outlook, OneDrive for Business and Excel Online (Business) connectors. It does not need an AI model to copy email metadata and save documents.

## Limits and next steps

- This is a small demonstration, not a production deployment or client engagement. No labour savings or business ROI has been measured.
- Excel lookup and write are separate operations. Sequential execution does not guarantee exactly-once processing.
- A failed run can leave files saved before the final row. A production version needs a recovery procedure, monitoring and an appropriate data store for its volume.
- Inline signature images, protected or oversized messages, unsupported file types, connection failures and load testing are outside the completed test set.
- File URLs in the live register require authorised Microsoft 365 access. The flow does not create public sharing links. Public files in this repository are fictional test documents only.
- AI assistance was used for development and debugging. The completed behaviour was checked against actual run outputs and downloaded files. The workflow itself does not use generative AI.

## A short demonstration

Send an `RFQ-DEMO` email with a sample PDF, inspect the stored file and register row, then replay the same successful run. Show the duplicate branch skipping the file and register actions. Finish with the missing-attachment case and explain what would need changing before business use.
