import json
import os
from typing import List, Dict

DATA_FILE = "data.json"


def load_players() -> List[Dict]:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_players(players: List[Dict]):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(players, f, ensure_ascii=False, indent=2)


def calculate_stats(player: Dict) -> None:
    player["diem_thanh_tich"] = player["ban_thang"] * 2 + player["kien_tao"]
    if player["diem_thanh_tich"] > 40:
        player["danh_hieu"] = "Vàng"
    elif player["diem_thanh_tich"] > 20:
        player["danh_hieu"] = "Bạc"
    else:
        player["danh_hieu"] = "Đồng"


def input_non_negative_int(prompt: str) -> int:
    while True:
        value = input(prompt).strip()
        if not value.isdigit():
            print("Giá trị phải là số nguyên không âm. Vui lòng thử lại.")
            continue
        return int(value)


def find_player(players: List[Dict], code: str):
    for player in players:
        if player["ma_ct"].lower() == code.lower():
            return player
    return None


def display_players(players: List[Dict]):
    if not players:
        print("Danh sách cầu thủ trống.")
        return
    header = ["Mã CT", "Tên CT", "Số trận", "Bàn thắng", "Kiến tạo", "Điểm", "Danh hiệu"]
    print(" | ".join(header))
    print("-" * 70)
    for p in players:
        print(
            f"{p['ma_ct']:<6} | {p['ten_ct']:<20} | {p['so_tran']:<8} | {p['ban_thang']:<9} | {p['kien_tao']:<8} | {p['diem_thanh_tich']:<5} | {p['danh_hieu']}"
        )


def add_player(players: List[Dict]):
    code = input("Nhập Mã CT: ").strip()
    if not code:
        print("Mã CT không được bỏ trống.")
        return
    if find_player(players, code):
        print("Mã CT đã tồn tại. Vui lòng nhập mã khác.")
        return

    name = input("Nhập Tên CT: ").strip()
    if not name:
        print("Tên CT không được bỏ trống.")
        return

    so_tran = input_non_negative_int("Nhập Số trận: ")
    ban_thang = input_non_negative_int("Nhập Bàn thắng: ")
    kien_tao = input_non_negative_int("Nhập Kiến tạo: ")

    player = {
        "ma_ct": code,
        "ten_ct": name,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": 0,
        "danh_hieu": "",
    }
    calculate_stats(player)
    players.append(player)
    save_players(players)
    print("Thêm cầu thủ thành công.")


def update_player(players: List[Dict]):
    code = input("Nhập Mã CT cần cập nhật: ").strip()
    player = find_player(players, code)
    if not player:
        print("Không tìm thấy cầu thủ với mã này.")
        return

    print("Nhập thông tin mới (nhấn Enter để giữ giá trị hiện tại):")
    name = input(f"Tên CT [{player['ten_ct']}]: ").strip()
    if name:
        player["ten_ct"] = name

    so_tran_input = input(f"Số trận [{player['so_tran']}]: ").strip()
    if so_tran_input:
        if so_tran_input.isdigit():
            player["so_tran"] = int(so_tran_input)
        else:
            print("Số trận không hợp lệ. Giữ nguyên giá trị cũ.")

    ban_thang_input = input(f"Bàn thắng [{player['ban_thang']}]: ").strip()
    if ban_thang_input:
        if ban_thang_input.isdigit():
            player["ban_thang"] = int(ban_thang_input)
        else:
            print("Bàn thắng không hợp lệ. Giữ nguyên giá trị cũ.")

    kien_tao_input = input(f"Kiến tạo [{player['kien_tao']}]: ").strip()
    if kien_tao_input:
        if kien_tao_input.isdigit():
            player["kien_tao"] = int(kien_tao_input)
        else:
            print("Kiến tạo không hợp lệ. Giữ nguyên giá trị cũ.")

    calculate_stats(player)
    save_players(players)
    print("Cập nhật cầu thủ thành công.")


def delete_player(players: List[Dict]):
    code = input("Nhập Mã CT cần xóa: ").strip()
    player = find_player(players, code)
    if not player:
        print("Không tìm thấy cầu thủ với mã này.")
        return

    confirm = input("Bạn có chắc muốn xóa? (y/n): ").strip().lower()
    if confirm == "y":
        players.remove(player)
        save_players(players)
        print("Xóa cầu thủ thành công.")
    else:
        print("Hủy xóa.")


def search_player(players: List[Dict]):
    keyword = input("Nhập Tên cầu thủ hoặc Mã cầu thủ: ").strip().lower()
    if not keyword:
        print("Không được để trống từ khóa tìm kiếm.")
        return

    results = [p for p in players if keyword in p["ten_ct"].lower() or keyword == p["ma_ct"].lower()]
    if not results:
        print("Không tìm thấy cầu thủ phù hợp.")
        return
    display_players(results)


def sort_players(players: List[Dict]):
    print("1. Sắp xếp theo Điểm thành tích giảm dần")
    print("2. Sắp xếp theo Bàn thắng giảm dần")
    choice = input("Chọn tùy chọn: ").strip()
    if choice == "1":
        sorted_list = sorted(players, key=lambda p: p["diem_thanh_tich"], reverse=True)
    elif choice == "2":
        sorted_list = sorted(players, key=lambda p: p["ban_thang"], reverse=True)
    else:
        print("Tùy chọn không hợp lệ.")
        return
    display_players(sorted_list)


def stats_by_title(players: List[Dict]):
    count = {"Vàng": 0, "Bạc": 0, "Đồng": 0}
    for p in players:
        if p["danh_hieu"] in count:
            count[p["danh_hieu"]] += 1
    print("Thống kê số lượng cầu thủ theo danh hiệu:")
    for title, value in count.items():
        print(f"{title}: {value}")


def show_extreme_titles(players: List[Dict]):
    if not players:
        print("Danh sách cầu thủ trống.")
        return
    max_titles = max(p["danh_hieu"] for p in players)
    min_titles = min(p["danh_hieu"] for p in players)
    print("Cầu thủ có nhiều danh hiệu nhất:")
    display_players([p for p in players if p["danh_hieu"] == max_titles])
    print("\nCầu thủ có ít danh hiệu nhất:")
    display_players([p for p in players if p["danh_hieu"] == min_titles])


def main():
    players = load_players()
    for player in players:
        calculate_stats(player)

    while True:
        print("\n--- QUẢN LÝ CẦU THỦ BÓNG ĐÁ ---")
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm mới cầu thủ")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xóa cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Sắp xếp danh sách cầu thủ")
        print("7. Thống kê cầu thủ theo danh hiệu")
        print("8. Thống kê số lượng cầu thủ theo danh hiệu")
        print("9. Hiển thị cầu thủ có nhiều danh hiệu và ít danh hiệu nhất")
        print("10. Thoát")
        choice = input("Chọn chức năng (1-10): ").strip()

        if choice == "1":
            display_players(players)
        elif choice == "2":
            add_player(players)
        elif choice == "3":
            update_player(players)
        elif choice == "4":
            delete_player(players)
        elif choice == "5":
            search_player(players)
        elif choice == "6":
            sort_players(players)
        elif choice == "7":
            stats_by_title(players)
        elif choice == "8":
            stats_by_title(players)
        elif choice == "9":
            show_extreme_titles(players)
        elif choice == "10":
            print("Thoát chương trình.")
            break
        else:
            print("Chọn chức năng không hợp lệ. Vui lòng thử lại.")


if __name__ == "__main__":
    main()
