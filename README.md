# Signs of AI writing (Claude skill)

A skill that teaches Claude to spot the habits of AI-generated text and to write without them. It combines two sources:

- [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), the field guide maintained by Wikipedia's WikiProject AI Cleanup
- [Claudisms](https://claudisms.ai), a banlist of the phrases and sentence patterns that give Claude's own writing away ("sit with", "load-bearing", "the whole game", "worth noting", em dashes)

With the skill installed, Claude can:

- review a piece of text and report which signs of AI generation it shows, how strong they are, and what to check next
- write and revise under a strict banlist of more than 90 rules: no em dashes, no emoji, no "not just X, it's Y", no "worth noting", no "the whole game", no borrowed metaphors like "load-bearing" or "the shape of"
- run a checker script that flags banned phrases and leftover chatbot artifacts such as `turn0search0` or `utm_source=chatgpt.com`, with line numbers and rule ids

The two jobs follow different standards. When reviewing someone else's text, the signs are clues, not proof: human writers share many of the same habits, and the skill tells Claude to say so. When Claude writes its own prose, the banlist is a set of hard rules.

## Install in Claude Code

### Easiest: let Claude Code do it

Start Claude Code and paste this request:

```
Install the skill from https://github.com/qzxcle/signs-of-ai-writing-skill as a personal skill: copy its signs-of-ai-writing folder into ~/.claude/skills/
```

### By hand, with git

1. Clone this repo:

   ```bash
   git clone https://github.com/qzxcle/signs-of-ai-writing-skill.git
   ```

2. Copy the skill folder into your personal skills folder.

   macOS or Linux:

   ```bash
   mkdir -p ~/.claude/skills
   cp -r signs-of-ai-writing-skill/signs-of-ai-writing ~/.claude/skills/
   ```

   Windows (PowerShell):

   ```powershell
   New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
   Copy-Item -Recurse "signs-of-ai-writing-skill\signs-of-ai-writing" "$HOME\.claude\skills\"
   ```

### By hand, without git

1. Click the green **Code** button on this page and choose **Download ZIP**.
2. Unzip it. You get a folder called `signs-of-ai-writing-skill-main`.
3. Copy the `signs-of-ai-writing` folder from inside it into your skills folder.

   macOS (assuming the download is in your Downloads folder):

   ```bash
   mkdir -p ~/.claude/skills
   cp -r ~/Downloads/signs-of-ai-writing-skill-main/signs-of-ai-writing ~/.claude/skills/
   ```

   Windows: paste `%USERPROFILE%\.claude\skills` into the File Explorer address bar (create the `skills` folder if it doesn't exist), then copy the `signs-of-ai-writing` folder there.

### Check that it worked

Start Claude Code and type `/`. You should see `signs-of-ai-writing` in the list.

To use the skill in one project only, put the folder in that project's `.claude/skills/` folder instead of your personal one.

## Install in the Claude app (web or desktop)

1. Click the green **Code** button on this page and choose **Download ZIP**.
2. Unzip it. Inside the `signs-of-ai-writing-skill-main` folder you will find a folder called `signs-of-ai-writing`.
3. Compress just that folder into its own ZIP file (on a Mac: right-click, Compress; on Windows: right-click, Send to, Compressed (zipped) folder).
4. In Claude, go to **Customize > Skills**, click **+**, then **Create skill > Upload a skill**, and choose the ZIP from step 3.

Skills need code execution to be turned on in your Claude settings.

## Use it

Ask in plain language and Claude uses the skill when the request fits:

- "Does this read like it was written by AI?" (then paste the text)
- "Check draft.md for AI tells and tell me what to fix."
- "Rewrite this paragraph so it's specific instead of generic."
- "Write the newsletter intro and run it through the banlist."
- "Check draft.md for Claudisms."

In Claude Code you can also call it directly with `/signs-of-ai-writing`.

### Run the checker yourself

The checker needs only Python 3:

```bash
python3 signs-of-ai-writing/scripts/check_tells.py draft.md
```

Each hit is printed with its line, column, severity and rule id:

```
draft.md:7:37: ban   coming-back-to: "keep coming back to"  Recurring-thought cleft. Ask the question or state the idea.
draft.md:9:1: ban   staccato-negation: "No shortcuts. No compromises. Just"  'No X. No Y. Just Z.' Write the claim plainly.
draft.md:14:40: ban   emoji: "🚀"  No emoji anywhere.
```

A `ban` hit is a form the banlist forbids outright. A `check` hit is a word that also has legitimate literal senses ("the whole team", "foster care"), so read it in context. Every rule id is explained in `signs-of-ai-writing/references/banlist.md`. The exit status is 1 when there are `ban` hits, so the script also works in a pre-commit hook or a CI job.

Options: `--skip-quoted` ignores text inside double quotes and blockquotes (for documents that discuss the phrases), `--ignore physics,shape` skips rules, `--bans-only` hides `check` hits, and `--list-rules` prints every rule.

The script matches literal phrases only. A clean run is not a pass: a banned construction with a new noun in the slot, an invented ranking or a closing line that restates the thesis still needs a human (or Claude) to read the draft.

## Update or remove

To update after a new version is published, get the latest files and replace the old folder.

macOS or Linux:

```bash
cd signs-of-ai-writing-skill
git pull
rm -rf ~/.claude/skills/signs-of-ai-writing
cp -r signs-of-ai-writing ~/.claude/skills/
```

Windows (PowerShell):

```powershell
cd signs-of-ai-writing-skill
git pull
Remove-Item -Recurse -Force "$HOME\.claude\skills\signs-of-ai-writing"
Copy-Item -Recurse "signs-of-ai-writing" "$HOME\.claude\skills\"
```

To remove it, delete the `signs-of-ai-writing` folder from `~/.claude/skills/`. In the Claude app, go to **Customize > Skills**, open the skill, and delete it from the **...** menu.

## What's in this repo

```
README.md                     this file
LICENSE                       CC BY-SA 4.0
signs-of-ai-writing/
├── SKILL.md                  the skill: catalog of signs, strict rules, workflows
├── references/
│   └── banlist.md            the full banlist, one entry per rule id
└── scripts/
    └── check_tells.py        checker for drafts (Python 3, standard library only)
```

The skill is Markdown instructions plus one Python script. It needs no other dependencies, API keys or accounts. SKILL.md also includes a short `grep` command and a small Python function (an ISBN checker) that Claude may run while reviewing text.

## Credits and license

The skill adapts [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) by WikiProject AI Cleanup and other Wikipedia contributors, published under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The text has been condensed, reworded and reorganized for use as a Claude skill, and the examples are original.

The banlist adapts [Claudisms: a living banlist of AI-writing tells](https://claudisms.ai), released into the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Its entries are regrouped, merged with the Wikipedia-derived rules and given rule ids for the checker.

This repository is licensed under CC BY-SA 4.0 as well. If you share a modified version, credit the sources and use the same license.

The skill reflects the Wikipedia page as of October 2026 and the Claudisms list as of December 2026. Both change often, so check the originals for newer patterns.

This is a community project. It is not affiliated with Wikipedia, the Wikimedia Foundation, Claudisms or Anthropic.
