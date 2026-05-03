
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

class NotFoundException(Exception):
    pass

def not_found_handler(request: Request, exc: NotFoundException):
    return JSONResponse(status_code=404, content={"error": "Not found"})

def validation_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=422, content={"error": exc.errors()})

def add_handlers(app):
    app.add_exception_handler(NotFoundException, not_found_handler)
    app.add_exception_handler(RequestValidationError, validation_handler)
