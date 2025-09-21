from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from app.services.auth import verify_token


class JWTMiddleware(BaseHTTPMiddleware):

    def __init__(self, app, excluded_routes=None):
        super().__init__(app)
        self.excluded_routes = excluded_routes or []

    async def dispatch(self, request: Request, call_next):
        if any(request.url.path.startswith(route) for route in self.excluded_routes):
            return await call_next(request)

        token = request.headers.get("Authorization")
        if token:
            token = token.split(" ")[1]  # Remove "Bearer " prefix
            payload = verify_token(token)
            if payload:
                request.state.user = payload
            else:
                raise HTTPException(status_code=401, detail="Invalid token")
        else:
            raise HTTPException(status_code=401, detail="Authorization token missing")
        response = await call_next(request)
        return response
