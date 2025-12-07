import re
from collections import defaultdict
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import os, base64



firewall_rules = []

def add_rule(action, ip, port, protocol):
    rule = {"action": action, "ip": ip, "port": port, "protocol": protocol}
    firewall_rules.append(rule)
    print(f"[FIREWALL] Rule added: {rule}")

def check_traffic(ip, port, protocol):
    for rule in firewall_rules:
        if rule["ip"] == ip and rule["port"] == port and rule["protocol"] == protocol:
            return f"Traffic {action_to_text(rule['action'])} by firewall"
    return "Traffic allowed (no rule matched)"

def action_to_text(action):
    return "BLOCKED" if action == "deny" else "ALLOWED"



def generate_key():
    return os.urandom(32)  # 256-bit key

def encrypt(message, key):
    iv = os.urandom(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(pad(message.encode(), AES.block_size))
    return base64.b64encode(iv + encrypted).decode()

def decrypt(ciphertext, key):
    raw = base64.b64decode(ciphertext)
    iv = raw[:16]
    encrypted = raw[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(encrypted), AES.block_size)
    return decrypted.decode()




failed_logins = defaultdict(int)

def log_login_attempt(username, success):
    if success:
        print(f"[LOGIN] Success for user: {username}")
    else:
        failed_logins[username] += 1
        print(f"[LOGIN] Failed attempt #{failed_logins[username]} for {username}")

def detect_intrusion():
    alerts = []
    for user, fails in failed_logins.items():
        if fails >= 3:
            alerts.append(f"[ALERT] Possible brute-force attack on user '{user}'")

    if not alerts:
        return "No intrusions detected."

    return "\n".join(alerts)




print("\n FIREWALL TEST ")
add_rule("allow", "192.168.1.10", 80, "tcp")
add_rule("allow", "10.0.0.5", 443, "tcp")
add_rule("allow", "172.16.0.8", 22, "tcp") 
add_rule("deny", "192.168.1.15", 53, "udp")


print(check_traffic("10.0.0.5", 443, "tcp"))
print(check_traffic("172.16.0.8", 22, "tcp"))
print(check_traffic("192.168.1.15", 53, "udp"))


print("\n--- ENCRYPTION TEST ---")
key = generate_key()
cipher = encrypt("Hello Security", key)
print("Encrypted:", cipher)
print("Decrypted:", decrypt(cipher, key))

print("\n--- INTRUSION DETECTION TEST ---")
log_login_attempt("admin", False)
log_login_attempt("admin", False)
log_login_attempt("admin", False)
print(detect_intrusion())
