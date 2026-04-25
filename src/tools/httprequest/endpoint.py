
import re
from src.tools.strdata.jsonmanager import JsonManager
from src.tools.httprequest.httprequest import HttpRequest
from src.tools.httprequest.get_request import GetRequest
from src.tools.httprequest.post_request import PostRequest
from src.tools.httprequest.put_request import PutRequest
from src.tools.httprequest.patch_request import PatchRequest
from src.tools.httprequest.delete_request import DeleteRequest

from src.tools.files.activity_log import logger as LOG

# @class EndPoint
# @description This class manages a specific API resource, its allowed HTTP methods, 
#              and ensures all requests are synchronized with the correct path and gateway settings.
class EndPoint:
    # Request type constants
    GET_REQUEST = "GET"
    POST_REQUEST = "POST"
    PUT_REQUEST = "PUT"
    PATCH_REQUEST = "PATCH"
    DELETE_REQUEST = "DELETE"

    def __init__(self, endpoint=None):
        self._endpoint = None
        self._requests = {}  # Dictionary to store {request_type: request_instance}
        self._error = None
        self.set_endpoint(endpoint)

    # @method get_endpoint
    # @description It returns the current formatted endpoint path.
    # @return string The current endpoint.
    def get_endpoint(self) -> str:
        return self._endpoint

    # @method set_endpoint
    # @description It specifies the endpoint path, cleans it, and updates all registered requests.
    # @param endpoint string The raw endpoint path.
    def set_endpoint(self, endpoint) -> None:
        if endpoint is not None:
            # Clean spaces and normalize slashes (remove double //)
            endpoint = endpoint.strip()
            endpoint = re.sub(r'/+', '/', endpoint)
            # Ensure it starts with a single slash
            if not endpoint.startswith('/'):
                endpoint = '/' + endpoint
        
        self._endpoint = endpoint

        # Sincronización masiva: Update the endpoint in all already registered request instances
        if self._requests:
            for request_obj in self._requests.values():
                request_obj.set_endpoint(self._endpoint)

    # @method add_request
    # @description It adds a valid HTTP request instance to the endpoint's allowed methods.
    # @param request_type string The type of the request (use class constants).
    # @param request_instance HttpRequest The instance of the request executor.
    def add_request(self, request_type, request_instance) -> None:
        valid_methods = [
            self.GET_REQUEST, 
            self.POST_REQUEST, 
            self.PUT_REQUEST, 
            self.PATCH_REQUEST, 
            self.DELETE_REQUEST
        ]

        # Validate request type is allowed
        if request_type not in valid_methods:
            self._error = f"(EndPoint - add_request) - Invalid request type: {request_type}"
            LOG.warning( self._error )
            return

        # Validate that the instance belongs to the HttpRequest family
        if not isinstance(request_instance, HttpRequest):
            self._error = f"(EndPoint - add_request) - The instance must be a subclass of HttpRequest"
            LOG.warning( self._error )
            return

        # Sync the current endpoint path to the new instance before adding it
        request_instance.set_endpoint(self._endpoint)
        self._requests[request_type] = request_instance

    # @method execute_request
    # @description It executes a request from the list.
    # @param request_type string It is the type of the request.
    # @param headers JsonManager It are the headers used in the request.
    # @param parameters JsonManager It are the parameters used in the request.
    # @return JsonManager It returns the response of the request.
    def execute_request(self, request_type, headers=None, parameters=None) -> JsonManager:
        self._error = None
        
        # Validation of the requested type
        if request_type is None:
            self._error = "(EndPoint - execute_request) - The request type cannot be None"
            LOG.warning( self._error )
            return None
            
        request_type = request_type.upper()
        if request_type not in self._requests:
            self._error = f"Error: Request type '{request_type}' not configured for this endpoint ({self._endpoint})."
            LOG.warning( self._error )
            return None

        request_obj = self._requests[request_type]
        
        # Final synchronization before sending (Path and connection settings)
        request_obj.set_endpoint(self._endpoint)
        
        if headers:
            request_obj.set_headers(headers)
        if parameters:
            request_obj.set_parameters(parameters)
            
        # The send() method will internally use the Gateway/Proxy if configured in dev_config
        response = request_obj.send()
        
        if response is None:
            self._error = request_obj.get_error()
            
        return response

    # @method success
    # @description It returns true if no error occurred during the last execution.
    # @return boolean True if success, False otherwise.
    def success(self) -> bool:
        return self._error is None

    # @method get_error
    # @description It returns the description of the last error found.
    # @return string The error message.
    def get_error(self) -> str:
        return self._error
    
    ################# Schema Management Methods #################

    # @method set_schemas
    # @description Sets the validation schemas for a specific request type.
    # @param request_type string The type of request (e.g., POST).
    # @param header_schema JsonManager Expected structure for headers.
    # @param body_schema JsonManager Expected structure for request body.
    # @param response_schema JsonManager Expected structure for response.
    def set_schemas(self, request_type, header_schema=None, body_schema=None, response_schema=None):
        request_type = request_type.upper()
        if request_type in self._requests:
            req = self._requests[request_type]
            if header_schema: req.set_header_schema(header_schema)
            if body_schema: req.set_body_schema(body_schema)
            if response_schema: req.set_response_schema(response_schema)
        else:
            self._error = f"(EndPoint - set_schemas) - Request type {request_type} not found."
            LOG.warning( self._error )


    # @method validate_schemas
    # @description Executes structural validation for headers, body, and the last response.
    # @param request_type string The type of request to validate.
    # @param last_response JsonManager The response received from the execution.
    # @return dict A dictionary containing lists of differences for each part.
    def validate_schemas(self, request_type, last_response=None) -> dict:
        request_type = request_type.upper()
        results = {"headers": [], "body": [], "response": []}

        if request_type not in self._requests:
            self._error = f"(EndPoint - validate_schemas) - Request type {request_type} not found."
            LOG.warning( self._error )
            return results

        req = self._requests[request_type]
        results["headers"] = req.validate_header_schema()
        results["body"] = req.validate_body_schema()
        
        if last_response:
            results["response"] = req.validate_response_schema(last_response)
        
        return results