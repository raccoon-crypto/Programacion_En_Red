import socket
import sys

def main(host):
    try:
        with socket.create_connection((host,5000),timeout=5) as s:
            s.sendall(b'hola\n')
            with s.makefile('rb') as f:
                respuesta=f.readline(4096)
            if not respuesta.endswith(b'\n'):
                print('Conexion cerrada antes de recibir respuesta completa')
                return 1
            print('Servidor responde:',respuesta.decode('utf-8').strip())
    except socket.gaierror:
        print('IP o nombre invalido')
    except ConnectionRefusedError:
        print('Servidor apagado o conexion rechazada')
    except TimeoutError:
        print('Tiempo de espera agotado')
    except (ConnectionResetError,BrokenPipeError):
        print('Desconexion abrupta')
    except UnicodeDecodeError:
        print('Respuesta no valida en UTF-8')
    except OSError as e:
        print('Error de red:',e)
    else:
        return 0
    return 1
if __name__ == '__main__':
    try:
        sys.exit(main(input('IP del servidor: ').strip()))
    except (KeyboardInterrupt,EOFError):
        print('Operacion cancelada')
        sys.exit(1)
