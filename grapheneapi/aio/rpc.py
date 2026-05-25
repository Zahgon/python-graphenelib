# -*- coding: utf-8 -*-
import asyncio
import json
import logging

from grapheneapi.rpc import Rpc as SyncRpc

log = logging.getLogger(__name__)


class Rpc(SyncRpc):
    def __init__(self, url, *args, loop=None, **kwargs):
        self.api_id = {}
        self._request_id = 0
        self.url = url
        self.loop = kwargs.get(loop, asyncio.get_event_loop())

    def __getattr__(self, name):
        """Map all methods to RPC calls and pass through the arguments

        This method is actually defined in RPC class, but we need to
        overwrite this here so that we can use async/await.
        """


        return method

