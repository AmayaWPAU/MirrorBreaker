from aiohttp import web, ClientSession

# The real site we're proxying (Phase 1 Flask app)
TARGET_URL = "http://127.0.0.1:5000"


async def handle_request(request: web.Request) -> web.Response:
    """
    Receives a request from the victim's browser,
    forwards it to the real target site,
    and returns the real site's response back to the victim.
    """
    # Build the full URL on the real target site
    target_url = f"{TARGET_URL}{request.path_qs}"

    # Copy the incoming request's method, headers, and body
    method = request.method
    headers = dict(request.headers)
    body = await request.read()

    # The Host header must match the target, not our proxy,
    # or the real Flask app may reject the request
    headers["Host"] = "127.0.0.1:5000"

    async with ClientSession() as session:
        async with session.request(
            method,
            target_url,
            headers=headers,
            data=body,
            allow_redirects=False,
        ) as target_response:
            response_body = await target_response.read()

            # Build the response to send back to the victim
            proxy_response = web.Response(
                body=response_body,
                status=target_response.status,
                headers=target_response.headers,
            )
            return proxy_response


app = web.Application()
app.router.add_route("*", "/{tail:.*}", handle_request)

if __name__ == "__main__":
    print("Reverse proxy running at http://127.0.0.1:8080")
    print(f"Forwarding to target: {TARGET_URL}")
    web.run_app(app, host="127.0.0.1", port=8080)