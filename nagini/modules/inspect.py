#!/usr/bin/python3

import re

from mitmproxy import http
from mitmproxy.addonmanager import Loader

from nagini import settings, logger, config
from nagini.config import response_403


block_regexes: List[re.Pattern] = []
for allowed in config.regexes.general.allowed:
    compiled_regex = re.compile(allowed.value, flags=re.IGNORECASE)
    block_regexes.append(compiled_regex)


def blocklist(body: str) -> bool:
    """
    Evaluates a message on whether or not it should be blocked
    """
    for regex in blocklist_regexes:
        if regex.match(body):
            return True

    return False
    



class Inspect:
    """
    This AddOn inspects data for regexes.
    """

    def load(self, loader: Loader) -> None:
        loader.add_option(
            name="inspect",
            typespec=bool,
            default=True,
            help="Inspect packets"
        )
    
    def request(self, flow: http.HTTPFlow) -> None:
        """
        Inspect the request
        """
        request: flow.http.Request = flow.http.request
        path = request.path
        

    def response(self, flow: http.HTTPFlow) -> None: 
        """
        Inspect the response
        """

