# -*- coding: utf-8 -*-
import json
import time
import logging
import requests
from .exceptions import RPCError, HttpInvalidStatusCode
from .rpc import Rpc

log = logging.getLogger(__name__)


class Http(Rpc):
    """RPC Calls"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.__request_session = None


    def get_request_session(self) -> requests.Session:
        """Store current HTTP session"""
        pass

    def rpcexec(self, payload, retry=None):
        """Execute a call by sending the payload

        :param json payload: Payload data
        :raises ValueError: if the server does not respond in proper JSON
                            format
        :raises HttpInvalidStatusCode: if the server returns a status code
            that is not 200
        """
        pass
