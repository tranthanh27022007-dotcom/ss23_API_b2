from fastapi import Request


async def system_header_middleware(
    request: Request,
    call_next,
):
    response = await call_next(request)

    response.headers["X-System-Name"] = (
        "Learning Management System"
    )

    return response