import requests
from .httprequest import HttpRequest
from src.tools.strdata.jsonmanager import JsonManager

from src.tools.files.activity_log import logger as LOG

class PatchRequest(HttpRequest):
    def __init__(self):
        super().__init__()

    def _send(self) -> JsonManager:
        try:
            conn = self._get_connection_settings()
            response = requests.patch(
                self._get_path(), 
                json=self._params.to_json() if self._params else {}, 
                headers=self._headers.to_json(),
                **conn
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            self._error = f"{self._name} - PUT Request failed: {e}"
            LOG.warning( self._error )
            return None