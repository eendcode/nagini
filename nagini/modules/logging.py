from mitmproxy import http
from mitmproxy.addonmanager import Loader

from nagini import settings, logger, config
from nagini.config import response_403


class Logging:

    def load(self, loader: Loader) -> None:
        loader.add_option(
            name="logging",
            typespec=bool,
            default=True,
            help="Log request and response"
        )
    
    def response(self, flow: http.HTTPFlow) -> None:
        """
        Log the response along with the request
        """

        request_body = flow.request.get_text()
        response_body = flow.response.get_text()

        ecs = {
            "http": {
                "request": {
                    "method": flow.request.method,
                    "body": {
                        "bytes": len(request_body),
                        "content": request_body
                    }
                },
                "response": {
                    "status_code": flow.response.status_code,
                    "body": {
                        "bytes": len(response_body),
                    }
                },
                "version": flow.request.http_version
            },
            "user_agent": {
                "original": flow.request.headers.get("user-agent")
            },
            "url": {
                "original": flow.request.url,
            }
        }

        logger.info("HTTP request/response", extra=ecs)