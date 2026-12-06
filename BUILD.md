# Rebuild the demonstration

This is a manual recipe for the saved and tested Power Automate workflow. It is not an exported definition. Use your own account, workbook and storage paths throughout.

## 1. Prepare storage

1. Create `RFQ Intake Demo` in OneDrive for Business and an `Attachments` subfolder.
2. Upload `RFQ_Register.xlsx` to `RFQ Intake Demo`.
3. Open the workbook and confirm the `Register` worksheet contains the table `RFQLog` with these headers:

   `MessageId`, `ReceivedTime`, `Sender`, `Subject`, `AttachmentCount`, `FileNames`, `FileLinks`, `Status`, `LoggedAt`.

Keep the workbook available through Excel Online (Business). The sample table contains no logged requests.

## 2. Configure the trigger

Create an automated cloud flow named `RFQ Intake Tracker` with Office 365 Outlook's **When a new email arrives (V3)** trigger. Connect your own mailbox.

| Setting | Value used in the demonstration |
| --- | --- |
| Folder | Inbox |
| Subject Filter | `RFQ-DEMO` |
| Include Attachments | No |
| Only with Attachments | No |
| Importance | Any |
| Concurrency control | On, degree of parallelism 1 |

Attachment contents are retrieved later using **Get Attachment (V2)**. The trigger still supplies attachment metadata. Keep messages without attachments eligible so they can be flagged for review.

## 3. Check for an already logged email

Add Excel Online (Business) **List rows present in a table**, selecting your workbook and `RFQLog`.

- **Filter Query:** `MessageId eq '` followed by the trigger's **Message Id** token and a closing `'`.
- **Top Count:** `1`.

Add a Condition comparing the number of returned rows with zero, using the expression in [EXPRESSIONS.md](EXPRESSIONS.md). If the count is greater than zero, add **Terminate**, status **Succeeded**, named `Skip already logged email`. Leave the other branch empty. Put the remaining actions after the Condition. The Terminate action stops a duplicate run before these actions.

## 4. Prepare the attachment lists

Add **Compose** containing the trigger's **Subject**. Initialise two empty **String** variables:

- `FileNames`
- `FileLinks`

## 5. Retrieve and store attachments

Add **Apply to each** using the attachment-array expression in [EXPRESSIONS.md](EXPRESSIONS.md). Within the loop, add these four actions in order:

1. Office 365 Outlook **Get Attachment (V2)**. Use the trigger's Message Id and the current attachment's `id`.
2. OneDrive for Business **Create file**. Select `/RFQ Intake Demo/Attachments`, use a generated prefix plus the original attachment name, and decode the retrieved `contentBytes` as shown in the expressions guide.
3. **Append to string variable**, `FileNames`. Append the saved file's name followed by a newline.
4. **Append to string variable**, `FileLinks`. Append its authenticated document URL followed by a newline. Replace the illustrative tenant and account placeholders in the expression with your own URL prefix. URL-encode the saved file name.

Keep the attachment loop sequential because it appends to shared string variables.

## 6. Write one row after the loop

Add Excel Online (Business) **Add a row into a table**, selecting the same workbook and table.

| Column | Value |
| --- | --- |
| MessageId | Trigger Message Id |
| ReceivedTime | Trigger Received Time |
| Sender | Trigger From |
| Subject | Compose output |
| AttachmentCount | Length of the attachment array |
| FileNames | Trimmed `FileNames` variable |
| FileLinks | Trimmed `FileLinks` variable |
| Status | `Ready for review` if attachment count is greater than zero; otherwise `Needs review - no attachments` |
| LoggedAt | `utcNow()` |

Leave the row action's normal success dependency in place. Do not configure it to mark intake successful after file-handling failure. A zero-attachment loop should still allow the review row to be written; confirm that case when testing.

## 7. Save and verify

Save the flow, enable it and follow [TESTING.md](TESTING.md). Observe actual files, register rows and run outputs. A saved designer without successful runs is not evidence that the workflow works.

Before adapting this to business use, agree on mailbox access, retention, permissions, allowed attachment types, failure recovery and the storage system appropriate to the request volume.
