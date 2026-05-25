# -*- coding: utf-8 -*-
import sys
import json
import logging

try:
    import requests
except ImportError:
    raise ImportError("Missing dependency: python-requests")
from .exceptions import RPCError, UnauthorizedError, RPCConnection

log = logging.getLogger(__name__)


class GrapheneAPI(object):
    """Graphene JSON-HTTP-RPC API

    This class serves as an abstraction layer for easy use of the
    Grapehene API.

    :param str host: Host of the API server
    :param int port: Port to connect to
    :param str username: Username for Authentication (if required,
                         defaults to "")
    :param str password: Password for Authentication (if required,
                         defaults to "")

    All RPC commands of the Graphene client are exposed as methods
    in the class ``grapheneapi``. Once an instance of GrapheneAPI is
    created with host, port, username, and password, e.g.,

    .. code-block:: python

        from grapheneapi import GrapheneAPI
        rpc = GrapheneAPI("localhost", 8092, "", "")

    any call available to that port can be issued using the instance
    via the syntax rpc.*command*(*parameters*). Example:

    .. code-block:: python

        rpc.info()

    .. note:: A distinction has to be made whether the connection is
              made to a **witness/full node** which handles the
              blockchain and P2P network, or a **cli-wallet** that
              handles wallet related actions! The available commands
              differ drastically!

    If you are connected to a wallet, you can simply initiate a transfer with:

    .. code-block:: python

        res = client.transfer("sender","receiver","5", "USD", "memo", True);

    Again, the witness node does not offer access to construct any transactions,
    and hence the calls available to the witness-rpc can be seen as read-only for
    the blockchain.
    """

    def __init__(self, host, port, username="", password=""):
        self.host = host
        self.port = port
        self.username = username
        self.password = password
        self.headers = {"content-type": "application/json"}

    def rpcexec(self, payload):
        """Manual execute a command on API (internally used)

        param str payload: The payload containing the request
        return: Servers answer to the query
        rtype: json
        raises RPCConnection: if no connction can be made
        raises UnauthorizedError: if the user is not authorized
        raise ValueError: if the API returns a non-JSON formated answer

        It is not recommended to use this method directly, unless
        you know what you are doing. All calls available to the API
        will be wrapped to methods directly::

            info -> grapheneapi.info()
        """
        pass

    def __getattr__(self, name):
        """Map all methods to RPC calls and pass through the arguments"""


        return method
