
import socket

def check_port(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)

        result = s.connect_ex((host, port))

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: CLOSED")

        s.close()

    except socket.gaierror:
        print("Invalid hostname")

    except Exception as e:
        print("Error:", e)


print("===== PORT STATUS CHECKER =====")

host = input("Enter hostname: ")

try:
    socket.gethostbyname(host)

    port_input = input("Enter port or range (example: 80 or 20-25): ")

    if "-" in port_input:
        start, end = map(int, port_input.split("-"))

        if start < 1 or end > 65535 or start > end:
            print("Invalid port range")

        elif end - start + 1 > 100:
            print("Maximum 100 ports allowed")

        else:
            for port in range(start, end + 1):
                check_port(host, port)

    else:
        port = int(port_input)

        if port < 1 or port > 65535:
            print("Invalid port number")
        else:
            check_port(host, port)

except socket.gaierror:
    print("Invalid hostname")

except ValueError:
    print("Enter a valid port number")

except Exception as e:
    print("Error:", e)
    
print("\n--- Common Port Information ---")
print("Port 22  : SSH")
print("Port 80  : HTTP")
print("Port 443 : HTTPS")