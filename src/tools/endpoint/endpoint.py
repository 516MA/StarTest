import re
from src.tools.array_tools import dict_to_json_str
from src.tools.strdata.jsonmanager import JsonManager
from src.tools.httprequest.httprequest import HttpRequest
from src.asserts.api.result import Result

from src.tools.files.activity_log import logger as LOG

# @class EndPoint
# @description This class manages a specific API resource and its allowed HTTP methods.
class EndPoint:
    # Request type constants
    GET_REQUEST = "GET"
    POST_REQUEST = "POST"
    PUT_REQUEST = "PUT"
    PATCH_REQUEST = "PATCH"
    DELETE_REQUEST = "DELETE"

    # @method __init__
    # @description It is the constrtuctor.
    # @param entpoint string It is the path of the endpoint.
    def __init__(self, endpoint=None):
        self._endpoint = None
        self._requests = {}  # Dictionary to store {request_type: request_instance}
        self._error = None
        self.set_endpoint( endpoint )
        self._parameters = JsonManager()
        self._response_data = None
        self._headers = JsonManager()

    # @method set_header
    # @descrtition It specify the value of a parameter inthe heacder if the parameter 
    #              doesn't exists then this parameter is created.
    # @param 
    # @param 
    def set_header(self, parameter, value):
        if( self._headers is None ):
            self._headers = JsonManager()
        self._headers.set( parameter, value)

    # @method set_header
    # @descrtition It specify the value of a parameter inthe heacder if the parameter 
    #              doesn't exists then this parameter is created.
    def get_headers( self ):
        return self._headers
    
    # @method get_response_data
    # @descrtition It return the data of the last response.
    # @return JsonManager It is the response data of the last resquest.
    def get_response_data( self ) -> JsonManager:
        return self._response_data
    
    # @method set_parameters
    # @description It specify the group of paraameters used for the requests
    # @param prameters JsonManager It is the group of the parameters.
    def set_parameters( self, parameters):
        self._parameters = parameters

    # @method set_parameter
    # @description It specify the value fora parameter.
    # @param parameter string It is the name or path pof the parameter.
    # @param value string It is the value of the parameter.
    def set_parameter( self, parameter, value):
        if( self._parameters is None ):
            self._parameters = JsonManager()
        self._parameters.set( parameter, value )

    # @method clean
    # @description It remove all parameters.
    def clean(self):
        if( self._parameters is not None ):
            self._parameters.clean()

    # @method get_endpoint
    # @description It returns the current endpoint path.
    # @return string The current formatted endpoint.
    def get_endpoint(self) -> str:
        return self._endpoint

    # @method set_endpoint
    # @description It specifies the endpoint path, cleans it, and updates all registered requests.
    # @param endpoint string The raw endpoint path.
    def set_endpoint(self, endpoint) -> None:
        if endpoint is not None:
            # Clean spaces and normalize slashes
            endpoint = endpoint.strip()
            endpoint = re.sub(r'/+', '/', endpoint)
            # Ensure it starts with a slash
            if not endpoint.startswith('/'):
                endpoint = '/' + endpoint
        
        self._endpoint = endpoint

        # Synchronize: Update the endpoint in all registered request instances
        if self._requests:
            for request_obj in self._requests.values():
                request_obj.set_endpoint(self._endpoint)

    # @method add_request
    # @description It adds a valid HTTP request instance to the endpoint's allowed methods.
    # @param request_type string The type of the request (use class constants).
    # @param request_instance HttpRequest The instance of the request executor.
    def add_request(self, request_type, request_instance) -> bool:
        valid_methods = [
            self.GET_REQUEST, 
            self.POST_REQUEST, 
            self.PUT_REQUEST, 
            self.PATCH_REQUEST, 
            self.DELETE_REQUEST
        ]
        # put on format
        if( request_type is None):
            return False
        request_type = request_type.strip().upper()

        # Validate request type
        if request_type not in valid_methods:
            self._error = f"(EndPoint - add_request) - Invalid request type: {request_type}"
            LOG.warning( self._error )
            return False

        # Validate instance inheritance
        if not isinstance(request_instance, HttpRequest):
            self._error = f"(EndPoint - add_request) - The instance must be a subclass of HttpRequest"
            LOG.warning( self._error )
            return False
        
        ############################################
        # Sync the current endpoint to the new instance before adding it
        request_instance.set_endpoint(self._endpoint)
        ############################################

        self._requests[request_type] = request_instance
        return True

    # @method execute_request
    # @description It executes a request from the list.
    # @param request_type string It is the type of the request.
    # @param headers JsonManager It are the headers used in the request.
    # @param parameters JsonManager It are the parameters used in the request.
    # @return Result It returns the response of the request.
    def execute_request(self, request_type, headers=None, parameters=None) -> Result :
        self._error = None
        
        if request_type is None:
            self._error = "(EndPoint - execute_request) - The request type cannot be None"
            LOG.warning( self._error )
            res = JsonManager()
            res.set("status_code", -1)
            res.set("data/error",self._error)
            return res
            
        request_type = request_type.upper()
        if request_type not in self._requests:
            self._error = f"(EndPoint - execute_request): Request type '{request_type}' not configured for this endpoint."
            LOG.warning( self._error )
            res = JsonManager()
            res.set("status_code", -1)
            res.set("data/error",self._error)
            return res

        request_obj = self._requests[request_type]
        
        # Ensure the request object has the latest endpoint before sending
        request_obj.set_endpoint(self._endpoint)
        
        if headers:
            request_obj.set_headers(headers)
        final_params = parameters if parameters else self._parameters
        if final_params:
            request_obj.set_parameters(final_params)
    
        ############################# SEND REQUESTS ############################
        response = request_obj.send()
        ########################################################################
        if( response is None ):
            return Result.Fail( request_obj.get_error(), None )
        return Result.Success( response )

    # @method success
    # @description It returns true if no error occurred during the last execution.
    # @return boolean True if success, False otherwise.
    def is_pass(self) -> bool:
        return self._error is None

    # @method get_error
    # @description It returns the description of the last error found.
    # @return string The error message.
    def get_error(self) -> str:
        return self._error
    
    # @method to_json
    # @description Returns a dictionary representation of the endpoint's state,
    #              including path, registered methods, parameters, and last error.
    # @return dict Data structure for the endpoint.
    def to_json(self) -> dict:
        return {
            "endpoint": self._endpoint,
            "allowed_requests": list(self._requests.keys()),
            "parameters": self._parameters.to_json() if self._parameters else {},
            "last_error": self._error
        }

    # @method to_str
    # @description Converts the to_json() result into a formatted JSON string.
    # @return string JSON representation.
    def to_str(self) -> str :
        return dict_to_json_str(self.to_json())
