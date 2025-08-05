def format_ip(n):
    """
    Converts a 32-bit integer into an IPv4 address in the format xxx.yyy.zzz.aaa,
    using only the last 4 bytes (each ranging from 0 to 255).
    [ byte1 ] [ byte2 ] [ byte3 ] [ byte4 ]
         ↑         ↑         ↑         ↑
       24-31     16-23      8-15      0-7  ← bit positions
    """
    BYTE_MASK = 255 # int = 11111111 

    #shifting
    byte1 = (n >> 24) & BYTE_MASK  # Get the first (highest) byte, keeping only the last 8 bits, and set everything else to 0 (0-255)
    byte2 = (n >> 16) & BYTE_MASK  # Get the second byte
    byte3 = (n >> 8) & BYTE_MASK   # Get the third byte
    byte4 = n & BYTE_MASK          # Get the fourth (lowest) byte

    return f"{byte1}.{byte2}.{byte3}.{byte4}"

print(format_ip(1))        # expected output: 0.0.0.1
print(format_ip(256))      # expected output: 0.0.1.0
print(format_ip(65535))    # expected output: 0.0.255.255




