# SharePoint register and intake flow

Manual rebuild instructions for the demonstrated v2. Use your own connections, site URL and storage paths. The original Excel flow was copied, not overwritten.

## 1. Create RFQ Register

Create a Microsoft Lists list on an authorised SharePoint site. The tested tenant permitted a personal list but not a new team site.

| Internal column name | Type and demonstrated setting |
| --- | --- |
| Title | Built-in single line of text; email subject |
| MessageId | Single line of text; required Yes; enforce unique Yes |
| ReceivedTime | Date and time; include time |
| Sender | Single line of text |
| AttachmentCount | Number; zero decimal places; default 0 |
| FileNames | Multiple lines of plain text |
| FileLinks | Multiple lines of plain text; one authenticated URL per line |
| Status | Choice, using the values below |
| LoggedAt | Date and time; include time |
| Owner | Person, single selection, optional |
| ReviewNotes | Multiple lines of plain text |

Status choices: `Ready for review`, `Needs review - no attachments`, `In review`, `Quote sent`, `Closed`.

Create a private `Review Queue` view showing Title, ReceivedTime, AttachmentCount, Status, Owner and ReviewNotes. Sort ReceivedTime newest first. Preserve All Items for troubleshooting.

## 2. Copy and configure the flow

Save a copy of the Excel flow as `RFQ Intake Tracker - SharePoint`. Set the trigger Subject Filter to `RFQ-SP` so the two demonstration flows do not process the same test subject. Retain Inbox, Include Attachments No, Only with Attachments No, Importance Any and trigger concurrency one. Save **and enable** the copy before sending tests.

Replace Excel List rows with SharePoint **Get items**. Select your site and RFQ Register. Set Top Count to 1 and Filter Query to this inline text:

```text
MessageId eq '@{triggerOutputs()?['body/id']}'
```

Set the duplicate Condition's left side using the expression editor:

```text
length(body('Get_items')?['value'])
```

Operator: greater than. Right side: numeric `0`. In the true branch, terminate successfully. Keep the attachment handling and final create action after the condition. An actual Terminate action stops the rest of a duplicate run.

This checks the connector's email Message Id. A newly sent or forwarded copy is a different email, even if it describes the same RFQ. It does not deduplicate business requests or document contents.

## 3. Keep file handling

Retain the sequential attachment loop, Get Attachment (V2), OneDrive Create file, and the FileNames and FileLinks string variables from [the original expressions](../EXPRESSIONS.md). Keep attachments in your OneDrive `RFQ Intake Demo/Attachments` folder. Use `concat(guid(), '_', item()?['name'])` for names and decode retrieved contentBytes with `base64ToBinary(...)`.

The URLs must use your own verified authenticated folder prefix. Do not create public links. These file links depend on the storage path and require permission to the saved files.

## 4. Replace the Excel row action

Add SharePoint **Create item** after the attachment loop. Select the same site and list. Enter the following as expressions without `@{...}` unless using inline text. Internal action references must match your own flow.

| SharePoint field | Value or expression |
| --- | --- |
| Title | `triggerOutputs()?['body/subject']` |
| MessageId | `triggerOutputs()?['body/id']` |
| ReceivedTime | `triggerOutputs()?['body/receivedDateTime']` |
| Sender | `triggerOutputs()?['body/from']` |
| AttachmentCount | `length(coalesce(triggerOutputs()?['body/attachments'], json('[]')))` |
| FileNames | `trim(variables('FileNames'))` |
| FileLinks | `trim(variables('FileLinks'))` |
| Status Value | `if(greater(length(coalesce(triggerOutputs()?['body/attachments'], json('[]'))),0),'Ready for review','Needs review - no attachments')` |
| LoggedAt | `utcNow()` |
| Owner and ReviewNotes | Leave empty for human review |

Delete the old Excel lookup and row actions from the **copy**. Save and enable it. Verify the actual code view and run outputs, especially that length is evaluated as a number and Status is mapped to the choice Value. Use [the test ledger](test_results.csv) as a repeatable checklist, not a substitute for testing your own installation.
