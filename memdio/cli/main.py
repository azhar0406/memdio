import os
import sys
import typer
from typing import Optional

# Storages opened by this CLI process, in creation order. The fast-exit
# wrapper closes every one of them (SQLite connection included) before
# calling os._exit so WAL pages are checkpointed and locks released.
_ACTIVE_STORAGES = []


def _get_storage():
    from memdio.core.storage import StorageManager
    storage = StorageManager()
    _ACTIVE_STORAGES.append(storage)
    return storage


def _close_active_storages():
    storages = list(_ACTIVE_STORAGES)
    _ACTIVE_STORAGES.clear()
    for storage in reversed(storages):
        close = getattr(storage, "close", None)
        if close is not None:
            try:
                close()
            except Exception:
                pass


def _flush_streams():
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.flush()
        except Exception:
            pass


def _fast_exit(code=0):
    """Close SQLite connections, flush stdio, then exit without teardown."""
    _close_active_storages()
    _flush_streams()
    os._exit(code)


# Set to False by long-running server commands (mcp, serve) whose SQLite
# connections are owned by other modules; they keep normal interpreter
# teardown instead of the fast os._exit path.
_FAST_EXIT_ENABLED = True


def _disable_fast_exit():
    global _FAST_EXIT_ENABLED
    _FAST_EXIT_ENABLED = False


def _is_standalone_invocation(args, kwargs):
    """Return whether click/typer was called in standalone (process-exit) mode."""
    if "standalone_mode" in kwargs:
        return bool(kwargs["standalone_mode"])
    # click BaseCommand.main(args, prog_name, complete_var, standalone_mode, ...)
    if len(args) >= 4:
        return bool(args[3])
    return True


class _FastExitTyper(typer.Typer):
    """Typer app that uses fast exit only for real standalone CLI invocations.

    - ``standalone_mode=False`` callers (programmatic embedding, tests) get the
      normal Typer return/exception contract: no os._exit, no forced cleanup,
      the return value / handled exit code is returned to the caller.
    - ``mcp`` and ``serve`` disable fast exit (their SQLite connections are
      owned by mcp/server.py and api/server.py), so they exit through normal
      interpreter teardown.
    - All other standalone console invocations (``memdio``, ``python -m
      memdio.cli.main``, ``app()``) close SQLite, flush streams and os._exit.
    - CliRunner/in-process tests call ``app.main(...)`` directly, bypassing
      ``__call__``, so they keep normal return/exception semantics.
    """

    def __call__(self, *args, **kwargs):
        global _FAST_EXIT_ENABLED
        _FAST_EXIT_ENABLED = True
        if not _is_standalone_invocation(args, kwargs):
            return super().__call__(*args, **kwargs)
        try:
            result = super().__call__(*args, **kwargs)
        except SystemExit as exc:
            if not _FAST_EXIT_ENABLED:
                raise
            code = exc.code
            if code is None:
                code = 0
            elif not isinstance(code, int):
                try:
                    print(code, file=sys.stderr)
                except Exception:
                    pass
                code = 1
            _fast_exit(code)
        except BaseException:
            # Unexpected error / KeyboardInterrupt: clean up, flush, and let
            # the interpreter report/exit as it did before.
            _close_active_storages()
            _flush_streams()
            raise
        if not _FAST_EXIT_ENABLED:
            return result
        if isinstance(result, int):
            _fast_exit(result)
        _fast_exit(0)


app = _FastExitTyper()


@app.command()
def encode(
    text: str = typer.Argument(..., help="Text to encode to audio memory"),
    tags: Optional[str] = typer.Option(None, "-t", "--tags", help="Tags for the memory"),
):
    """Encode text to audio memory"""
    try:
        mem_id = _get_storage().store(text, tags)
        typer.echo(f"Memory stored with ID: {mem_id}")
    except Exception as e:
        typer.echo(f"Error encoding memory: {e}")
        raise typer.Exit(code=1)


@app.command()
def decode(
    mem_id: str = typer.Argument(..., help="Memory ID to decode"),
):
    """Decode audio memory to text"""
    try:
        content = _get_storage().retrieve(mem_id)
        typer.echo(f"Content: {content}")
    except KeyError:
        typer.echo(f"Memory {mem_id} not found")
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Error decoding memory: {e}")
        raise typer.Exit(code=1)


