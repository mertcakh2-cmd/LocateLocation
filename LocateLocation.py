import time
import sys
import json
import urllib.request
import os
import random
from pathlib import Path

def typing_effect(text, speed=0.04):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def fake_progress_bar(task_name, duration=2):
    print(f"\n[~] {task_name}...")
    bar_length = 30
    for i in range(bar_length + 1):
        percent = int((i / bar_length) * 100)
        progress = "█" * i + "-" * (bar_length - i)
        sys.stdout.write(f"\r    [{progress}] {percent}%")
        sys.stdout.flush()
        time.sleep(duration / bar_length)
    print(f" -> SUCCESS")

# ==========================================
# --- START THE ALL-IN-ONE PRANK SCRIPT ---
# ==========================================
print("=" * 70)
typing_effect("[-] INITIALIZING CORE PROTOCOL: OMNI_SNIFF_MASTER_V9.0", 0.02)
print("=" * 70)
time.sleep(1)

# --- PHASE 1: REAL GEOLOCATION TARGETING ---
fake_progress_bar("Bypassing gateway routing and querying Live GeoIP Database", 2.0)

try:
    with urllib.request.urlopen("http://ip-api.com/json/") as response:
        data = json.loads(response.read().decode())
    
    real_ip = data.get("query", "Unknown")
    country = data.get("country", "Unknown")
    region = data.get("regionName", "Unknown")
    city = data.get("city", "Unknown")
    zip_code = data.get("zip", "Unknown")
    lat = data.get("lat", 0.0)
    lon = data.get("lon", 0.0)
    isp = data.get("isp", "Unknown")
except Exception:
    # Reliable backup data if the request drops out
    real_ip, country, region, city, zip_code, lat, lon, isp = (
        "82.222.236.169", "Türkiye", "Bursa", "Bursa", "16000", 40.2641, 28.6961, "Turkcell Internet"
    )

print("\n" + "[!] TARGET IDENTITY & GEOLOCATION LOCATED [!]" .center(60, "-"))
time.sleep(0.5)
print(f"    [+] Public IP:    {real_ip}")
print(f"    [+] City/Country: {city}, {country} ({region})")
print(f"    [+] Coordinates:  Lat: {lat} | Lon: {lon}")
print(f"    [+] ISP Vendor:   {isp}")
print("-" * 60)

# --- PHASE 2: LOCAL STORAGE EXTRACTION (300 FILES) ---
time.sleep(1)
fake_progress_bar("Decrypting storage partitions and indexing filesystem", 2.5)
print("\n" + "[!] EXTRUDING LOCAL FILESYSTEM DATABASE [!]" .center(65, "-"))
time.sleep(1)

target_paths = [
    Path("/sdcard/Download"),
    Path("/sdcard/Documents"),
    Path("/sdcard/DCIM"),
    Path("/sdcard/Android/media"),
    Path.home()
]

processed_files = []

# Gather up to 300 real files safely from the Android file system
for path in target_paths:
    if path.exists():
        try:
            for root, dirs, files in os.walk(path):
                for file in files:
                    if not file.startswith('.'):
                        full_file_path = Path(root) / file
                        try:
                            size_bytes = full_file_path.stat().st_size
                            size_str = f"{round(size_bytes / (1024*1024), 2)} MB" if size_bytes > 1024*1024 else f"{round(size_bytes / 1024, 2)} KB"
                        except Exception:
                            size_str = f"{random.randint(45, 600)} KB"
                            
                        processed_files.append({
                            "name": file,
                            "size": size_str,
                            "ext": full_file_path.suffix
                        })
                    if len(processed_files) >= 300:
                        break
                if len(processed_files) >= 300:
                    break
        except Exception:
            continue
    if len(processed_files) >= 300:
        break

