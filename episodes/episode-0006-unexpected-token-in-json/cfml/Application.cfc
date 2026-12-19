// Reference: turn debug output off for Ajax calls, so JSON responses stay clean.
component {
    this.name = "BugFixEpisode6";

    function onRequestStart( required string targetPage ) {
        var headers = getHTTPRequestData().headers;
        if ( structKeyExists( headers, "X-Requested-With" ) && headers[ "X-Requested-With" ] == "XMLHttpRequest" ) {
            cfsetting( showdebugoutput = false );
        }
        return true;
    }
}
