# lí do dòng print(f"Chiến binh {w1.name}...") lại văng lỗi AttributeError: do lớp con warrior đã ghi đè lên hàm khởi tạo của lớp cha nhưng không gọi hàm khởi tạo lớp cha
# lập trình viên đã thiếu cú pháp super trong hàm init của lớp warrior

# nếu không dùng super(), ta có thể gọi trực tiếp thông qua tên lớp cha và truyền tường minh với tham số self đầu tiên

# Lí do dấu > lại vô tác dụng với 2 đối tượng tự định nghĩa: python không tự biết cách so sánh hai đối tượng tự định nghĩa dựa trên tiêu chí nào

# Để dấu > hoạt động và so sánh 2 chiến binh dựa trên hàm get_total_power(): cần khai báo thêm phương thức __gt__ nhận tham số self và other

# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor
    def __gt__(self, other):
        if not isinstance(other, Warrior):
            return NotImplemented
        return self.get_total_power() > other.get_total_power()

# --- KỊCH BẢN MATCHMAKING LỖI ---
# Tạo 2 đối tượng chiến binh
w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190

# In thông báo xuất trận
print(f"Chiến binh {w1.name} xuất trận!")

# So sánh sức mạnh bằng toán tử >
if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")