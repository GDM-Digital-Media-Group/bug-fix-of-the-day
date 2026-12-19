# Episode 5: List Index Out of Range? Here's the Real Fix

`IndexError: list index out of range` means you asked a Python list for a
position it doesn't have. A list of 3 items has positions 0, 1 and 2.

| | File | What it shows |
|---|---|---|
| Python | [python/broken.py](python/broken.py) | The error, reproduced |
| Python | [python/fixed.py](python/fixed.py) | Loop over the list, `enumerate`, `[-1]`, the empty-list check |
| CFML | [cfml/fixed.cfm](cfml/fixed.cfm) | The same task in CFML, where arrays start at 1 |

Every file here runs in the repo's tests on each change, so the code you see
in the video is code that works.

## Run it yourself

```
python3 python/fixed.py
box execute cfml/fixed.cfm     # CommandBox, free: https://www.ortussolutions.com/products/commandbox
```

## Watch

- Full video: coming soon
- Short: coming soon

## Got an old ColdFusion app?

GDM Digital Media offers a free code health scan for ColdFusion and Lucee
apps. You run one file on a copy of your code, nothing is uploaded, and you get
a plain report: [gmediagroup.us/coldfusion-developer](https://gmediagroup.us/coldfusion-developer)
