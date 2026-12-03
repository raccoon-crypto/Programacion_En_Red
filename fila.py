import socket
import threading
import time

contador=0
lock=threading.Lock()
log_lock=threading.Lock()

def registrar(a,m,archivo):
    linea=f'{time.strftime("%Y-%m-%d %H:%M:%S")} {a} {m}'
    with log_lock:
        print(linea,flush=True)
        if archivo:
            try:
                with open('errores.log','a',encoding='utf-8') as f:
                    f.write(linea+'\n')
            except OSError as e:
                print('No se pudo escribir log:',e)

def atender(c,a,archivo):
    global contador
    try:
        with c,c.makefile('rb') as f:
            for datos in f:
                try:
                    mensaje=datos.decode('utf-8').rstrip('\r\n')
                except UnicodeDecodeError:
                    registrar(a,'UTF-8 invalido',archivo)
                    c.sendall(b'ERROR>UTF-8\n')
                    continue
                if not mensaje.startswith('TURNO>') or not mensaje[6:].strip():
                    registrar(a,'Protocolo invalido',archivo)
                    c.sendall(b'ERROR>PROTOCOLO\n')
                    continue
                with lock:
                    contador+=1
                    turno=contador
                c.sendall(f'TURNO>{turno}\n'.encode())
    except (ConnectionResetError,BrokenPipeError,OSError) as e:
        registrar(a,f'{type(e).__name__}: {e}',archivo)
    finally:
        print('Conexion cerrada:',a)

def consultas(s,archivo):
    while True:
        try:
            datos,a=s.recvfrom(1024)
            if datos.strip() in (b'CUANTOS',b'ESTADO'):
                with lock:
                    respuesta=str(contador)
                s.sendto(respuesta.encode(),a)
            else:
                registrar(a,'Consulta UDP invalida',archivo)
        except OSError as e:
            print('UDP detenido:',e)
            return

def main(archivo=False):
    try:
        with socket.socket() as tcp, socket.socket(socket.AF_INET,socket.SOCK_DGRAM) as udp:
            tcp.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
            tcp.bind(('0.0.0.0',5000))
            udp.bind(('0.0.0.0',5001))
            tcp.listen()
            threading.Thread(target=consultas,args=(udp,archivo),daemon=True).start()
            print('LA FILA: TCP 5000 / UDP 5001',flush=True)
            while True:
                c,a=tcp.accept()
                threading.Thread(target=atender,args=(c,a,archivo),daemon=True).start()
    except KeyboardInterrupt:
        print('Servidor detenido')
    except OSError as e:
        print('Error del servidor:',e)
