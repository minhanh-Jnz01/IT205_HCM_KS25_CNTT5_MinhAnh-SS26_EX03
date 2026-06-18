"""
===========================
PHÂN TÍCH THIẾT KẾ GIẢI PHÁP
===========================

1. Sơ đồ cấu trúc kế thừa

            ABC
             |
         Champion
             |
      ----------------
      |              |
   Warrior         Mage

- Champion là lớp trừu tượng (Abstract Base Class).
- Warrior và Mage kế thừa từ Champion.
- Các lớp con được tái sử dụng các thuộc tính chung như:
    + champion_id
    + name
    + base_hp
    + base_atk
- Mỗi lớp con sẽ tự xây dựng cách tính sát thương kỹ năng riêng thông qua
  việc ghi đè phương thức calculate_skill_damage().

2. Phân tích tính đa hình (Polymorphism)

Hàm calculate_skill_damage() được khai báo là phương thức trừu tượng trong
Champion và bắt buộc các lớp con phải tự định nghĩa lại.

Ví dụ:
- Warrior:
    damage = base_atk * 2 + shield_bonus

- Mage:
    damage = base_atk * ability_power

Mặc dù cùng sử dụng tên hàm calculate_skill_damage(), nhưng khi gọi trên
các đối tượng khác nhau thì kết quả được tính theo công thức riêng của từng hệ.

Ví dụ:

for champion in champion_pool:
    print(champion.calculate_skill_damage())

Python sẽ tự động gọi đúng phiên bản hàm tương ứng với kiểu đối tượng thực tế.

Lợi ích:
- Dễ mở rộng hệ thống.
- Nếu sau này Studio muốn thêm Assassin, Ranger hoặc các hệ mới thì chỉ cần
  tạo lớp kế thừa Champion và ghi đè calculate_skill_damage().
- Các chức năng hiện tại không cần sửa đổi vì đều làm việc thông qua lớp cha.

3. Phân tích nạp chồng toán tử (__add__)

Phương thức __add__ được xây dựng để hỗ trợ:

- Cộng hai quân cờ với nhau:
    champion1 + champion2

- Cộng quân cờ với một số:
    champion + 100
    100 + champion

Điều này giúp việc tính tổng chiến lực đội hình trở nên đơn giản.

Ví dụ:

total_power = 0

for champion in team:
    total_power += champion

Lần lặp đầu tiên thực chất là:

0 + champion

Do toán hạng bên trái là số nguyên nên Python sẽ gọi __radd__()
của đối tượng champion.

Sau đó __radd__ chuyển tiếp sang __add__ để thực hiện:

0 + champion.get_combat_power()

Nhờ vậy chương trình có thể cộng dồn chiến lực từ giá trị ban đầu bằng 0
mà không phát sinh lỗi kiểu dữ liệu.

Kết quả:
- Việc tính tổng chiến lực đội hình trở nên trực quan.
- Có thể sử dụng toán tử + giống như cộng các số thông thường.
"""


from abc import ABC, abstractmethod


class Champion(ABC):
    """
    Lớp trừu tượng đại diện cho một quân cờ.
    """

    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name

        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """
        Tính sát thương kỹ năng.
        """
        pass

    def get_combat_power(self):
        """
        Tính chiến lực.
        """
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()

        if isinstance(other, (int, float)):
            return self.get_combat_power() + other

        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() > other.get_combat_power()

        return NotImplemented


class Warrior(Champion):
    """
    Tướng hệ Warrior.
    """

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        shield_bonus
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    """
    Tướng hệ Mage.
    """

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        ability_power
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power


def find_champion(champion_pool, champion_id):
    """
    Tìm tướng theo mã.
    """
    for champion in champion_pool:
        if champion.champion_id.upper() == champion_id.upper():
            return champion

    return None


def display_champions(champion_pool):
    """
    Hiển thị danh sách tướng.
    """
    print("\n--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")

    print(
        f"{'Mã':<8} | "
        f"{'Tên tướng':<20} | "
        f"{'Hệ':<10} | "
        f"{'HP':<6} | "
        f"{'ATK':<6} | "
        f"{'Chỉ số riêng':<20} | "
        f"{'Chiến lực':<10}"
    )

    print("-" * 110)

    for champion in champion_pool:

        if isinstance(champion, Warrior):
            role = "Warrior"
            stat = f"Armor: {champion.shield_bonus}"

        else:
            role = "Mage"
            stat = f"Mana: {champion.ability_power}"

        print(
            f"{champion.champion_id:<8} | "
            f"{champion.name:<20} | "
            f"{role:<10} | "
            f"{champion.base_hp:<6} | "
            f"{champion.base_atk:<6} | "
            f"{stat:<20} | "
            f"{champion.get_combat_power():.0f}"
        )

    print("-" * 110)