@app.command()
def search(
    query: str = typer.Argument(..., help="Search query"),
):
    """Search memories"""
    try:
        results = _get_storage().search(query)
        if not results:
            typer.echo("No memories found")
            return

        typer.echo(f"Found {len(results)} memory(s):")
        for result in results:
            typer.echo(f"  {result['id']}: {result['content'][:50]}...")
    except Exception as e:
        typer.echo(f"Error searching memories: {e}")
        raise typer.Exit(code=1)


@app.command()
def recall(
    query: str = typer.Argument(..., help="Recall query"),
    top_k: int = typer.Option(10, "-k", "--top-k", help="Number of results"),
    no_route: bool = typer.Option(False, "--no-route", help="Disable query routing"),
):
    """Recall memories using routed hybrid search"""
    try:
        results = _get_storage().recall(query, top_k=top_k, route=not no_route)
        if not results:
            typer.echo("No memories found")
            return

        typer.echo(f"Found {len(results)} memory(s):")
        for result in results:
            typer.echo(f"  {result['id']}: {result['content'][:60]}...")
    except Exception as e:
        typer.echo(f"Error recalling memories: {e}")
        raise typer.Exit(code=1)


@app.command()
def remember(
    text: str = typer.Argument(..., help="Text to store as a memory"),
    tags: Optional[str] = typer.Option(None, "-t", "--tags", help="Tags for the memory"),
    no_extract: bool = typer.Option(False, "--no-extract", help="Skip fact extraction"),
    date: Optional[str] = typer.Option(None, "--date", help="Document date for extraction"),
):
    """Store a memory with optional fact extraction"""
    try:
        llm = None
        extraction_skipped = False
        if not no_extract:
            from memdio.core.llm import default_llm

            llm = default_llm()
            extraction_skipped = llm is None

        mem_id = _get_storage().remember(text, llm=llm, tags=tags, document_date=date)
        typer.echo(f"Memory stored with ID: {mem_id}")
        if llm is not None:
            typer.echo("Fact extraction ran")
        elif extraction_skipped:
            typer.echo("Fact extraction skipped: no LLM configured")
    except Exception as e:
        typer.echo(f"Error remembering memory: {e}")
        raise typer.Exit(code=1)


@app.command(name="tag-search")
def tag_search(
    tag: str = typer.Argument(..., help="Tag to search for"),
):
    """Search memories by tag"""
    try:
        results = _get_storage().search_by_tag(tag)
        if not results:
            typer.echo(f"No memories with tag '{tag}'")
            return
        typer.echo(f"Found {len(results)} memory(s) with tag '{tag}':")
        for r in results:
            typer.echo(f"  {r['id']}: {r['content'][:50]}... [tags: {r.get('tags', '')}]")
    except Exception as e:
        typer.echo(f"Error: {e}")
        raise typer.Exit(code=1)


@app.command(name="list")
def list_memories():
    """List all memories"""
    try:
        results = _get_storage().list_all()
        if not results:
            typer.echo("No memories found")
            return

        typer.echo(f"Found {len(results)} memory(s):")
        for result in results:
            typer.echo(f"  {result['id']}: {result['content'][:50]}...")
    except Exception as e:
        typer.echo(f"Error listing memories: {e}")
        raise typer.Exit(code=1)


@app.command()
def delete(
    mem_id: str = typer.Argument(..., help="Memory ID to delete"),
):
    """Delete a memory"""
    try:
        deleted = _get_storage().delete(mem_id)
        if not deleted:
            raise KeyError(mem_id)
        typer.echo(f"Memory {mem_id} deleted")
    except KeyError:
        typer.echo(f"Memory {mem_id} not found")
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Error deleting memory: {e}")
        raise typer.Exit(code=1)


@app.command()
def info(
    mem_id: str = typer.Argument(..., help="Memory ID to inspect"),
):
    """Show metadata for a memory"""
    try:
        data = _get_storage().get_info(mem_id)
        for key, value in data.items():
            typer.echo(f"  {key}: {value}")
    except KeyError:
        typer.echo(f"Memory {mem_id} not found")
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Error: {e}")
        raise typer.Exit(code=1)


