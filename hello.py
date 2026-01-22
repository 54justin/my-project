import httpx

def main():
    response = httpx.get("https://www.google.com")
    print(f"連線狀態碼: {response.status_code}")
    print("Hello from uv!")

if __name__ == "__main__":
    main()
