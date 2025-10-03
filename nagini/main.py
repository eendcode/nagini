#!/usr/bin/python3

import asyncio
import sys
from mitmproxy import options
from mitmproxy.tools.dump import DumpMaster

from nagini import settings, logger
from nagini.modules.long_query_params import LongParameters
from nagini.modules.user_agents import UserAgents
from nagini.modules.logging import Logging



async def run():
    """
    Wrapper to start mitmdump
    """
    opts = options.Options(listen_host=settings.LISTEN_ADDR, listen_port=settings.LISTEN_PORT)
    m = DumpMaster(opts, with_termlog=False, with_dumper=False)

    # Register addons    
    m.addons.add(LongParameters())
    m.addons.add(UserAgents())
    m.addons.add(Logging())

    try:
        logger.info("started nagini", extra={"version": "0.2.0", "port": settings.LISTEN_PORT, "address": settings.LISTEN_ADDR})
        await m.run()
    except KeyboardInterrupt:
        m.shutdown()

def main() -> None:
    asyncio.run(run())

if __name__ == "__main__":
    main()