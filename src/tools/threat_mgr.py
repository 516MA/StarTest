import threading

#@class ThreatMgr
#@description It manage the a number of threat to execute at the same time.
class ThreatMgr:

    #@method __init__
    #@description It is the constructor to pass the function and the threats
    #@param funcion function It is the function to launch with different threats
    #@param 
    def __init__(self, funcion, n_threats=5):
        self._funcion = funcion
        self.n_threats = n_threats
        self._threats = []

    #@method start
    #@description It start the threats to launch the method.
    def start(self):
        for i in range(self.n_threats):
            new_threat = threading.Thread(target=self._funcion, args=(i,))
            self._threats.append(new_threat)
            new_threat.start()

    #@method join
    #@description It wait until the all Threats finish their execution.
    def join(self):
        for thr in self._threats:
            thr.join()

# --- Ejemplo de uso ---

#def mi_funcion(id_hilo):
#    # Simulamos un trabajo usando nuestra lógica anterior
#    import time
#    print(f"Hilo {id_hilo} empezando...")
#    time.sleep(2) # Pausa de 2 segundos
#    print(f"Hilo {id_hilo} terminado.")

# Instanciamos la clase para ejecutar la función 4 veces en paralelo
#gestor = ThreatMgr(funcion=mi_funcion, n_threats=4)

#gestor.start()          # Lanza los 4 hilos al mismo tiempo
#gestor.join() # El programa principal espera aquí

#print("El programa principal puede continuar ahora.")