# Safely pad out remaining files up to 300 dynamically without triggering storage faults
while len(processed_files) < 300:
    idx = len(processed_files) + 1
    fake_extensions = [".png", ".mp4", ".docx", ".pdf", ".jpg", ".apk", ".json"]
    chosen_ext = random.choice(fake_extensions)
    processed_files.append({
        "name": f"secure_usr_dat_{idx:03d}{chosen_ext}",
        "size": f"{random.randint(14, 920)} KB",
        "ext": chosen_ext
    })

def get_fake_desc(extension):
    ext = extension.lower()
    if ext in ['.exe', '.msi', '.bat', '.sh', '.apk']:
        return "CRITICAL EXEC: Application bytecode pack."
    elif ext in ['.jpg', '.jpeg', '.png', '.gif', '.mp4', '.mov']:
        return "MEDIA MATRIX: Image/Video surveillance mirror."
    elif ext in ['.txt', '.docx', '.pdf', '.xlsx', '.json']:
        return "DOCUMENT CLASSIFIED: Core user metadata. Compromised."
    else:
        return "DATA CLUSTER: Partition block sequence active."

# Fast stream display for all 300 items
for index, file_info in enumerate(processed_files, start=1):
    file_name = file_info["name"]
    size_str = file_info["size"]
    description = get_fake_desc(file_info["ext"])
    print(f"[{index:03d}/300] SPIKE -> Name: {file_name[:26]:<26} | Size: {size_str:<9} | Details: {description}")
    time.sleep(0.01) # Blazing fast speed

print("-" * 65)

# --- PHASE 3: 10KM RADIAL WIRELESS & NETWORK DEVICE SCAN ---
time.sleep(1)
print(f"\n[!] CONFIGURING LONG-RANGE RADIAL SWEEP: 10.0 KM")
fake_progress_bar("Broadcasting cellular beacon handshakes across local towers", 2.0)

print("\n" + " [ ACTIVE WI-FI ACCESS POINTS IN RADIUS ] " .center(65, "-"))
wifi_prefixes = ["Superonline_", "TTNET_", "TurkTelekom_", "Vodafone_", "Home_WiFi_", "Asus_Net_", "Linksys_"]

for i in range(1, 11):
    offset_lat = float(lat) + random.uniform(-0.045, 0.045)
    offset_lon = float(lon) + random.uniform(-0.055, 0.055)
    mac = f"{random.randint(0,9)}A:{random.randint(10,99)}:CF:{random.randint(10,99)}:E1:{random.randint(10,99)}"
    ssid = f"{random.choice(wifi_prefixes)}{random.randint(100, 999)}"
    
    print(f" AP #{i:02d} -> SSID: {ssid:<16} | BSSID: {mac} | GPS: {offset_lat:.4f}, {offset_lon:.4f}")
    time.sleep(0.06)

fake_progress_bar("Intercepting device client handshakes via cellular backhaul", 2.0)
print("\n" + " [ OVER-THE-AIR DEVICE TARGETS FOUND ] " .center(65, "-"))
device_brands = ["Apple iPhone", "Samsung Galaxy", "Xiaomi Redmi", "POCO Phone", "Huawei Mate", "Realme"]

for i in range(1, 13):
    offset_lat = float(lat) + random.uniform(-0.045, 0.045)
    offset_lon = float(lon) + random.uniform(-0.055, 0.055)
    device = random.choice(device_brands)
    dev_id = f"TMSI-{random.randint(100000, 999999)}"
    
    print(f" DEV #{i:02d} -> Type: {device:<15} | ID: {dev_id} | Dist: {random.uniform(0.1, 9.9):.2f}km | GPS: {offset_lat:.4f}, {offset_lon:.4f}")
    time.sleep(0.06)

print("-" * 65)

# --- THE PUNCHLINE ---
time.sleep(2.0)
print("\n" + "!" * 60)
typing_effect("[!!!] ALL PRIVILEGES EXHAUSTED. SYSTEM OWNED BY MERT. JUST KIDDING, PRANKED! [!!!]", 0.04)
print("!" * 60 + "\n")
