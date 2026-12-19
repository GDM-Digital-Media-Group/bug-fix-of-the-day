<cfscript>
// CFML arrays start at 1, so the last item is at arrayLen().
scores = [90, 75, 60];
nl = chr(10);

// 1. Loop over the array itself, no index math.
for (score in scores) {
    writeOutput(score & nl);
}

// 2. Need the position too?
for (i = 1; i <= arrayLen(scores); i++) {
    writeOutput(i & " " & scores[i] & nl);
}

// 3. Last item.
writeOutput(scores[arrayLen(scores)] & nl);

// 4. Guard an index before you read it.
if (arrayIsDefined(scores, 4)) {
    writeOutput(scores[4] & nl);
} else {
    writeOutput("no item 4" & nl);
}

// 5. Empty array: check before reading [1].
results = [];
first = arrayLen(results) ? results[1] : "none";
writeOutput(first & nl);
</cfscript>
