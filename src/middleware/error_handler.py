"""
Middleware to handle errors globally and log incoming requests and outgoing responses.
"""

import time
import traceback

from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from starlette import status
from starlette.middleware.base import BaseHTTPMiddleware

from src.common.exceptions.service_custom_exception import ServiceCustomException
from src.common.utils.logger import logger


class ErrorHandlerMiddleware(BaseHTTPMiddleware):
    """Global middleware to log requests/responses and handle exceptions."""

    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        body = await request.body()
        logger.info(
            "Incoming Request: %s %s - Body: %s",
            request.method,
            request.url,
            body.decode("utf-8") or "No Body",
        )

        try:
            response = await call_next(request)

            # Log Outgoing Response
            process_time = time.time() - start_time
            logger.info(
                "Outgoing Response: %s %s - Status: %d - Time: %.2fs",
                request.method,
                request.url,
                response.status_code,
                process_time,
            )

            return response

        except ServiceCustomException as exc:
            logger.error("Custom Error: %s", exc.message)
            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"detail": exc.message},
            )

        except IntegrityError as exc:
            error_msg = str(exc.orig)

            # Extract DETAIL if exists
            detail_prefix = "DETAIL: "
            detail_msg = (
                error_msg.split(detail_prefix, 1)[1].strip()
                if detail_prefix in error_msg
                else error_msg
            )

            return JSONResponse(
                status_code=status.HTTP_400_BAD_REQUEST,
                content={"detail": detail_msg},
            )

        except Exception as exc:
            logger.error(
                "Unhandled Exception: %s\n%s", str(exc), traceback.format_exc()
            )
            return JSONResponse(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                content={"detail": "Internal server error"},
            )
