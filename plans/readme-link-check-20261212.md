# README reference check — 2026-12-12

Task D-12b checked the current checkout's README. README SHA-256 was `2a4f0214de68456233921afee9d250e014ca7467b8bd6c123dc7caccb53cb977`. References were extracted from Markdown links, prose, inline code, shell commands, JSON and Python examples. Local existence checks used the repository root as the base. External URLs and reader-specific paths were inventoried using local inspection. Remote availability and service responses remain unverified.

## Result and fixes

No broken or renamed repository references were found. `CLAUDE_INTEGRATION.md` is absent, consistent with its reported deletion on 2026-12-12. README contains zero occurrences of that filename. Its Claude Desktop instructions are inline under the heading at README line 37. No README fix is required for that deletion.

## File and directory inventory

| README line(s) | Reference | Existence result | Fix |
|---|---|---|---|
| 31, 34, 234, 248, 249 | `.` and extras forms `.[search]`, `.[benchmark]`, `.[llm]`, `.[anthropic]` | Repository directory and `pyproject.toml` exist. The bracket suffix selects installation extras. | None for path existence. |
| 39 | `~/Library/Application Support/Claude/claude_desktop_config.json` | Reader-specific Claude Desktop configuration destination. Its existence depends on the reader's machine. | None. |
| 45 | `/path/to/venv/bin/python` | Placeholder for the reader's virtual-environment executable. | Substitute the actual environment's Python path when using the example. |
| 110 | `.env` | File exists. Contents were not read. | None. |
| 151 | `benchmarks/analysis/` | Directory exists. | None. |
| 267 | `~/memdio` | Example runtime storage directory; existence depends on the reader's home directory and runtime setup. | None. |
| 340 | `/data/memdio/users/` | Example deployment storage directory; existence depends on deployment setup. | None. |
| 341 | `alice/index.db` | Example database beneath `/data/memdio/users/`; existence depends on runtime data. | None. |
| 342 | `bob/index.db` | Example database beneath `/data/memdio/users/`; existence depends on runtime data. | None. |

`MEMDIO_KEYS_FILE` at line 110 names an environment variable without specifying a literal path. The provider/model identifiers at lines 173, 236 and 256 and the product name `llama.cpp` at lines 247 and 268 provide additional slash/dot-bearing text. They require no repository file-existence fix.

## Module references in executable examples

| README line(s) | Module reference | Resolved repository entry | Result |
|---|---|---|---|
| 46 | `python -m memdio.mcp` | `memdio/mcp/__main__.py` | Exists. |
| 236 | `python -m benchmarks.longmemeval.run` | `benchmarks/longmemeval/run.py` | Exists. |
| 245, 265 | `memdio.core.llm` | `memdio/core/llm.py` | Exists. |
| 264 | `memdio.core.storage` | `memdio/core/storage.py` | Exists. |

These checks establish file existence. Runtime behavior and benchmark execution were outside this reference check.

## Link and URL inventory

README has one Markdown hyperlink and four additional literal URL occurrences. It has no relative Markdown file links, image links, reference-style links, or internal heading links.

| README line | Destination | Result and fix |
|---|---|---|
| 99 | `http://localhost:8000/memories` | REST example endpoint. Availability depends on a running local service. No file-link fix identified. |
| 104 | `http://localhost:8000/memories?query=meeting` | REST query example. Availability depends on a running local service. No file-link fix identified. |
| 127 | LongMemEval GitHub repository, owner `xiaowu0162`, repository `LongMemEval` | External Markdown link. Exact URL appears at README line 127. Remote availability unverified under the task's remote-access restriction. |
| 257 | `http://localhost:11434/v1` | Ollama endpoint example. Availability depends on local provider setup. No file-link fix identified. |
| 258 | `http://localhost:8080/v1` | llama.cpp endpoint example. Availability depends on local provider setup. No file-link fix identified. |

Only this report was written for D-12b. No benchmarks or runtime examples were executed. Memdio memory search succeeded.
