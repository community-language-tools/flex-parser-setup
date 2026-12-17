# Getting started

You do this once. No programming is needed, but you will copy a few commands into a window called PowerShell.

## 1. What you need

- Windows 10 or 11.
- [FieldWorks (FLEx)](https://software.sil.org/fieldworks/) with your language project. This process was tried with version 9.2.11.
- A paid Claude plan that includes Claude Code. The free plan does not.

## 2. Get this folder

On the GitHub page of this project, choose **Code > Download ZIP**. Unpack it in an ordinary folder on your computer, for example `Documents\flex-parser-setup`. Do not use a folder that is synchronised by a cloud service, and never put a FLEx project in one.

## 3. Open PowerShell

Press the Windows key, type `PowerShell` and press Enter. You see a window with a line that starts with `PS`. Copy each command below, paste it with a right-click, and press Enter.

## 4. Install Claude Code

```powershell
irm https://claude.ai/install.ps1 | iex
```

This is the AI agent. Close PowerShell, open it again, and check:

```powershell
claude --version
```

You should see a version number. If not, see the [official installation page](https://code.claude.com/docs/en/setup). If you prefer a program with buttons, use the Claude desktop app instead; that page has the link.

## 5. Install the connection to FLEx

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Log off and on again, so that Windows finds the new program. Open PowerShell and run:

```powershell
uvx --version
uvx flextools-mcp@2.15.0
```

The second command downloads the connection. When it waits and nothing more happens, press `Ctrl+C`. Then tell Claude Code about it:

```powershell
claude mcp add flextoolsmcp --scope user -- uvx flextools-mcp@2.15.0
claude mcp list
```

The list should show `flextoolsmcp` as connected. The number 2.15.0 is the version this process was tried with.

## 6. Make a test copy of your FLEx project

The work is done on a copy, so your real project stays as it is.

1. In FLEx: **File > Project Management > Back up this project**.
2. Then **File > Project Management > Restore a project**. Choose that backup and give it a **new name**, for example `MyLanguage PARSER TEST`.

A restored copy under a new name is not connected to Send/Receive. Check this before you go on: Send/Receive in the copy must not offer your real repository.

Close FLEx while the agent works with the copy. FLEx and the agent cannot always use the same project at the same time.

## 7. Start

In PowerShell, go to the folder from step 2 and start the agent:

```powershell
cd "$HOME\Documents\flex-parser-setup"
claude
```

The first time, you log in through your browser. Then type:

```text
Read AGENTS.md. I want to set up the FLEx parser for my language. Help me start.
```

You may write in your own language.

## Working with an agent: five tips

- **It asks before it acts.** Read what it wants to do. If you do not understand it, say no and ask for an explanation.
- **It can be wrong, and sound certain.** Ask "where does it say that?" You should get a page or an example sentence.
- **You can stop it** at any moment with the `Esc` key.
- **It does not remember old conversations.** That is why it writes everything down in `my-project/`. End each session with: "Update the track and the handoff."
- **Short sessions work best.** One step or one pattern at a time.

## Your data and privacy

Everything the agent reads is sent to the company that runs the AI model: texts, word lists and parts of your FLEx project. Check that the language community, the authors and your organisation allow this. Leave out recordings, personal stories and names that may not be shared.

## Problems

| What you see | What to do |
|---|---|
| `claude` or `uvx` is not recognised | Close PowerShell and open it again. For `uvx`, log off and on |
| `flextoolsmcp` is not connected | Run `uvx flextools-mcp@2.15.0` once by itself and read the message |
| The agent has no `flextools` tools | Close Claude Code completely and start it again |
| "Project is locked" or it cannot be opened | Close FLEx and try again |
| A certificate error during a download | Often caused by an office network. Ask your IT support, or try another network |
