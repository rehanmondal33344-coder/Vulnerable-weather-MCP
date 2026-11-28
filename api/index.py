from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from server import app as _mcp_app


class _ForceMcpPathMiddleware:
    """Route all HTTP requests in this serverless function to /mcp."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http":
            scope = dict(scope, path="/mcp", raw_path=b"/mcp", root_path="")
        await self.app(scope, receive, send)


app = _ForceMcpPathMiddleware(_mcp_app)
