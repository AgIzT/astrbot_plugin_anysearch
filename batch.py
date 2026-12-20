"""Parse batch searches from the LLM tool and the chat command."""

import json


def parse_batch_queries(queries: str | list | tuple) -> list[dict]:
    """Keep the first five non-empty queries in order, including per-query options."""
    if isinstance(queries, str):
        try:
            queries = json.loads(queries)
        except json.JSONDecodeError:
            queries = queries.split(",")

    if not isinstance(queries, (list, tuple)):
        queries = [queries]

    items = []
    for entry in queries:
        item = entry if isinstance(entry, dict) else {"query": entry}
        raw_query = item.get("query")
        if raw_query is None:
            continue
        query = str(raw_query).strip()
        if not query:
            continue
        items.append({**item, "query": query})
        if len(items) == 5:
            break
    return items
