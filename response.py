from fastapi.responses import JSONResponse
from typing import Any, Optional

def standard_response(
    status_code: int,
    message: str,
    data: Optional[Any] = None,
    error: Optional[str] = None
) -> JSONResponse:
    return JSONResponse(
        status_code=status_code,
        content={
            "statusCode": status_code,
            "error": error,
            "message": message,
            "data": data
        }
    )