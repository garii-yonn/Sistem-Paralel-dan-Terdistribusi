import socket

def start_server(host='127.0.0.1', port=5000):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_socket.bind((host, port))

    server_socket.listen(5)
    print(f"[SERVER] Server berjalan di {host}:{port}")
    print("[SERVER] Menunggu koneksi dari client...")
    
    while True:
        client_socket, client_address = server_socket.accept()
        print(f"\n[SERVER] Koneksi diterima dari {client_address}")
        
        try:
            pesan = client_socket.recv(1024).decode('utf-8')
            
            if pesan:
                print(f"[SERVER] Pesan dari client: {pesan}")

                balasan = f"Server menerima pesan: '{pesan}'"
                client_socket.send(balasan.encode('utf-8'))
                print(f"[SERVER] Balasan terkirim ke client")
            
        except Exception as e:
            print(f"[SERVER] Error: {e}")
        
        finally:

            client_socket.close()
            print(f"[SERVER] Koneksi dengan {client_address} ditutup")
            print("[SERVER] Menunggu koneksi berikutnya...")

if __name__ == "__main__":
    try:
        start_server()
    except KeyboardInterrupt:
        print("\n[SERVER] Server dihentikan")
    except Exception as e:
        print(f"[SERVER] Error: {e}")
