import time

#@method freeze
#@description It stop the current threat by a miliseconds.
#@param miliseconds int It is the miliseconds to stop the current threat.
def freeze( milisegundos = 5000 ):
    if milisegundos <= 0:
        milisegundos = 5000
    segundos = milisegundos / 1000
    time.sleep(segundos)
