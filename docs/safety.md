# Safety

A FLEx project often holds years of work. These rules protect it. The agent follows them, and you may hold the agent to them.

## Before anything is changed

1. **A test copy and a backup. Both.** The copy has its own name and no Send/Receive connection. Check that the backup can be restored.
2. **One writer at a time.** Close FLEx. Make sure that no other person, agent or tool writes to the same project.
3. **A concrete batch.** A list of what will be created, changed, skipped or left as a conflict, with the source of each item.
4. **A preview that writes nothing.** The script calculates the changes with writing switched off.
5. **Your approval** for this project and this batch. Approval for one batch does not cover the next.

## After a change

1. **Read back** every changed object and compare it with the plan.
2. **Test again** with the same words as before, including words that already worked.
3. **Record** the batch, the date, who approved it, the result and what failed.

## From the copy to the real project

Only when the result on the copy is good, and you decide it: Send/Receive, close FLEx, make a backup, run the same approved batch, read back, test the same words, Send/Receive again.

## What easily goes wrong

| Risk | What to do |
|---|---|
| **Filing parser results** removes unapproved analyses that no text uses | Never file without a preview and explicit confirmation |
| **Changing the text itself** (for example another apostrophe) creates new word forms without analysis | Decide first. One edit at a time, from the end of the paragraph to the start; then compare segments, translations and notes with the backup |
| **Merging entries that look the same** | The same form can be a different word. Compare sense, category and use in texts |
| **Approving everything that parses** | An analysis is a candidate. Choosing is a linguist's work |
| **Editing the `.fwdata` file** | Do not |
| **A script that continues after an error** | Stop at the first validation error, and check that nothing was written |
