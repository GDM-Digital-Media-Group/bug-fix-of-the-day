# Bug Fix of the Day: the code

Working code for every **Bug Fix of the Day** video. Each video fixes a common
error in a popular language (Python, JavaScript, Java, SQL...) and then shows
the same task in CFML (Lucee, BoxLang, Adobe ColdFusion).

Each episode has its own folder with the broken code, the fix, and the CFML
version. A test run checks every file on each change.

## Episodes

| # | Fix | Folder |
|---|---|---|
| 5 | List Index Out of Range? Here's the Real Fix | [episode-0005-list-index-out-of-range](episodes/episode-0005-list-index-out-of-range) |
| 6 | SyntaxError: Unexpected token < in JSON? Here's the Real Fix | [episode-0006-unexpected-token-in-json](episodes/episode-0006-unexpected-token-in-json) |

## Run the tests

```
python3 tools/run_tests.py          # everything
python3 tools/run_tests.py .py      # Python only
```

CFML files run with [CommandBox](https://www.ortussolutions.com/products/commandbox) (`box execute file.cfm`).

## Made by

[GDM Digital Media](https://gmediagroup.us). Need help with a ColdFusion or
Lucee app? Start with the free code health scan:
[gmediagroup.us/coldfusion-developer](https://gmediagroup.us/coldfusion-developer)
