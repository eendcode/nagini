#!/usr/bin/python3

from mitmproxy import http, ctx
from mitmproxy.addonmanager import Loader
from nagini import settings, logger

class LongParameters:

    def load(self, loader: Loader) -> None:
        loader.add_option(
            name="long_parameters",
            typespec=bool,
            default=True,
            help="Trim URL query parameters"
        )

    def request(self, flow: http.HTTPFlow) -> None:
        """
        Trim long query parameters. In particular, ignore everything past the max_length + 1st byte
        """
        max_length = settings.PARAMETER_MAX_LENGTH
        if ctx.options.long_parameters:
            for k in flow.request.query:
                v = flow.request.query.get(k)
                if len(v) >= max_length:
                    flow.request.query[k] = v[:max_length]
                    logger.info("trimmed parameter {0} from {1} to {2} characters".format(k, len(v), max_length))
            
