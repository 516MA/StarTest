import requests
from .httprequest import HttpRequest
from src.tools.strdata.jsonmanager import JsonManager

from src.tools.files.activity_log import logger as LOG

class PostRequest(HttpRequest):

    def __init__(self):
        self._name = "POST"
        super().__init__()
        self._headers.set("Content-Type","application/json")

    # @method _send
    # @description It executes the POST request using the connection settings (Proxy/Timeout).
    # @return JsonManager The processed response data.
    def _send(self) -> JsonManager:
        try:
            # Get common connection settings (Proxy, Verify SSL, Timeout)
            conn = self._get_connection_settings()
            
            response = requests.post(
                self._get_path(), 
                json=self._parameters.to_json() if self._parameters else {}, 
                headers=self._headers.to_json(),
                **conn # This unpacks proxies, verify, and timeout
            )
            
        except requests.exceptions.Timeout:
            self._error = f"{self._name} - Timeout exceeded {self._timeout}s"
            print( "WARNING: " + self._error )
            return None
        except requests.exceptions.RequestException as e:
            self._error = f"{self._name} - Fail in the request execution: {e}"
            LOG.warning( "WARNING: " + self._error )
            return None
            
        return HttpRequest._handle_response(response)