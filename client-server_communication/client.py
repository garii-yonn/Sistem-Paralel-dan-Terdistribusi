import socket

def start_client(host='127.0.0.1', port=5000):
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        print(f"[CLIENT] Menghubungkan ke server {host}:{port}...")
        client_socket.connect((host, port))
        print("[CLIENT] Terhubung ke server!")

        pesan = input("[CLIENT] Masukkan pesan untuk server: ")

        client_socket.send(pesan.encode('utf-8'))
        print("[CLIENT] Pesan terkirim ke server")

        balasan = client_socket.recv(1024).decode('utf-8')
        print(f"[CLIENT] Balasan dari server: {balasan}")
        
    except ConnectionRefusedError:
        print("[CLIENT] Error: Tidak dapat terhubung ke server. Pastikan server sudah berjalan.")
    except Exception as e:
        print(f"[CLIENT] Error: {e}")
    finally:
        client_socket.close()
        print("[CLIENT] Koneksi ditutup")

if __name__ == "__main__":
    try:
        start_client()
    except KeyboardInterrupt:
        print("\n[CLIENT] Program dihentikan")
    except Exception as e:
        print(f"[CLIENT] Error: {e}")