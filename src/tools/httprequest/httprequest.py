from abc import ABC, abstractmethod
import urllib3
import re
from src.tools.strdata.jsonmanager import JsonManager
from src.tools.config_manager import settings as global_config

from src.tools.files.activity_log import logger as LOG


# @class HTTPRequest
# @description IT is the base class to manage the request call and the response.
class HttpRequest:
    def __init__(self):
        self._name = "Unknow"  # It is the name of the requests
        self._params = None
        self._headers = JsonManager()
        self._status_code = 0
        self._response_data = None
        self._error = None
        self._endpoint = None
        self._schema = None

        current_env = global_config.get()
        self._host = current_env.get("host")
        self._timeout = current_env.get("timeout")
        self._use_gateway = current_env.get("gateway")
        self._proxy_url = current_env.get("proxy_host")

        # Gateway / Proxy configuration
        self._use_gateway = getattr(current_env, "GATEWAY", False)
        self._proxy_url = getattr(current_env, "PROXY_HOST", None)

    # @method _get_connection_settings
    # @description It prepares the proxy and SSL settings for the request execution.
    # @return dict Configuration for requests (proxies, verify, timeout).
    def _get_connection_settings(self) -> dict:
        settings = {"proxies": None, "verify": True, "timeout": self._timeout}

        if self._use_gateway and self._proxy_url:
            settings["proxies"] = {"http": self._proxy_url, "https": self._proxy_url}
            settings["verify"] = False
            # Disable SSL warnings for Proxies like ZAP
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

        return settings

    # @method set_schema
    # @description It specify the schema used for this requsest
    def set_schema(self, schema):
        self._schema = schema

    # @method get_schema
    # @description It return the current schema
    def get_schema(self):
        return self._schema

    # @method get_error
    # @description It return the any error found durinit the execution of the requests
    def get_error(self) -> str:
        return self._error

    # @method set_host
    # @description It specify the host of the endpoints.
    def set_host(self, host) -> None:
        if host is not None:
            host = host.rstrip("/")
        self._host = host

    # @method get_host
    # @description It return the current host.
    # @return string It is the current host used for the requests.
    def get_host(self) -> str:
        return self._host

    # @method set_host
    # @description It specify the host of the endpoints.
    def set_endpoint(self, endpoint) -> None:

        if endpoint is None:
            endpoint = ""
        endpoint = endpoint.lstrip("/")
        endpoint = "/" + endpoint
        self._endpoint = endpoint

    # @method get_host
    # @description It return the current host.
    # @return string It is the current host used for the requests.
    def get_endpoint(self) -> str:
        return self._endpoint

    # @method get_path
    # @description IT return the fill path of the requests
    # @return string it is the
    def _get_path(self):
        return self._host + self._endpoint

    # @method set_headers
    # @set_header It specifuy the headers used to send the requests.
    # @para headers JsonManager It is the collection the used as headers parameters.
    def set_headers(self, headers) -> None:
        if self._headers is not None:
            self._headers = headers

    # @method set_header_parameter
    # @description It specify the value in a parameter in the header.
    # @param header_param string It is the name of the header.
    # @param value any It is the value in the header.
    def set_header_parameter(self, header_param, value) -> None:
        if self._headers is None:
            self._headers = JsonManager()
        self._headers.set(header_param, value)

    # @method set_paramaeters
    # @description It specify the parameters for the request
    # @param parameters JsonManager It is the parmaters used inthe request,
    def set_parameters(self, parameters) -> None:
        self._parameters = parameters

    # @method: set_param
    # @description: It set a parameter used in the for trhe requests
    # @param param string It is the name of the parameters.
    # @param value any It is the value of the parameter.
    def set_param(self, param, value) -> None:
        if self._parameters == None:
            self._parameters = JsonManager()
        self._parameters.set(param, value)

    # @method before
    # @param params Is the json manager to manage the data of the request.
    # d@description It is executed before call to the request
    def _before(self) -> None:
        pass

    # @method after
    # d@description It is executed after call to the request
    def _after(self) -> None:
        pass

    # @name send_request
    # @description It send a request towith corresponding parameters
    # @param params JsonManager It is the parameters used to send the response
    # @return JsonManager It is the response of the request
    def send(self, endpoint=None, params=None) -> any:
        self._error = None
        if params is not None:
            self._parameters = params
        if self._host == None:
            self._error = "(HttpRequest - send) - The Host cannot be null."
            return None
        if self._host == "":
            self._error = "(HttpRequest - send) - The Host cannot be empty."
            return None
        if endpoint is not None:
            self._endpoint = endpoint

        self._before()  ### Execution before() method

        LOG.msg(
            "########################### Executing POST request #######################"
        )
        LOG.msg("URL: " + self._get_path())
        LOG.msg("----------- Headers")
        LOG.msg(self._headers.to_json())

        LOG.msg("----------- Body")
        LOG.msg(self._parameters.to_json())

        LOG.msg("----------- Response")

        ###################################### Sending data ########################
        self._response_data = self._send()
        ############################################################################

        self._after()  ### Execution after() method

        LOG.msg(self._response_data.to_str())

        LOG.msg(
            "###########################################################################"
        )
        return self._response_data

    # @method success
    # @description It evalues if the status code of the las request is a success code.
    def success(self) -> bool:
        if self._response_data is None:
            return False
        res = self._response_data.get("status_code")
        if res is None:
            return False
        return HttpRequest.is_success(res)

    # @method http_request_success
    # @description It evaluate if a stataus is a success stsatus code, if it
    # is in the range from 200 to 299.
    # @param status_code int It is the current status code.
    # @return bool It is True if a status code is a http successcode.
    @staticmethod
    def is_success(status_code):
        if status_code is None:
            return False
        if isinstance(status_code, str) and status_code.isdigit():
            status_code = int(status_code)
        return (200 <= status_code) and (status_code < 300)

    # @method _handle_response
    # @description It manages the data of the response based on the status_code.
    # @param response object It is the response object from the request.
    # @return JsonManager Structured data according to the status code.
    @staticmethod
    def _handle_response(response) -> JsonManager:
        # if HttpRequest.is_success( response.status_code ):
        #    data = response.json() if response.text else {}
        #    return JsonManager({'status_code': response.status_code, 'data': data})
        # return JsonManager({'status_code': response.status_code, 'Error': response.json()})
        data = response.json() if response.text else {}
        return JsonManager({"status_code": response.status_code, "data": data})

    ## @method _handle_response
    ## @description It manage the data of the response in base of hte status_code.
    ## @param response json It is the response object of the request
    ## return JsonManager It is the struct data according the status code o the response
    # def _handle_response(self, response):
    #    if 200 <= response.status_code < 300:
    #        data = response.json() if response.text else {}
    #        return JsonManager({'status_code': response.status_code, 'data': data})
    #    return JsonManager({'status_code': response.status_code, 'Error': response.text})
    ###########################################
    ############## abstract methods ###########
    ###########################################
    # @method _send
    # @description It is the implementation of a post request.
    # @return JsonManager It is the response data of the request y an error happen
    #         then this return None.
    @abstractmethod
    def _send(self):
        pass
