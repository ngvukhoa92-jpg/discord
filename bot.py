import requests
import time
import os
import re
import threading
import random
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from colorama import init
from pystyle import Colorate, Colors

init(autoreset=True)

def show_author():
    os.system('cls' if os.name == 'nt' else 'clear')
    banner = r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠇⠀⢠⡏⠀⠀⢀⡔⠉⠀⢈⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠩⠤⣄⣼⠁⠀⣠⠟⠀⠀⣠⠏⠀⠀⢀⣀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⢀⣀⣀⣀⣀⣀⣀⣀⠀⠀⠀⠁⠀⠀⠣⣤⣀⡼⠃⠀⢀⡴⠋⠈⠳⡄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣴⣶⣿⡿⠿⠿⠟⠛⠛⠛⠛⠿⠿⣿⣿⣶⣤⣄⠀⠀⠀⠉⠀⢀⡴⠋⠀⠀⣠⠞⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⣾⣿⠿⠋⠉⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠻⢿⣿⣶⣄⠀⠀⠳⣄⠀⣠⠞⢁⡠⢶⡄⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣾⣿⠿⠋⠀⠀⢀⣴⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠑⢤⡈⠛⢿⣿⣦⡀⠈⠛⢡⠚⠃⠀⠀⢹⡆⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⣿⠟⠁⠀⠀⠀⢀⣾⠃⠀⠀⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⢻⡆⠀⠀⢻⣦⠀⠙⢿⣿⣦⡀⠈⢶⣀⡴⠞⠋⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣠⣿⡿⠃⠀⠀⠀⠀⢀⣾⡇⢀⡄⠀⢸⡇⠀⠀⠀⠀⠀⠀⣀⠀⢸⣷⡀⠀⠀⠹⣷⡀⠀⠙⢿⣷⡀⠀⠉⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣰⣿⡟⠀⠀⠀⠀⠀⠀⣾⣿⠃⣼⡇⠀⢸⡇⠀⠀⠀⠀⠀⠀⣿⠀⢸⣿⣷⡀⠀⢀⣾⣿⡤⠐⠊⢻⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢠⣿⣿⣼⡇⠀⠀⠀⠀⢠⣿⠉⢠⣿⠧⠀⣸⣇⣠⡄⠀⠀⠀⠀⣿⠠⢸⡟⠹⣿⡍⠉⣿⣿⣧⠀⠀⠀⠻⣿⣶⣄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢸⣿⣿⡟⠀⠀⠀⠀⠀⣼⡏⢠⡿⣿⣦⣤⣿⡿⣿⡇⠀⠀⠀⢸⡿⠻⣿⣧⣤⣼⣿⡄⢸⡿⣿⡇⠀⠀⢠⣌⠛⢿⣿⣶⣤⣤⣄⡀
