import requests
from .httprequest import HttpRequest
from src.tools.strdata.jsonmanager import JsonManager

from src.tools.files.activity_log import logger as LOG

class DeleteRequest(HttpRequest):
    def __init__(self):
        super().__init__()

    def _send(self) -> JsonManager:
        try:
            conn = self._get_connection_settings()
            response = requests.delete(
                self._get_path(), 
                headers=self._headers.to_json(),
                **conn
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            self._error = f"{self._name} - DELETE Request failed: {e}"
            LOG.warning( self._error )
            return None