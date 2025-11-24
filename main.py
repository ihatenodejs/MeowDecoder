import urllib.request
import base64
import codecs
import re
import random
import string

def generate_random_id(length=16):
    """Generates a random alphanumeric string."""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def decode_keybox():
    url = "https://raw.githubusercontent.com/MeowDump/MeowDump/refs/heads/main/NullVoid/ShockWave.tar"
    
    print(f"[-] Fetching data from {url}...")
    
    try:
        with urllib.request.urlopen(url) as response:
            data = response.read()
            
        current_data = data

        print("[-] Performing 10 rounds of Base64 decoding...")
        for i in range(10):
            try:
                current_data = base64.b64decode(current_data)
            except Exception as e:
                print(f"[!] Error at Base64 iteration {i+1}: {e}")
                break

        print("[-] Performing Hex decoding...")
        try:
            hex_string = current_data.decode('utf-8')
            decoded_hex_bytes = bytes.fromhex(hex_string)
            decoded_text = decoded_hex_bytes.decode('utf-8', errors='ignore')
        except Exception as e:
            print(f"[!] Error during Hex decoding: {e}")
            return

        print("[-] Applying ROT13 decryption...")
        xml_content = codecs.decode(decoded_text, 'rot_13')

        print("[-] Replacing DeviceID...")
        
        random_id = generate_random_id()
        pattern = r'(<Keybox[^>]*DeviceID=")([^"]*)(")'
        
        def replacer(match):
            return f'{match.group(1)}{random_id}{match.group(3)}'
            
        final_output = re.sub(pattern, replacer, xml_content)
        
        filename = "keybox.xml"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(final_output)
            
        print(f"[+] Success! File saved as: {filename}")
        
    except Exception as e:
        print(f"[!] Critical Error: {e}")

if __name__ == "__main__":
    decode_keybox()