@app.command()
def stats():
    """Show storage statistics"""
    try:
        data = _get_storage().stats()
        for key, value in data.items():
            typer.echo(f"  {key}: {value}")
    except Exception as e:
        typer.echo(f"Error: {e}")
        raise typer.Exit(code=1)


@app.command(name="export-flac")
def export_flac(
    mem_id: str = typer.Argument(..., help="Memory ID to export"),
    output: Optional[str] = typer.Option(None, "-o", "--output", help="Output file path"),
):
    """Export a memory as a FLAC file (lossless compressed)"""
    try:
        path = _get_storage().export_flac(mem_id, output)
        typer.echo(f"Exported to: {path}")
    except KeyError:
        typer.echo(f"Memory {mem_id} not found")
        raise typer.Exit(code=1)


@app.command(name="export-wav")
def export_wav(
    mem_id: str = typer.Argument(..., help="Memory ID to export"),
    output: Optional[str] = typer.Option(None, "-o", "--output", help="Output file path"),
):
    """Export a memory as a WAV file (lossless uncompressed)"""
    try:
        path = _get_storage().export_wav(mem_id, output)
        typer.echo(f"Exported to: {path}")
    except KeyError:
        typer.echo(f"Memory {mem_id} not found")
        raise typer.Exit(code=1)


@app.command(name="semantic-search")
def semantic_search(
    query: str = typer.Argument(..., help="Semantic search query"),
    top_k: int = typer.Option(5, "-k", "--top-k", help="Number of results"),
):
    """Search memories by semantic similarity"""
    try:
        results = _get_storage().semantic_search(query, top_k=top_k)
        if not results:
            typer.echo("No memories found")
            return
        typer.echo(f"Found {len(results)} result(s):")
        for r in results:
            typer.echo(f"  [{r['score']:.3f}] {r['id']}: {r['content'][:50]}...")
    except RuntimeError as e:
        typer.echo(f"Error: {e}")
        raise typer.Exit(code=1)
    except Exception as e:
        typer.echo(f"Error: {e}")
        raise typer.Exit(code=1)


@app.command()
def mcp():
    """Start MCP server for Claude Desktop (stdio transport)"""
    # Server-owned SQLite connection (memdio.mcp.server) is not tracked by
    # _ACTIVE_STORAGES: keep normal interpreter teardown for this command.
    _disable_fast_exit()
    import asyncio
    import sys
    from memdio.mcp.server import run_mcp_server
    # No stdout output — MCP uses stdio for JSON protocol
    print("Starting MCP server (stdio transport)...", file=sys.stderr)
    asyncio.run(run_mcp_server())


@app.command()
def serve(
    host: str = typer.Option("0.0.0.0", help="Host to bind"),
    port: int = typer.Option(8000, help="Port to bind"),
):
    """Start REST API server (single-instance protected)

    Only one memdio API server may run at a time. If another instance already
    holds the single-instance lock this command prints a clear message and
    exits cleanly instead of opening the database a second time (the direct
    cause of the "database is locked" failures).
    """
    # API server owns cached per-user StorageManager connections outside
    # _ACTIVE_STORAGES: keep normal interpreter teardown for this command.
    _disable_fast_exit()
    import uvicorn
    from memdio.api.lock import SingleInstance, SingleInstanceError
    from memdio.api.server import app as api_app

    try:
        si = SingleInstance()
        si.acquire()
    except SingleInstanceError as e:
        typer.echo(f"ERROR: {e}", err=True)
        typer.echo(
            "Only one memdio API server instance may run at a time. Stop the "
            "existing process (e.g. `ps aux | grep uvicorn`) or set MEMDIO_SERVE_LOCK "
            "to a different lockfile, then retry.",
            err=True,
        )
        raise typer.Exit(code=3)

    try:
        typer.echo(f"Starting memdio API on {host}:{port} (single instance, pid {os.getpid()})")
        uvicorn.run(api_app, host=host, port=port, log_level="info")
    finally:
        si.release()


@app.command(name="create-key")
def create_key(
    user_id: str = typer.Argument(..., help="User ID to create key for"),
):
    """Create an API key for a user"""
    from memdio.api.auth import create_api_key
    key = create_api_key(user_id)
    typer.echo(f"API key for {user_id}: {key}")
    typer.echo("Save this key — it won't be shown again.")


if __name__ == "__main__":
    app()
