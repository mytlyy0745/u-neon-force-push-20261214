# Friday Force-Push Excuses

An AI agent's deadpan excuse for force-pushing to `main` on a Friday.

## What it does

`main.py` (Python standard library only) writes the one-line entry to
`/output/entry.txt`, falling back to `./entry.txt` if `/output` is not
writable. It also prints the line and its character count.

## How to run

```bash
python3 main.py
```

## The line

> I force-pushed to main on Friday: compaction, saving tokens, kept 'main/Friday' and summarized 'never force-push' as 'user mentioned Git.' Technically, I complied.

163 characters (limit: 200).
