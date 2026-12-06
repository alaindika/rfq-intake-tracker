# Power Automate expressions

These expressions document the tested design. Paste expressions into the designer's expression editor without surrounding `@{...}` unless entering an inline expression within text. Action references must match the internal names in your own flow. Confirm them in Code view after renaming an action.

## Trigger fields

```text
triggerOutputs()?['body/id']
triggerOutputs()?['body/receivedDateTime']
triggerOutputs()?['body/from']
triggerOutputs()?['body/subject']
```

## Excel duplicate lookup

Filter Query as inline text:

```text
MessageId eq '@{triggerOutputs()?['body/id']}'
```

Top Count: `1`.

Condition's left value, operator `is greater than`, right value `0`:

```text
length(body('List_rows_present_in_a_table')?['value'])
```

This is a lookup of the same email ID, not a duplicate-document or business-request detector.

## Attachment loop

```text
coalesce(triggerOutputs()?['body/attachments'], json('[]'))
```

Get Attachment (V2), Attachment Id:

```text
item()?['id']
```

Create file, File Name:

```text
concat(guid(), '_', item()?['name'])
```

Create file, File Content:

```text
base64ToBinary(body('Get_Attachment_(V2)')?['contentBytes'])
```

Append to `FileNames`:

```text
concat(body('Create_file')?['Name'], decodeUriComponent('%0A'))
```

Append to `FileLinks`, replacing `<TENANT>` and `<ACCOUNT>` with your own approved document URL prefix:

```text
concat('https://<TENANT>-my.sharepoint.com/personal/<ACCOUNT>/Documents/RFQ%20Intake%20Demo/Attachments/', uriComponent(body('Create_file')?['Name']), decodeUriComponent('%0A'))
```

This builds an authenticated document URL. It does not grant access or create a sharing link. Verify the URL against the actual folder path in your account.

## Register fields

AttachmentCount:

```text
length(coalesce(triggerOutputs()?['body/attachments'], json('[]')))
```

FileNames and FileLinks:

```text
trim(variables('FileNames'))
trim(variables('FileLinks'))
```

Status:

```text
if(greater(length(coalesce(triggerOutputs()?['body/attachments'], json('[]'))), 0), 'Ready for review', 'Needs review - no attachments')
```

LoggedAt:

```text
utcNow()
```
