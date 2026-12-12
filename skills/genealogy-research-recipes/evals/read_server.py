"""Evaluation-only stdio MCP server: read complete recipes or a judgment section."""

import json
from pathlib import Path
import re
import sys

TOOL = {
    "name": "read_file",
    "description": "Read references/<topic>.md, recipes/<id>.md or sources/<id>.md for a recipe already opened in this session. For a long file continue with the returned offset. For judgment rules you may name a section.",
    "inputSchema": {
        "type": "object", "additionalProperties": False, "required": ["path"],
        "properties": {"path": {"type": "string"}, "section": {"type": "string"},
                       "offset": {"type": "integer", "minimum": 1}},
    },
    "annotations": {"readOnlyHint": True, "openWorldHint": False},
}


def allowed_file(root, path, opened=()):
    """Map a path relative to the skill to a single regular, catalogued file."""
    candidate = Path(path)
    if len(candidate.parts) == 1:
        candidate = Path("recipes") / candidate
    if len(candidate.parts) != 2 or not re.fullmatch(r"[a-z0-9-]+\.md", candidate.name):
        return None
    if candidate.parts[0] == "references":
        control = root.parent / "SKILL.md"
        if not control.is_file() or not re.search(
            r"(?m)^- \[[^]]+\]\(" + re.escape(candidate.as_posix()) + r"\)", control.read_text(encoding="utf-8")
        ):
            return None
    elif candidate.parts[0] == "sources":
        if candidate.name not in opened:
            return None
    elif candidate.parts[0] != "recipes":
        return None
    target = root.parent / candidate
    if target.parent.is_symlink() or target.is_symlink() or not target.is_file():
        return None
    return target


def read_recipe(root, path, section=None, offset=1, *, byte_limit=None, opened=()):
    destination = allowed_file(root, path, opened)
    if destination is None:
        raise ValueError("Only existing Markdown recipes, their paired sources and linked topics may be read")
    if type(offset) is not int or offset < 1:
        raise ValueError("Expected a positive line number")
    lines = destination.read_text(encoding="utf-8").splitlines()
    start, end = 0, len(lines)
    if section:
        matches = [(i, len(match[1])) for i, line in enumerate(lines)
                   if (match := re.match(r"^(#{1,6}) +(.+?)\s*$", line))
                   and match[2].casefold() == section.lstrip("# ").casefold()]
        if len(matches) != 1:
            raise ValueError("Section heading must match exactly once")
        start, level = matches[0]
        for index in range(start + 1, len(lines)):
            match = re.match(r"^(#{1,6}) +", lines[index])
            if match and len(match[1]) <= level:
                end = index
                break
    page = []
    size = 0
    for index in range(max(start, offset - 1), end):
        line = f"{index+1}\t{lines[index]}"
        size += len(line.encode("utf-8")) + 1
        if byte_limit and size > byte_limit:
            if not page:
                raise ValueError("Line too long for the reader")
            page.append(f"Continue with offset {index + 1}")
            break
        page.append(line)
    if not page:
        raise ValueError("No lines at this offset")
    return "\n".join(page)


def dispatch(message, root, opened=None):
    method, params = message.get("method"), message.get("params", {})
    if method == "initialize":
        return {"protocolVersion": params.get("protocolVersion", "2024-11-05"),
                "capabilities": {"tools": {}}, "serverInfo": {"name": "recipe-evals", "version": "1.0.0"}}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [TOOL]}
    if method == "tools/call":
        try:
            if params.get("name") != "read_file":
                raise ValueError("Unknown tool")
            if opened is None:
                opened = set()
            args = params["arguments"]
            content = read_recipe(root, opened=opened, byte_limit=40000, **args)
            path = Path(args["path"])
            if len(path.parts) == 1 or path.parts[0] == "recipes":
                opened.add(path.name)
            return {"content": [{"type": "text", "text": content}], "isError": False}
        except (OSError, TypeError, KeyError, ValueError) as error:
            return {"content": [{"type": "text", "text": str(error)}], "isError": True}
    raise ValueError("Unsupported method")


def main():
    root = Path(sys.argv[1])
    opened = set()
    for line in sys.stdin:
        request = {}
        try:
            request = json.loads(line)
            if "id" not in request:
                continue  # notifications never receive replies
            result = dispatch(request, root, opened)
            response = {"jsonrpc": "2.0", "id": request["id"], "result": result}
        except (ValueError, KeyError, TypeError) as error:
            response = {"jsonrpc": "2.0", "id": request.get("id"),
                        "error": {"code": -32601, "message": str(error)}}
        print(json.dumps(response, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
