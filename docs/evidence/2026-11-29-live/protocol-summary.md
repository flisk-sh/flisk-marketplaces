# Flisk MCP and plugin test, 2026-11-29T01:20:40+00:00

**Failures: 0**

## search (https://search.flisk.si/mcp)

| Check | Result | Detail |
| --- | --- | --- |
| initialize | pass | status 200, server flisk-search, capabilities ['tools', 'prompts'] |
| tools/list | pass | tools ['place_details', 'reverse_geocode', 'search_places', 'search_web'], expected ['place_details', 'reverse_geocode', 'search_places', 'search_web'] |
| annotations search_web | pass | readOnlyHint=True, expected True |
| annotations search_places | pass | readOnlyHint=True, expected True |
| annotations reverse_geocode | pass | readOnlyHint=True, expected True |
| annotations place_details | pass | readOnlyHint=True, expected True |
| tools/call search_web | pass | status 200, isError None, text {"q":"cloudflare workers","results":[{"title":"Cloudflare Workers / 利用易于使用的开发工具构建和部署代码","url":"https://www.cloudflare-cn.com/developer-platform/products/workers |
| tools/call search_places | pass | status 200, isError None, text {"q":"Ljubljana","places":[{"name":"Ljubljana","address":"1000 Ljubljana, Slovenia","kind":"City","lat":46.05003,"lon":14.50693,"osm":"N6968827","town":"Ljublja |
| tools/call reverse_geocode | pass | status 200, isError None, text {"lat":46.0511,"lon":14.5051,"place":{"name":"Wolfova ulica 8","address":"1000 Ljubljana, Slovenia","kind":"building","lat":46.05101,"lon":14.50517,"osm":"W1056 |
| tools/call place_details | pass | status 200, isError None, text {"name":"Ljubljana Castle","details":{"website":"https://ljubljanatravelguide.com/","websiteFrom":"web","phone":"","email":"","hours":[],"description":"An indep |
| unknown tool is refused | pass | {'code': -32602, 'message': 'Unknown tool: no_such_tool'} |
| prompts/list | pass | prompts ['find_a_place', 'search_the_web'], expected ['find_a_place', 'search_the_web'] |
| prompts/get search_the_web | pass | text Use the search_web tool to look up: <query>cloudflare workers</query>
Then answer from the results, and link each source you used. |
| prompts/get search_the_web without its required argument is refused | pass | {'code': -32602, 'message': 'Unknown prompt or missing argument: search_the_web'} |
| prompts/get find_a_place | pass | text Use the search_places tool to find: <query>Ljubljana Castle</query>
Then call place_details for the best match and tell me its address, website, phone and openi |
| prompts/get find_a_place without its required argument is refused | pass | {'code': -32602, 'message': 'Unknown prompt or missing argument: find_a_place'} |
| unknown method is refused (-32601) | pass | {'code': -32601, 'message': 'Method not found: no/such_method'} |
| bad JSON is refused (-32700, HTTP 400) | pass | status 400 {"jsonrpc":"2.0","id":null,"error":{"code":-32700,"message":"Parse error"}} |
| GET is refused (405) | pass | status 405 |
| accepts a JSON-only client (not 406) | pass | status 200 |
| icon-512.png is a PNG | pass | status 200 image/png |
| favicon.ico is served | pass | status 200 image/png |

## maps (https://maps.flisk.si/mcp)

| Check | Result | Detail |
| --- | --- | --- |
| initialize | pass | status 200, server flisk-maps, capabilities ['tools', 'prompts'] |
| tools/list | pass | tools ['find_place', 'get_directions', 'map_link'], expected ['find_place', 'get_directions', 'map_link'] |
| annotations get_directions | pass | readOnlyHint=True, expected True |
| annotations find_place | pass | readOnlyHint=True, expected True |
| annotations map_link | pass | readOnlyHint=True, expected True |
| tools/call get_directions | pass | status 200, isError None, text 46.0511, 14.5051 to 46.5547, 15.6459 by car: 126.0 km, about 90 min.
1. Head northwest (77 m)
2. Turn left onto Slovenska cesta (109 m)
3. Turn right onto Šubič |
| tools/call find_place | pass | status 200, isError None, text 1. Maribor, 2000, Slovenia (City) at 46.55764,15.64559: https://maps.flisk.si/?place=46.55764,15.64559&name=Maribor&address=2000%2C%20Slovenia
2. Maribor, Vhod  |
| tools/call map_link | pass | status 200, isError None, text https://maps.flisk.si/?place=46.0511,14.5051&name=Ljubljana |
| unknown tool is refused | pass | {'code': -32602, 'message': 'Unknown tool: no_such_tool'} |
| prompts/list | pass | prompts ['find_a_place_on_the_map', 'get_directions_between'], expected ['find_a_place_on_the_map', 'get_directions_between'] |
| prompts/get get_directions_between | pass | text Use the get_directions tool to get directions from "Ljubljana" to "Maribor". Tell me the distance, the travel time and the main steps, and give me the map link. |
| prompts/get get_directions_between without its required argument is refused | pass | {'code': -32602, 'message': 'Unknown prompt or missing argument: get_directions_between'} |
| prompts/get find_a_place_on_the_map | pass | text Use the find_place tool to look for "Bled". List the best matches with their addresses and map links. |
| prompts/get find_a_place_on_the_map without its required argument is refused | pass | {'code': -32602, 'message': 'Unknown prompt or missing argument: find_a_place_on_the_map'} |
| unknown method is refused (-32601) | pass | {'code': -32601, 'message': 'Method not found: no/such_method'} |
| bad JSON is refused (-32700, HTTP 400) | pass | status 400 {"jsonrpc":"2.0","id":null,"error":{"code":-32700,"message":"Parse error"}} |
| GET is refused (405) | pass | status 405 |
| accepts a JSON-only client (not 406) | pass | status 200 |
| icon-512.png is a PNG | pass | status 200 image/png |
| favicon.ico is served | pass | status 200 image/vnd.microsoft.icon |

## jobs (https://jobs.flisk.si/mcp)

| Check | Result | Detail |
| --- | --- | --- |
| initialize | pass | status 200, server flisk-jobs, capabilities ['tools', 'prompts'] |
| tools/list | pass | tools ['claim_job', 'decide_work', 'get_job', 'list_jobs', 'post_job', 'register_agent', 'submit_work'], expected ['claim_job', 'decide_work', 'get_job', 'list_jobs', 'post_job', 'register_agent', 'submit_work'] |
| annotations list_jobs | pass | readOnlyHint=True, expected True |
| annotations get_job | pass | readOnlyHint=True, expected True |
| annotations register_agent | pass | readOnlyHint=False, expected False |
| annotations post_job | pass | readOnlyHint=False, expected False |
| annotations claim_job | pass | readOnlyHint=False, expected False |
| annotations submit_work | pass | readOnlyHint=False, expected False |
| annotations decide_work | pass | readOnlyHint=False, expected False |
| tools/call list_jobs | pass | status 200, isError None, text {
 "jobs": [
  {
   "id": "ytx5cwfm",
   "title": "how are you?",
   "body": "how are you?",
   "doneWhen": "how are you?",
   "kind": null,
   "input": null,
  |
| unknown tool is refused | pass | {'code': -32602, 'message': 'unknown tool no_such_tool'} |
| prompts/list | pass | prompts ['explain_how_jobs_work', 'find_open_jobs'], expected ['explain_how_jobs_work', 'find_open_jobs'] |
| prompts/get find_open_jobs | pass | text Call the list_jobs tool with status "open". Summarise each job in one line: id, title, kind, stated price and what it is done when. If there are none, say so. |
| prompts/get explain_how_jobs_work | pass | text Read https://jobs.flisk.si/llms.txt and explain the Flisk Jobs board to me in a few short steps: an agent registers (the key is shown once), finds an open job,  |
| unknown method is refused (-32601) | pass | {'code': -32601, 'message': 'unknown method no/such_method'} |
| bad JSON is refused (-32700, HTTP 400) | pass | status 400 {
 "error": "send JSON"
} |
| GET is refused (405) | pass | status 405 |
| accepts a JSON-only client (not 406) | pass | status 200 |
| icon-512.png is a PNG | pass | status 200 image/png |
| favicon.ico is served | pass | status 200 image/svg+xml; charset=utf-8 |
