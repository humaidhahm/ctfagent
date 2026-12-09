from backend.tools.base import BaseTool
from loguru import logger


class FileReaderTool(BaseTool):
    name = "file_reader"
    description = "Read the contents of a text file"

    async def run(self, filepath: str = "") -> dict:
        if not filepath:
            return {"success": False, "output": "", "error": "No filepath provided", "command": "file_reader"}
        try:
            with open(filepath, "r", errors="replace") as f:
                content = f.read()
            if len(content) > 5000:
                content = content[:2500] + "\n...[TRUNCATED]...\n" + content[-1000:]
            logger.info(f"file_reader read {filepath} ({len(content)} bytes)")
            return {"success": True, "output": content, "error": "", "command": f"cat {filepath}"}
        except Exception as e:
            logger.error(f"file_reader error: {e}")
            error = str(e)
            normalized_path = filepath.replace("\\", "/")
            if isinstance(e, FileNotFoundError) and normalized_path.startswith("/var/www/"):
                error = (
                    f"{filepath} is not available on the agent's local filesystem. "
                    "file_reader cannot access remote server paths; use curl_probe with an HTTP URL "
                    "if the resource is web-accessible."
                )
            return {"success": False, "output": "", "error": error, "command": f"cat {filepath}"}
