import socket
import sys
modo=sys.argv[1] if len(sys.argv)>1 else 'fila'
with socket.create_connection(('127.0.0.1',5000),timeout=5) as s:
    with s.makefile('rb') as f:
        mensajes=[b'hola\n',b'otro\n'] if modo=='eco' else [b'basura\n',b'\xff\n',b'TURNO>Ana\n'] if modo=='error' else [b'TURNO>Beto\n']
        for m in mensajes:
            s.sendall(m)
            print(repr(m), '=>', f.readline().decode().strip())
