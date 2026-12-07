# Validation and boundaries

## Observed results

The [test ledger](test_results.csv) records **12 passed functional checks and one partial file-integrity check**, completed on December 7, 2026. These are manual tests of the running Microsoft 365 demo, not 12 automated tests and not a production acceptance suite. Related checks share the same small set of three fictional email requests.

The intake flow was saved and enabled. The replay test skipped attachment and record actions. A deliberate duplicate MessageId was independently rejected by SharePoint's unique-column constraint. The app's formula checker showed no errors. Status, owner and notes persisted to SharePoint from preview; a further note edit persisted from the published player after its SharePoint connection was approved.

## File integrity

F1's downloaded PDF matched the original byte for byte: 2,241 bytes, SHA-256 `4ac1b6c71f5c2b32ecd905c829cc0aaad539141e16f46ca46a6c5e62baae3c68`.

The included `f1_downloaded_output.pdf` is that downloaded file, renamed for public evidence. [file_integrity.json](file_integrity.json) records its source and digest. For example:

```bash
python -c "from pathlib import Path; import hashlib; a=Path('RFQ-2026-101.pdf').read_bytes(); b=Path('v2/f1_downloaded_output.pdf').read_bytes(); assert a==b; print(hashlib.sha256(b).hexdigest())"
```

The two-PDF run created the expected files and list links, but a browser timeout prevented downloading both for hashing. F7 remains partial. The original Excel version's three-file hash evidence is separate and does not establish v2 integrity for those unverified files.

Raw private run exports and screenshots containing account details are not published. The ledger is a written record of observations, not independently executable proof of every UI outcome.

## Three-minute demonstration

1. Show the queue and the three different test subjects. Explain the no-attachment review status.
2. Filter to In review and search by subject prefix. Open the fictional source PDF.
3. Edit a review note, save it and show the underlying SharePoint item after refresh.
4. Show the replayed flow run skipping file creation and list insertion.
5. Explain the unique MessageId constraint and why it does not make separate file/list operations transactional.

## Not established

No team-site provisioning, migrations, real business use, multi-user permission test, concurrent-user edit conflict test, load test, failure-recovery test, measured time saving or PDF field extraction is claimed. Inline images, protected/oversized mail and unsupported file types remain outside the completed scenarios. Staff permissions, retention and operational monitoring would need review before organisational use.
