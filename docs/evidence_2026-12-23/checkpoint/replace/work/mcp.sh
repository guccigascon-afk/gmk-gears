# mcp.sh URL TOOL JSON : one streamable-HTTP MCP call (generic client name)
U=$1; H=(-H 'content-type: application/json' -H 'accept: application/json, text/event-stream')
S=$(curl -sS -m 30 -D - -o /dev/null "${H[@]}" $U -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"client","version":"1"}}}' | tr -d '\r' | awk 'tolower($1)=="mcp-session-id:"{print $2}')
[ -n "$S" ] && H+=(-H "mcp-session-id: $S"); H+=(-H 'mcp-protocol-version: 2025-06-18')
if [ "$2" = list ]; then B='{"jsonrpc":"2.0","id":2,"method":"tools/list"}'; else B=$(jq -nc --arg n $2 --argjson a "$3" '{jsonrpc:"2.0",id:2,method:"tools/call",params:{name:$n,arguments:$a}}'); fi
curl -sS -m 60 "${H[@]}" $U -d "$B" | sed 's/^data: //' | grep '^{'
