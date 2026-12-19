# Episode 6: SyntaxError: Unexpected token < in JSON? Here's the Real Fix

`Unexpected token '<'` means your code asked for JSON and the server sent HTML: an error
page, a login redirect, or debug output. The `<` is the start of an HTML tag.

| | File | What it shows |
|---|---|---|
| JavaScript | [javascript/broken.js](javascript/broken.js) | The error, reproduced against a tiny local server |
| JavaScript | [javascript/fixed.js](javascript/fixed.js) | Check `res.ok` and the content type before `res.json()` |
| CFML | [cfml/api.cfc](cfml/api.cfc) | `returnformat="json"`, `output="false"`, and `cfcontent reset` |
| CFML | [cfml/Application.cfc](cfml/Application.cfc) | Debug output off for Ajax calls |

The JavaScript files and `serialize.cfm` run in the repo's tests on every change. The `.cfc` files
are reference code for a running ColdFusion or Lucee server.

## Run it yourself

```
node javascript/fixed.js
```

## History lesson

Debug mode on a live server is worse than broken JSON. In 2021, Laravel apps with debug mode on
were hit by a remote code execution flaw in the Ignition error page (CVE-2021-3129). The SANS
Internet Storm Center logged attackers probing for it: https://isc.sans.edu/diary/27758

## Got an old ColdFusion app?

GDM Digital Media offers a free code health scan for ColdFusion and Lucee apps. You run one file
on a copy of your code, nothing is uploaded, and you get a plain report:
[gmediagroup.us/coldfusion-developer](https://gmediagroup.us/coldfusion-developer)
