import socket
import threading

def atender_cliente(conexion,direccion):
    contador=0
    try:
        with conexion, conexion.makefile('rb') as f:
            for datos in f:
                linea=datos.decode('utf-8').rstrip('\n')
                contador+=1
                conexion.sendall((f'{contador}>{linea}'+'\n').encode('utf-8'))
    except (ConnectionResetError,BrokenPipeError,UnicodeDecodeError,OSError) as e:
        print(direccion,type(e).__name__,e)
    finally:
        print('Conexion cerrada:',direccion)

def main():
    try:
        with socket.socket() as s:
            s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
            s.bind(('0.0.0.0',5000))
            s.listen()
            print('TCP puerto 5000')
            while True:
                c,a=s.accept()
                threading.Thread(target=atender_cliente,args=(c,a),daemon=True).start()
    except KeyboardInterrupt:
        print('Servidor detenido')
    except OSError as e:
        print('Error del servidor:',e)
if __name__ == '__main__':
    main()
