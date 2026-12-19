// Reference: a remote CFC that always answers with clean JSON.
// returnformat="json" sends JSON instead of WDDX; output="false" stops stray whitespace.
component output="false" {

    remote function getUsers() returnformat="json" output="false" {
        return [ { "id": 1, "name": "Alice" } ];
    }

    // Full control: set the header, reset the buffer (drops debug output), send only JSON.
    remote function getUsersRaw() returnformat="plain" output="false" {
        cfheader( name = "Content-Type", value = "application/json" );
        cfcontent( type = "application/json", reset = true );
        return serializeJSON( [ { "id": 1, "name": "Alice" } ] );
    }
}
