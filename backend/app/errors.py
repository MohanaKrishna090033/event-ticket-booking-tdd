from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse


class DomainError(Exception):
    """A broken business rule. Subclasses set the HTTP status and error code."""

    status_code = 400
    code = "DOMAIN_ERROR"

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class EmailAlreadyRegistered(DomainError):
    status_code = 409
    code = "EMAIL_TAKEN"

    def __init__(self, email: str):
        super().__init__(f"An account with email {email} already exists")


class InvalidCredentials(DomainError):
    """Same message for unknown email and wrong password, so attackers can't
    use login to find out which emails have accounts."""

    status_code = 401
    code = "INVALID_CREDENTIALS"

    def __init__(self) -> None:
        super().__init__("Invalid email or password")


def register_error_handlers(app: FastAPI) -> None:
    """Every domain error becomes {"error": {"code": ..., "message": ...}}."""

    @app.exception_handler(DomainError)
    async def handle_domain_error(_: Request, exc: DomainError) -> JSONResponse:
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": {"code": exc.code, "message": exc.message}},
        )
