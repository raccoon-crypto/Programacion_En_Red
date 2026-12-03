import threading
import time

def saludar(nombre,cantidad):
    for i in range(cantidad):
        print(f'{nombre}: saludo {i+1}')
        time.sleep(0.05)
if __name__ == '__main__':
    hilos=[]
    for nombre,cantidad in [('Ana',3),('Beto',5),('Cora',2)]:
        hilo=threading.Thread(target=saludar,args=(nombre,cantidad),name=nombre)
        hilos.append(hilo)
        hilo.start()
    for hilo in hilos:
        hilo.join()
    print('Todos los hilos terminaron')