def input_int(message):
    """
    Nhập số nguyên có xử lý lỗi.
    """
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Dữ liệu không hợp lệ!")


def input_float(message):
    """
    Nhập số thực có xử lý lỗi.
    """
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Dữ liệu không hợp lệ!")


def add_champion(champion_pool):
    """
    Thêm quân cờ mới.
    """
    print("\n1. Warrior")
    print("2. Mage")

    choice = input("Chọn hệ: ")

    champion_id = input("Nhập mã tướng: ").strip()

    if find_champion(champion_pool, champion_id):
        print("Mã tướng đã tồn tại!")
        return

    name = input("Nhập tên tướng: ")

    hp = input_int("Nhập HP: ")
    atk = input_int("Nhập ATK: ")

    if choice == "1":

        armor = input_int("Nhập Armor: ")

        champion = Warrior(
            champion_id,
            name,
            hp,
            atk,
            armor
        )

        champion_pool.append(champion)

        print("\nThêm Warrior thành công!")

    elif choice == "2":

        ap = input_float("Nhập Ability Power: ")

        champion = Mage(
            champion_id,
            name,
            hp,
            atk,
            ap
        )

        champion_pool.append(champion)

        print("\nThêm Mage thành công!")

    else:
        print("Lựa chọn không hợp lệ!")
        return

    print(
        f"Mã: {champion.champion_id} | "
        f"Tên: {champion.name} | "
        f"Chiến lực: {champion.get_combat_power():.0f}"
    )


def compare_champions(champion_pool):
    """
    So sánh 2 quân cờ.
    """
    print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")

    id1 = input("Nhập mã tướng thứ nhất: ")
    id2 = input("Nhập mã tướng thứ hai: ")

    champion1 = find_champion(champion_pool, id1)
    champion2 = find_champion(champion_pool, id2)

    if not champion1:
        print(f"Mã tướng {id1} không hợp lệ!")
        return

    if not champion2:
        print(f"Mã tướng {id2} không hợp lệ!")
        return

    print(
        f"{champion1.champion_id} - "
        f"{champion1.name} | "
        f"Chiến lực: "
        f"{champion1.get_combat_power():.0f}"
    )

    print(
        f"{champion2.champion_id} - "
        f"{champion2.name} | "
        f"Chiến lực: "
        f"{champion2.get_combat_power():.0f}"
    )

    if champion1 > champion2:
        print(
            f"Kết quả: {champion1.name} mạnh hơn "
            f"{champion2.name}"
        )
    else:
        print(
            f"Kết quả: {champion2.name} mạnh hơn "
            f"{champion1.name}"
        )


def calculate_team_power(champion_pool):
    """
    Tính tổng chiến lực đội hình.
    """
    print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH ---")

    ids = input(
        "Nhập danh sách mã tướng: "
    ).split(",")

    total_power = 0
    index = 1

    for champion_id in ids:

        champion_id = champion_id.strip()

        champion = find_champion(
            champion_pool,
            champion_id
        )

        if champion is None:
            print(
                f"Mã tướng {champion_id} "
                f"không hợp lệ, bỏ qua!"
            )
            continue

        print(
            f"{index}. "
            f"{champion.champion_id} - "
            f"{champion.name} | "
            f"Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

        total_power += champion
        index += 1

    print(
        f"\nTổng chiến lực đội hình: "
        f"{total_power:.0f}"
    )


def create_default_data():
    """
    Tạo dữ liệu ban đầu.
    """
    return [
        Warrior(
            "WAR01",
            "Rikkei Knight",
            1200,
            300,
            150
        ),
        Warrior(
            "WAR02",
            "Steel Guardian",
            1500,
            250,
            200
        ),
        Mage(
            "MAG01",
            "Rikkei Wizard",
            800,
            500,
            2.0
        )
    ]


def display_menu():
    """
    Hiển thị menu.
    """
    print("\n===== RIKKEI RPG =====")
    print("1. Hiển thị bể tướng")
    print("2. Thêm quân cờ")
    print("3. So sánh quân cờ")
    print("4. Tính chiến lực đội hình")
    print("5. Thoát")


def main():
    """
    Hàm điều khiển chương trình.
    """
    champion_pool = create_default_data()

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        match choice:

            case "1":
                display_champions(
                    champion_pool
                )

            case "2":
                add_champion(
                    champion_pool
                )

            case "3":
                compare_champions(
                    champion_pool
                )

            case "4":
                calculate_team_power(
                    champion_pool
                )

            case "5":
                print(
                    "Cảm ơn bạn đã sử dụng "
                    "Rikkei RPG - Auto-Battler Manager!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ!"
                )


if __name__ == "__main__":
    main()