⠀⠀⠀⣀⣤⣿⣿⠟⣀⠀⠀⠀⠀⠀⣿⢃⣿⠇⢿⣯⣿⣿⣇⣿⠁⠀⠀⠀⣾⡇⢸⣿⠃⠉⠁⠸⣿⣼⡇⢻⡇⠀⠀⠀⢿⣷⣶⣬⣭⣿⣿⣿⠇
⣾⣿⣿⣿⣿⣻⣥⣾⡇⠀⠀⠀⠀⠀⣿⣿⠇⠀⠘⠿⠋⠻⠿⠿⠶⠶⠾⠿⠿⠍⢛⣧⣰⠶⢀⣀⣼⣿⣴⡸⣿⠀⠀⠀⠸⣿⣿⣿⠉⠛⠉⠀⠀
⠘⠛⠿⠿⢿⣿⠉⣿⠁⠀⠀⠀⠀⢀⣿⡿⣶⣶⣶⣤⣤⣤⣀⣀⠀⠀⠀⠀⠀⠀⢀⣭⣶⣿⡿⠟⠋⠉⠀⠀⣿⠀⡀⡀⠀⣿⣿⣿⡆⠀⠀⠀⠀
⠀⠀⠀⠀⣼⣿⠀⣿⠀⠀⠸⠀⠀⠸⣿⠇⠀⠀⣈⣩⣭⣿⡿⠟⠃⠀⠀⠀⠀⠀⠙⠛⠛⠛⠛⠻⠿⠷⠆⠀⣯⠀⠇⡇⠀⣿⡏⣿⣧⠀⠀⠀⠀
⠀⠀⠀⠀⢿⣿⡀⣿⡆⠀⠀⠀⠀⠀⣿⠰⠿⠿⠛⠋⠉⠀⠀⢀⣴⣶⣶⣶⣶⣶⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣧⠀⠀⠀⣿⡇⣿⣿⠀⠀⠀⠀
⠀⠀⠀⠀⢸⣿⡇⢻⣇⠀⠘⣰⡀⠀⣿⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⢸⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⠀⠀⠀⣿⣧⣿⡿⠀⠀⠀⠀
⠀⠀⠀⠀⠈⣿⣧⢸⣿⡀⠀⡿⣧⠀⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⣿⡄⠀⠀⠀⣼⡇⠀⠀⠀⠀⠀⠀⢀⣤⣾⡟⢡⣶⠀⢠⣿⣿⣿⠃⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠹⣿⣿⣿⣷⠀⠇⢹⣷⡸⣿⣶⣦⣄⣀⡀⠀⠀⠀⣿⡇⠀⠀⢠⣿⠁⣀⣀⣠⣤⣶⣾⡿⢿⣿⡇⣼⣿⢀⣿⣿⠿⠏⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⠛⠛⣿⣷⣴⠀⢹⣿⣿⣿⡟⠿⠿⣿⣿⣿⣿⣾⣷⣶⣿⣿⣿⣿⡿⠿⠟⠛⠋⠉⠀⢸⣿⣿⣿⣿⣾⣿⠃⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢿⣿⣦⣘⣿⡿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠛⠛⠻⠿⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠻⣿⣿⣿⠈⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀"""
    print(Colorate.Horizontal(Colors.blue_to_cyan, banner, 1))

def clear_files():
    files = ["live_tokens.txt", "live_full.txt", "dead_tokens.txt", 
             "verify_tokens.txt", "jointokens.txt", "chuajointokens.txt", 
             "tokensngam.txt", "tokens_moi.txt"] # Thêm tokens_moi.txt ở đây
    for file in files:
        try:
            if os.path.exists(file):
                os.remove(file)
        except:
            pass

def load_tokens():
    if not os.path.exists("tokens.txt"):
        open("tokens.txt", "w").close()
        return []
    with open("tokens.txt", "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
    seen = set()
    return [x for x in lines if not (x in seen or seen.add(x))]

def save(filename, content_list):
    with open(filename, "a", encoding="utf-8") as f:
        for item in content_list:
            f.write(item + "\n")

def get_account_age(user_id):
    try:
        timestamp = ((int(user_id) >> 22) + 1420070400000) / 1000
        creation_date = datetime.fromtimestamp(timestamp)
        age_days = (datetime.now() - creation_date).days
        return age_days, creation_date.strftime("%d/%m/%Y")
    except:
        return 0, "Unknown"

def get_token_status(token, session):
    clean_token = token.split('|')[0].strip()
    headers = {
        "Authorization": clean_token,
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        time.sleep(random.uniform(0.05, 0.15))
        response = session.get("https://discord.com/api/v10/users/@me", headers=headers, timeout=10)
        if response.status_code == 429:
            retry_after = response.json().get("retry_after", 2)
            time.sleep(retry_after)
            return get_token_status(token, session)
        
        if response.status_code == 200:
            res_json = response.json()
            user_id = res_json.get('id')
            username = res_json.get('username')
            display_name = res_json.get('global_name') or username
            user_info = f"{display_name} | {username}"
            if res_json.get('email') and not res_json.get('verified'):
                return "VERIFY MAIL", user_info, user_id
            try:
                time.sleep(random.uniform(0.05, 0.1))
                s_r = session.get("https://discord.com/api/v10/users/@me/settings", headers=headers, timeout=5)
                if s_r.status_code == 403:
                    return "VERIFY PHONE", user_info, user_id
            except:
                pass
            return "LIVE", user_info, user_id
        elif response.status_code == 401:
            return "DEAD", "Token die", None
        elif response.status_code == 403:
            res_json = response.json()
            if res_json.get('code') == 40002:
                return "VERIFY PHONE", "Checkpoint", None
            return "VERIFY MAIL", "Restricted 403", None
        return "DEAD", f"Error {response.status_code}", None
    except:
        return "DEAD", "Connection Error", None

def check_live_die(lines):
    print(Colorate.Horizontal(Colors.cyan_to_blue, f"\n--- ĐANG KIỂM TRA {len(lines)} DÒNG ---\n", 1))
    live_count, verify_count, dead_count = 0, 0, 0
    lock = threading.Lock()
    total = len(lines)
    processed = 0
    session_local = threading.local()
    
    def get_session():
        if not hasattr(session_local, 'session'):
            session_local.session = requests.Session()
        return session_local.session

    def worker(original_line):
        nonlocal processed, live_count, verify_count, dead_count
        token_only = original_line.split('|')[0].strip()
        session = get_session()
        status, details, user_id = get_token_status(original_line, session)
        now = datetime.now().strftime("%H:%M:%S")
        with lock:
            processed += 1
            prefix = f"{now} | {processed}/{total}"
            token_display = f"{token_only[:20]}..."
            if status == "LIVE":
                live_count += 1
                save("live_tokens.txt", [token_only])
                save("live_full.txt", [original_line])
                print(Colorate.Horizontal(Colors.green_to_white, f"[{prefix}] [LIVE]   | {token_display} | {details}", 1))
            elif "VERIFY" in status:
                verify_count += 1
                save("verify_tokens.txt", [token_only])
                print(Colorate.Horizontal(Colors.yellow_to_red, f"[{prefix}] [VERIFY] | {token_display} | {details}", 1))
            else:
                dead_count += 1
                save("dead_tokens.txt", [token_only])
                print(Colorate.Horizontal(Colors.red_to_white, f"[{prefix}] [DEAD]   | {token_display} | {details}", 1))

    with ThreadPoolExecutor(max_workers=20) as executor:
        executor.map(worker, lines)
    print(Colorate.Horizontal(Colors.cyan_to_blue, f"\n--- KẾT QUẢ ---", 1))
    print(Colorate.Horizontal(Colors.green_to_white, f"LIVE: {live_count} ", 1) + "| " + 
          Colorate.Horizontal(Colors.blue_to_cyan, f"VERIFY: {verify_count} ", 1) + "| " + 
          Colorate.Horizontal(Colors.red_to_white, f"DIE: {dead_count}", 1))

def check_join(lines):
    guild_id = input(Colorate.Horizontal(Colors.yellow_to_red, "Nhập ID server: ", 1)).strip()
    print(Colorate.Horizontal(Colors.cyan_to_blue, "\n--- ĐANG KIỂM TRA JOIN ---\n", 1))
    joined_count, failed_count = 0, 0
    lock = threading.Lock()
    total = len(lines)
    processed = 0
    session_local = threading.local()
    
    def get_session():
        if not hasattr(session_local, 'session'):
            session_local.session = requests.Session()
        return session_local.session

    def worker(line):
        nonlocal processed, joined_count, failed_count
        token = line.split('|')[0].strip()
        headers = {"Authorization": token}
        session = get_session()
        status = "FAILED"
        try:
            time.sleep(random.uniform(0.05, 0.15))
            res = session.get(f"https://discord.com/api/v10/users/@me/guilds/{guild_id}/member", headers=headers, timeout=10)
            if res.status_code == 200:
                status = "SUCCESS"
            elif res.status_code == 429:
                retry_after = res.json().get("retry_after", 2)
                time.sleep(retry_after)
                return worker(line)
        except:
            status = "ERROR"
        now = datetime.now().strftime("%H:%M:%S")
        with lock:
            processed += 1
            prefix = f"{now} | {processed}/{total}"
            if status == "SUCCESS":
                joined_count += 1
                save("jointokens.txt", [token])
                print(Colorate.Horizontal(Colors.green_to_white, f"[{prefix}] [SUCCESS] {token[:25]}...", 1))
            else:
                failed_count += 1
                save("chuajointokens.txt", [token])
                print(Colorate.Horizontal(Colors.red_to_white, f"[{prefix}] [{status}]  {token[:25]}...", 1))

    with ThreadPoolExecutor(max_workers=20) as executor:
        executor.map(worker, lines)
    print(Colorate.Horizontal(Colors.cyan_to_blue, f"\n Hoàn tất: {joined_count} SUCCESS | {failed_count} FAILED", 1))

def filter_tokens():
    input_file = "tokens.txt"
    output_file = "done.txt"
    if not os.path.exists(input_file): return
    with open(input_file, "r", encoding="utf-8") as f:
        data = f.read()
    pattern = re.compile(r'\b[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\b')
    tokens = list(dict.fromkeys(pattern.findall(data)))
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(tokens))
    print(Colorate.Horizontal(Colors.green_to_white, f"\n Đã lọc xong {len(tokens)} token vào {output_file}", 1))

def check_ngam(lines):
    print(Colorate.Horizontal(Colors.cyan_to_blue, f"\n--- ĐANG CHECK NGÂM  ---\n", 1))
    ngam_count = 0
    moi_count = 0 # Biến đếm token mới
    total = len(lines)
    processed = 0
    lock = threading.Lock()
    session_local = threading.local()
    
    def get_session():
        if not hasattr(session_local, 'session'):
            session_local.session = requests.Session()
        return session_local.session

    def worker(original_line):
        nonlocal processed, ngam_count, moi_count
        session = get_session()
        status, details, user_id = get_token_status(original_line, session)
        with lock:
            processed += 1
            prefix = f"{processed}/{total}"
            token_display = original_line.split('|')[0][:20]
            
            if status == "LIVE" and user_id:
                age_days, create_at = get_account_age(user_id)
                if age_days >= 7:
                    ngam_count += 1
                    save("tokensngam.txt", [original_line])
                    print(Colorate.Horizontal(Colors.green_to_white, f"[{prefix}] [NGÂM] {token_display}... | {age_days} ngày", 1))
                else:
                    # LƯU CÁC CON CHƯA ĐỦ NGÀY VÀO ĐÂY
                    moi_count += 1
                    save("tokens_moi.txt", [original_line])
                    print(Colorate.Horizontal(Colors.white_to_blue, f"[{prefix}] [NEW]  {token_display}... | {age_days} ngày", 1))
            else:
                print(Colorate.Horizontal(Colors.red_to_white, f"[{prefix}] [SKIP] {token_display}... | {status}", 1))

    with ThreadPoolExecutor(max_workers=20) as executor:
        executor.map(worker, lines)
        
    print(Colorate.Horizontal(Colors.cyan_to_blue, f"\n Hoàn tất!", 1))
    print(Colorate.Horizontal(Colors.green_to_white, f" - Đã lọc {ngam_count} token NGÂM vào tokensngam.txt", 1))
    print(Colorate.Horizontal(Colors.blue_to_cyan, f" - Đã lọc {moi_count} token MỚI vào tokens_moi.txt", 1))

def main():
    while True:
        show_author()
        print(Colorate.Horizontal(Colors.white_to_blue, "1. Check Token Live", 1))
        print(Colorate.Horizontal(Colors.white_to_blue, "2. Check Token Join", 1))
        print(Colorate.Horizontal(Colors.white_to_blue, "3. Lọc Token", 1))
        print(Colorate.Horizontal(Colors.white_to_blue, "4. Check Token Ngâm", 1))
        print(Colorate.Horizontal(Colors.white_to_blue, "0. Thoát", 1))
        choice = input(Colorate.Horizontal(Colors.cyan_to_blue, "\nChọn chức năng : ", 1)).strip()
        if choice == "1":
            clear_files()
            lines = load_tokens()
            if lines: check_live_die(lines)
        elif choice == "2":
            clear_files()
            lines = load_tokens()
            if lines: check_join(lines)
        elif choice == "3":
            filter_tokens()
        elif choice == "4":
            lines = load_tokens()
            if lines: check_ngam(lines)
        elif choice == "0":
            break
        input(Colorate.Horizontal(Colors.cyan_to_blue, "\nNhấn Enter để quay lại menu...", 1))

if __name__ == "__main__":
    main()