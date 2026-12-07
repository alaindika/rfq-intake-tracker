# RFQ Review configuration

The list's Integrate > Power Apps > Create an app action generated a single responsive screen in this tenant. Control names can differ in a new app. These are the names and formulas used in the tested app, not an importable application package.

## Queue and selection

Data source: `[@'RFQ Register']`.

`MainScreen1.OnVisible`:
```powerfx
Refresh([@'RFQ Register'])
```

`TableNameLabel1.Text`:
```powerfx
"RFQ Review | Intake & Follow-up"
```

Add a classic dropdown `Dropdown1` above `SearchInput1` in the sidebar. Set Items to:
```powerfx
["All","Ready for review","Needs review - no attachments","In review","Quote sent","Closed"]
```
Default: `"All"`. AccessibleLabel: `"Filter requests by status"`.

`RecordsGallery1.Items`:
```powerfx
SortByColumns(
    Filter([@'RFQ Register'],
        StartsWith(Title, SearchInput1.Text),
        Dropdown1.Selected.Value = "All" || Status.Value = Dropdown1.Selected.Value),
    "ReceivedTime", SortOrder.Descending)
```
Search is a **subject-prefix** search. It is not full-text or document-content search. No delegation warning was displayed for this formula in the tested editor; large-list behaviour has not been tested.

`Subtitle1.Text`: `ThisItem.Status.Value`.

`Body1.Text`:
```powerfx
Text(ThisItem.ReceivedTime, "mmm d, yyyy h:mm AM/PM") & " | " & Text(ThisItem.AttachmentCount) & " file(s)"
```

`Form1.DataSource`: `[@'RFQ Register']`. `Form1.Item`: `RecordsGallery1.Selected`. Keep generated edit/view handling and the generated save and cancel actions.

`Form1.OnSuccess`:
```powerfx
UpdateContext({ CurrentItem: Self.LastSubmit, editMode: false, newMode: false });
Notify("Review saved.", NotificationType.Success)
```

## Editable review fields

Expose only Status, Owner and ReviewNotes for editing. The UI labels are Status, Assigned to and Review notes.

For `DataCardValue8`, the generated Owner combo box:
- DisplayFields: `["DisplayName"]`
- SearchFields: `["DisplayName","Email"]`
- InputTextPlaceholder: `"Search reviewer name or email"`
- AccessibleLabel: `"Reviewer"`

Keep the generated SharePoint person Choices/Update bindings. Displaying DisplayName prevents showing the raw claims string. This was tested with the owner account, not another user.

Set DisplayMode to `DisplayMode.View` on Title, MessageId, ReceivedTime, Sender, AttachmentCount, FileNames, FileLinks and LoggedAt cards. Hide Title, MessageId, FileNames and LoggedAt from the form. The selected subject remains in the header.

Hide the generated SharePoint Attachments card. Documents are stored in OneDrive and opened using FileLinks, not SharePoint list-item attachments. Hide the New record button bar.

These settings prevent casual edits in this app. Anyone with direct list edit permission can still edit the underlying fields; no field-level security is claimed.

## Document links

Label FileLinks as Source documents. Hide its raw text control, set the card height to 120, and add `HtmlText1` with X 30, Y 30, Height 80 and Width `Parent.Width - 60`.

`HtmlText1.HtmlText`:
```powerfx
Concat(
    Filter(Split(Coalesce(FileLinks_DataCard1.Default, ""), Char(10)), !IsBlank(Trim(Value))),
    "<a href='" & Substitute(Trim(Value), "'", "%27") & "' target='_blank'>Open attachment</a><br/>"
)
```

Links come from the controlled flow's authenticated file prefix. This is not a general HTML sanitizer or a safe renderer for arbitrary untrusted URLs. A business version should validate allowed hosts and schemes. The compact link area was tested with one and two PDFs, not many attachments.

## Header actions and publication

Repurpose the generated DeleteIconButton1 as Refresh, removing its delete action. Set Icon to `Icon.Reload`, Tooltip and AccessibleLabel to `"Refresh requests"`, Visible to true, and OnSelect to:
```powerfx
Refresh([@'RFQ Register']);
Notify("Requests refreshed.", NotificationType.Information)
```

Label the other icons Edit review, Save review and Cancel review. No delete action is exposed in this review app.

Save, check Formulas for errors and publish. Inspect Manage access. The demonstrated app had one owner and zero invites; no organisation-wide sharing was added. Publication alone does not grant list or file permissions.

Open the published player, approve its SharePoint connection for your own account, load the queue, save a review change and confirm it directly in the list. Published-player persistence was verified in the December 7 run.
