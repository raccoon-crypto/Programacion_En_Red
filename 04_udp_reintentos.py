import socket
import time

def consultar(servidor,mensaje,reintentos=3):
    with socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as s:
        s.settimeout(2)
        for intento in range(1,reintentos+1):
            try:
                s.sendto((mensaje+'\n').encode(),servidor)
                datos,origen=s.recvfrom(1024)
                if origen != servidor:
                    raise ValueError('Origen inesperado')
                return datos.decode('utf-8').strip()
            except TimeoutError:
                espera=2**(intento-1)
                print(f'Intento {intento}: sin respuesta; pausa {espera}s',flush=True)
                time.sleep(espera)
            except (OSError,UnicodeDecodeError,ValueError) as e:
                print('Error UDP:',e)
                return None
    return None
if __name__ == '__main__':
    respuesta=consultar(('127.0.0.1',5001),'CUANTOS')
    print(respuesta if respuesta is not None else 'El servidor no respondio')
