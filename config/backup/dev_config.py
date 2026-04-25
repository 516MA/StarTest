# It is the host of the REST PAI
HOST = "http://192.168.0.26/"
# It is the user for trhe authentication
USER = "edison"
# It is the PAssword of the authentication
PASSWORD = "123acceliot!" 
# It is the max time to wait the response of any request befor take it as a fail request
TIMEOUT = 60
# It specify if a gateway is used for the erequests
GATEWAY = False
# It is the direction of the gateway
PROXY_HOST = "http://127.0.0.1:8080/"
# It is the level of the log ativity used in the test results, 
# a value equal to 0 turn off the creation of the aacativities logs.
LOG_LEVEL = 6
# It specify if a timestamp is used in the test result folder 
# to create a unique test result for each execution, otherwise
# all execution are do it in the same folder and the previous execution
# will be erased
LOG_TIME_FOLDER = False