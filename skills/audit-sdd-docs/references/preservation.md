# Keep records before document changes

Use this procedure when a document edit replaces previous decisions, results, or approval records.
For a small correction, keep an existing source record if it contains all the required text.
Make a copy only when the existing record cannot supply the required history.

## Before the edit

1. Identify the text that readers must be able to get after the edit.
   The list must include the affected decisions, results, conditions, and approval limits.
2. Find an existing source record with the same content.
   If that record is sufficient, keep its path and file hash.
3. If a new copy is necessary, select a new history path in the approved scope.
   If the destination exists, stop before the copy operation.
4. Copy the complete source file as bytes.
   Keep its source path, copy path, SHA-256, and byte count in a manifest.
5. Compare the copy with the source before the edit.
   Continue only when the bytes and recorded hash agree.

## Links and stored results

A file copy can keep the same text while its relative links point to different destinations.
For a copy with the same bytes, use a plain-text filename.
Record the initial path for relative references.
If the history file must use Markdown links, correct those links.
Keep a source copy with the same bytes in a different file.
Use the smaller sufficient method.

Keep existing test records, screenshots, diagrams, and experiment outputs unchanged.
Mark their tested scope in the applicable entry document.
Before you add a scope notice to a previous guide, make sure that readers can get its initial text.
A new notice does not make the previous guide proof of revised behavior.

## After the edit

1. Compare each saved copy with its recorded hash and byte count.
   If the values do not agree, stop edits to that record and examine the difference.
2. Check each new link and each affected link from a different document.
   Repair links before the cleanup is complete.
3. Record what changed and where readers can get the previous text.
   Keep document history in a different directory from the formal archive of a completed change.

The procedure is complete when readers can get all replaced records and each copy has a checked source identity.
