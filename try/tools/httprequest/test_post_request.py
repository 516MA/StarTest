import pytest
from src.tools.strdata.jsonmanager import JsonManager
from src.tools.httprequest.post_request import PostRequest

def test_post_request_send_single_request():
    url = "https://dev-api.aeropay.com"

    headers = JsonManager({"Content-Type":"application/json"})

    parameters = JsonManager()
    parameters.set("apiKey","admin")
    parameters.set("apiSecret","Password!1234")
    parameters.set("scope","merchant")
    parameters.set("id",1)

    post = PostRequest()
    post.set_host( url )
    post.set_headers( headers )
    
    response_data = post.send("/v2/token", parameters )

    if( post.get_error() is not None ):
        print(  f"ERROR:  {post.get_error()}" )
        return


    print(f"Data: {response_data.to_json()}")

