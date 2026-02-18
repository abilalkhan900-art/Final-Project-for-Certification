import os
import hashlib
import requests
import time

SERVER_URL = "http://server:8000"
CLIENTDATA_DIR = "/clientdata"
FILE_PATH = os.path.join(CLIENTDATA_DIR, "random.txt")

def download_file():
    print("Connecting to server...")

    # Ensure directory exists
    os.makedirs(CLIENTDATA_DIR, exist_ok=True)

    # Request file
    response = requests.get(f"{SERVER_URL}/download", stream=True)

    if response.status_code != 200:
        print("Failed to download file")
        return False

    # Save file
    with open(FILE_PATH, "wb") as f:
        for chunk in response.iter_content(chunk_size=1024):
            f.write(chunk)

    # Get checksum from header
    received_checksum = response.headers.get("X-Checksum-SHA256")

    print(f"Received checksum: {received_checksum}")

    return verify_checksum(received_checksum)

def verify_checksum(expected_checksum):
    sha256 = hashlib.sha256()

    with open(FILE_PATH, "rb") as f:
        sha256.update(f.read())

    calculated_checksum = sha256.hexdigest()

    print(f"Calculated checksum: {calculated_checksum}")

    if calculated_checksum == expected_checksum:
        print("✅ File integrity verified successfully!")
        return True
    else:
        print("❌ Checksum mismatch! File corrupted.")
        return False

if __name__ == "__main__":
    # Wait a few seconds for server to start
    time.sleep(5)
    download_file()
