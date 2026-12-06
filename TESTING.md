# Testing and evidence

## Completed checks

The live Microsoft 365 demonstration was exercised on December 6, 2026. [test_results.csv](test_results.csv) is a manual record of observed run outcomes, not an automated integration-test report. It includes an initial no-attachment run, duplicate replays, one PDF, two PDFs with a reused filename, a no-attachment test of the complete flow and downloaded-file verification.

The saved output PDFs are the actual files downloaded from OneDrive after the successful one-PDF and two-PDF runs. The three unprefixed source PDFs are fictional fixtures. Only source PDFs 101 and 102 were used in the completed attachment tests; 103 is an additional fixture, not evidence of another run.

## Repeat the live scenarios

Use a mailbox and storage location you control. Attach PDFs as actual email attachments, not links to OneDrive files.

| Scenario | Procedure | Expected check |
| --- | --- | --- |
| One document | Send `RFQ-DEMO` in the subject with PDF 101 attached. | One uniquely named stored file, one row, count 1, `Ready for review`. |
| Two documents and reused filename | Send a new email with PDFs 101 and 102. | Two new files, one new row, count 2. The earlier stored PDF 101 remains unchanged. |
| Missing documents | Send a new matching email with no attachment. | One row, count 0, `Needs review - no attachments`. |
| Same email replay | Resubmit an already successful run from Power Automate run history. | Duplicate gate ends the run successfully; the file loop and register write are skipped. |
| Different email, same documents | Send another new email with a previously used PDF. | A new request is logged. New email IDs are intentionally distinct. This boundary is documented; it was not a separate completed live test. |

Inspect run outputs as well as the register. The trigger may need time to poll and Outlook may need time to deliver the email. A run's green status alone does not prove its business fields or files are correct.

## Independently check the published file evidence

Run from the repository root:

```bash
python verify_evidence.py
```

The script checks every manifest entry, compares saved and source bytes, confirms SHA-256 and byte counts, rejects duplicate saved-file names, and checks that all published saved PDFs appear in the manifest. It uses Python's standard library and does not require Microsoft credentials.

The original names have been retained on the downloaded output files. Their GUID prefixes identify generated filenames, not account credentials or flow-run identifiers. Private message IDs, tenant URLs, workbook identifiers, connections and populated register exports are not published.

## Not yet tested

Protected or oversized emails, inline signature images, unsupported attachment types, service outages, load, concurrent writes from other flows, retry recovery and cleanup after partial failure. Do not infer that the demonstration handles these cases from the successful PDF tests.
