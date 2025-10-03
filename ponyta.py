import random

def generate_ip_add():
    return f"192.168.1.{random.randint(0, 20)}"

def check_rule(ip, rules):
    for rule_ip, action in rules.items():
        if ip == rule_ip:
            return action
    return "allow"

def main():
    rules = {
        "192.168.1.4": "block",
        "192.168.1.6": "block",
        "192.168.1.5": "block",
        "192.168.1.12": "block",
        "192.168.1.11": "block"
    }
    for _ in range(15):
        ip_address = generate_ip_add()
        action = check_rule(ip_address, rules)
        rand_id = random.randint(0, 9999)
        print(f"IP: {ip_address}, Action: {action}, ID: {rand_id}")

if __name__ == "__main__":
    main()
