import requests
from .httprequest import HttpRequest
from src.tools.strdata.jsonmanager import JsonManager

from src.tools.files.activity_log import logger as LOG

class GetRequest(HttpRequest):
    def __init__(self):
        super().__init__()

    # @method _send
    # @description Executes the GET request using connection settings (Proxy/Timeout).
    def _send(self) -> JsonManager:
        try:
            conn = self._get_connection_settings()
            response = requests.get(
                self._get_path(), 
                params=self._params.to_json() if self._params else {}, 
                headers=self._headers.to_json(),
                **conn
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            self._error = f"{self._name} - GET Request failed: {e}"
            LOG.warning( self._error )
            return None