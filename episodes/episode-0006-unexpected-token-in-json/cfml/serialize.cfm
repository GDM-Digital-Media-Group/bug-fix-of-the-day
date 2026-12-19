<cfscript>
// What getUsers() sends back: serializeJSON of the data, nothing else.
writeOutput( serializeJSON( [ { "id": 1, "name": "Alice" } ] ) & chr(10) );
</cfscript>
