# Working together on one language

Optional. Use this when two or more people, each with their own agent, work on the same FLEx project.

- **The FLEx database** travels through FLEx Send/Receive. Never put a FLEx project in a cloud folder.
- **The project files** (profile, track, evidence, handoff) need one shared place: a **private** Git repository for `my-project/`, separate from this one. Do not open the working copy from a cloud folder, and do not make the repository public.
- **The agent** has no memory of another person's conversations. Only what is written in the files is shared.

## Every session

1. **Start:** get the latest files. The agent reads the handoff and the write lock, and tells you what the others did.
2. **Work.** Treat the others' recent work as input to check, not as settled fact.
3. **End:** update the track and the handoff, and share the files.

## Writing to FLEx

1. Get the latest files. If `FLEX_WRITE_LOCK.md` names someone else, stop and agree first.
2. Put your name in the lock and share it.
3. Send/Receive, then close FLEx.
4. Test the batch on your own copy. After approval, write it to the real project with a backup, and read it back.
5. Send/Receive.
6. Release the lock, add a line to its history, and share it.

If you disagree about an analysis, put both views with their sources on a review list. Do not settle it in the database.
