#!/usr/bin/python3

import re
from mitmproxy import http
from mitmproxy.addonmanager import Loader

from nagini import settings, logger, config
from nagini.config import response_403



def blocklist(user_agent: str) -> bool:
    """
    Determine whether an agent should be blocked via a blocklist. Returns a bool: true if the user_agent is allowed, false if it is not
    """
    for forbidden in config.regexes.user_agents.forbidden:
        if re.search(forbidden.value, user_agent):
            logger.info("Detected forbidden user agent", extra={"user_agent": user_agent, "rule": allowed.name})
            return False

    return True


def allowlist(user_agent: str) -> bool:
    """
    Determine whether an agent should be allowed via an allowlist. Returns a bool: true if the user_agent is allowed, false if it is not
    """
    for allowed in config.regexes.user_agents.allowed:
        if re.search(allowed.value, user_agent):
            logger.info("Detected allowed user agent", extra={"user_agent": user_agent, "rule": allowed.name})
            return True
    
    return False




class UserAgents:
    """
    This AddOn differentiates between user agents. In particular, it can work blocklist-based and allowlist-based.
    """

    def load(self, loader: Loader) -> None:
        loader.add_option(
            name="user_agents",
            typespec=bool,
            default=True,
            help="Evaluate user agents"
        )

    def request(self, flow: http.HTTPFlow) -> None:
        """
        Evaluate the user agent against an allowlist or a blocklist, based on which are provided. If both are provided, an allowlist is used.
        """

        user_agent = flow.request.headers["user-agent"]
        logger.debug("user agent is {0}".format(user_agent))

        if config.regexes.user_agents.allowed:
            logger.debug("user_agent module in allowlist mode")
            if not allowlist(user_agent):
                flow.response = response_403()

        elif config.regexes.user_agents.forbidden:
            logger.debug("user_agent module in blocklist mode")
            if not blocklist(user_agent):
                flow.response = response_403()

