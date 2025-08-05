def ip_to_int(ip_str):
    """
    Converts an IPv4 string (e.g. "192.168.1.1") into a 32-bit integer.
    Each group in the IP is a byte (8 bits), and we shift + combine them.
    (The exact opposite of task 1)
    """
    parts = list(map(int, ip_str.split('.')))  # get a list of all the values from all 4 cells of the ip
    
    return (parts[0] << 24) | (parts[1] << 16) | (parts[2] << 8) | parts[3]

print(ip_to_int("255.255.255.255"))  # expected output: 4294967295
print(ip_to_int("0.0.0.1"))          # expected output: 1
print(ip_to_int("0.0.1.1"))          # expected output: 257
print(ip_to_int("192.168.1.1"))      # expected output: 3232235777
