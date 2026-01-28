import secrets

def random_eth_address():
    # 生成 20 字节（160 bit）随机数
    return "0x" + secrets.token_hex(20)

def generate_addresses(n=100):
    return [f"\"{random_eth_address()}\"" for _ in range(n)]

if __name__ == "__main__":
    addresses = generate_addresses(100)
    print("[")
    for addr in addresses:
        print(f"{addr},")
    print("]")


