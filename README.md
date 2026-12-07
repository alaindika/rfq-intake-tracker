# RFQ Intake Tracker

**Quotation-request intake and review with Power Automate, SharePoint and Power Apps.**

Independent demonstration by **Alain Dika**. Excel version tested December 6, 2026; SharePoint and Power Apps version built and tested December 7, 2026. All RFQ documents are fictional.

## Current version: intake through to human review

A request arrives in Outlook. The flow checks whether that email is already logged, saves its attachments to OneDrive, then creates one SharePoint list item. A private Power Apps screen lets a reviewer find requests, open their documents, assign an owner, change status and save notes.

```mermaid
flowchart TD
    A["Outlook: RFQ-SP email"] --> B{"MessageId already logged?"}
    B -->|Yes| C["Stop before file creation"]
    B -->|No| D["Save attachments to OneDrive"]
    D --> E["Create SharePoint record"]
    E --> F["Power Apps: review and update"]
```

- SharePoint `MessageId` is required and unique. A pre-check skips already logged emails; trigger concurrency is one.
- Missing attachments produce a review record, rather than a silently dropped request.
- Generated file-name prefixes avoid collisions between different emails containing the same original filename.
- The review screen has subject-prefix search, a status filter, newest-first ordering and authenticated document links.
- Intake fields are read-only in the app. Status, owner and review notes are editable. This is an interface safeguard, not a field-level security boundary.
- The app was published privately. Published-player changes were confirmed in the underlying SharePoint list.

## Inspect the tested build

| Material | What it contains |
| --- | --- |
| [SharePoint and flow rebuild guide](v2/SHAREPOINT_BUILD.md) | Column settings, action changes, expressions and field mappings. |
| [Power Apps configuration](v2/POWER_APPS.md) | The actual control names and Power Fx formulas used in the review screen. |
| [Test ledger](v2/test_results.csv) | Dated manual observations, with passed and partial checks kept separate. |
| [Evidence and limits](v2/VALIDATION.md) | What was verified, what remains untested and a short demonstration script. |
| [Fictional RFQ inputs](RFQ-2026-101.pdf) | Sample PDFs, with RFQ-2026-102.pdf and RFQ-2026-103.pdf alongside. |

The public repository is a rebuild guide and evidence package. It does **not** contain an importable flow or app export, live tenant URLs, connections, credentials or a publicly accessible app. Rebuild with your own Microsoft 365 permissions and connections.

## Scope and design limits

The list uses a personal SharePoint site through Microsoft Lists because this tenant did not allow creation of a team site. Attachments remain in OneDrive for Business. This demonstrates list integration and a review app; it does not demonstrate team-site provisioning, SharePoint migrations or a separate document-library build.

The flow copies email metadata and saves documents. It does not read PDF contents, calculate quotes or use generative AI. No business savings or ROI has been measured.

The lookup, attachment writes and final list write are separate operations. The unique list constraint protects against duplicate MessageIds at the list write, but this is not a transactional, exactly-once system: partial failures can leave files without a list item. Production work would require recovery, monitoring, retention rules, permission review, supported-file checks and testing at realistic volumes. The current subject filter is a demonstration convention, not robust business classification.

AI assistance was used for development and debugging. Behaviour was checked in the running Microsoft applications. The ledger distinguishes live manual tests from local file checks; no automated end-to-end test suite is claimed.

## Previous Excel version

The original Excel flow remains separate and unchanged. Its [build guide](BUILD.md), [expressions](EXPRESSIONS.md), [test procedure](TESTING.md), [test ledger](test_results.csv), [blank register](RFQ_Register.xlsx) and downloaded-file evidence remain available.

```bash
python verify_evidence.py
```

That command verifies the three published **v1** PDFs against their sources and SHA-256 manifest. It does not test the v2 app or execute either live flow.
