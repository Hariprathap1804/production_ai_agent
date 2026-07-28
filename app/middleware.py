import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware

from app.logger import logger


class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(
        self,
        request,
        call_next
    ):

        request_id = str(uuid.uuid4())

        start = time.time()

        response = await call_next(request)

        duration = round(
            time.time() - start,
            4
        )

        response.headers["X-Request-ID"] = request_id

        logger.info(

            "Request Completed",

            extra={

                "request_id": request_id,

                "method": request.method,

                "path": request.url.path,

                "status_code": response.status_code,

                "duration": duration

            }

        )

        return response