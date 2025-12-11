from fastapi import Request

def get_client_ip(request: Request) -> str:
    """
    Get client IP from request headers.
    Checks X-Forwarded-For first (for proxies), otherwise remote address.
    """
    x_forwarded_for = request.headers.get("X-Forwarded-For")
    if x_forwarded_for:
        # If there are multiple IPs, take the first one
        ip = x_forwarded_for.split(",")[0].strip()
    else:
        ip = request.client.host
    return ip
