from typing import List, Dict
import time

class Item:
    def __init__(self, id: int, size: float):
        self.id = id
        self.size = size

class Bin:
    def __init__(self, capacity: float, id: int):
        self.id = id
        self.capacity = capacity
        self.items: List[Item] = []
        self.remaining_space = capacity # Quản lý dung lượng còn lại

    def can_add(self, item: Item) -> bool:
        return self.remaining_space >= item.size # Logic kiểm tra đơn giản  

    def add_item(self, item: Item) -> bool:
        if self.can_add(item):
            self.items.append(item)
            self.remaining_space -= item.size # Cập nhật ngay dung lượng
            return True
        return False

    def __str__(self):
        items_str = ", ".join([f"Item {item.id}({item.size})" for item in self.items])
        return f"Bin {self.id} [Used: {self.capacity - self.remaining_space:.1f}/{self.capacity}] Items: {items_str}"

# Thuật toán First Fit (Tham lam)
def first_fit(items: List[Item], bin_capacity: float) -> List[Bin]:
    bins: List[Bin] = []
    
    for item in items:
        # Tìm thùng đầu tiên có thể chứa item
        bin_found = False
        for bin in bins:
            if bin.can_add(item): # Nếu thùng này chứa được
                bin.add_item(item) # Bỏ vào ngay
                bin_found = True
                break 
        
       # Nếu không thùng nào vừa, tạo thùng mới
        if not bin_found:
            new_bin = Bin(bin_capacity, len(bins))
            new_bin.add_item(item)
            bins.append(new_bin)
    
    return bins

# Thuật toán Best Fit (Tham lam)
def best_fit(items: List[Item], bin_capacity: float) -> List[Bin]:
    bins: List[Bin] = []
    
    for item in items:
        best_bin = None
        min_space = float('inf') # Khởi tạo khoảng trống tối thiểu 
        
        # Tìm thùng có không gian còn lại nhỏ nhất có thể chứa item
        for bin in bins:
            if bin.can_add(item):
                # Nếu thùng này dư ít chỗ hơn thùng trước đó tìm được
                if bin.remaining_space < min_space:
                    min_space = bin.remaining_space
                    best_bin = bin # Cập nhật đây là thùng tốt nhất hiện tại
        
        # Nếu không tìm thấy thùng phù hợp, tạo thùng mới
        if best_bin is None:
            # Tạo thùng mới
            best_bin = Bin(bin_capacity, len(bins))
            bins.append(best_bin)
        
        best_bin.add_item(item) # Thêm item vào thùng tốt nhất
    
    return bins

# Thuật toán Quy hoạch động (Dynamic Programming)
def dp_bin_packing(items: List[Item], bin_capacity: float) -> List[Bin]:
    n = len(items)
    # dp[i][w] lưu số thùng tối thiểu cần để đóng gói i items đầu tiên với capacity w
    dp = [[float('inf')] * (int(bin_capacity) + 1) for _ in range(n + 1)]
    dp[0][0] = 0

    for i in range(1, n + 1):
        for w in range(int(bin_capacity) + 1):
            dp[i][w] = dp[i-1][w] # Trường hợp không chọn item i
            
            # Lấy item i nếu có thể
            if w >= items[i-1].size:
                # Công thức truy hồi: chọn min giữa việc lấy và không lấy
                dp[i][w] = min(dp[i][w], dp[i-1][w - int(items[i-1].size)] + 1)

    # Truy vết để tìm cách phân bố items
    bins: List[Bin] = []
    current_items = items.copy()
    current_capacity = bin_capacity
    current_bin = Bin(bin_capacity, 0)
    bins.append(current_bin)

    while current_items:
        item = current_items.pop(0)
        if current_bin.can_add(item):
            current_bin.add_item(item)
        else:
            current_bin = Bin(bin_capacity, len(bins))
            current_bin.add_item(item)
            bins.append(current_bin)

    return bins

# Thuật toán Nhánh cận (Branch and Bound)
def branch_and_bound(items: List[Item], bin_capacity: float) -> List[Bin]:
    # Tổng kích thước các món còn lại / Dung lượng 1 thùng
    def lower_bound(remaining_items: List[Item]) -> int:
        return sum(item.size for item in remaining_items) / bin_capacity

    def solve_bb(remaining_items: List[Item], current_bins: List[Bin], best_solution: Dict) -> None:
        if not remaining_items:
            if len(current_bins) < best_solution['num_bins']:
                best_solution['num_bins'] = len(current_bins)
                best_solution['bins'] = current_bins.copy()
            return

        # Tính cận dưới
        lb = lower_bound(remaining_items)
        # Nếu số thùng hiện tại + số thùng ước lượng tối thiểu >= kết quả tốt nhất
        if len(current_bins) + lb >= best_solution['num_bins']:
            return # Dừng ngay nhánh này, không tính tiếp nữa

        item = remaining_items[0]
        new_remaining = remaining_items[1:] 

        # Thử thêm vào các thùng hiện có
        for bin in current_bins:
            if bin.can_add(item):
                bin.add_item(item)
                solve_bb(new_remaining, current_bins, best_solution)
                bin.items.pop()
                bin.remaining_space += item.size

        # Thử tạo thùng mới
        new_bin = Bin(bin_capacity, len(current_bins))
        new_bin.add_item(item)
        current_bins.append(new_bin)
        solve_bb(new_remaining, current_bins, best_solution)
        current_bins.pop()

    # Sử dụng kết quả của First Fit làm mốc so sánh ban đầu
    initial_solution = first_fit(items.copy(), bin_capacity)
    best_solution = {
        'num_bins': len(initial_solution),
        'bins': initial_solution
    }

    solve_bb(items.copy(), [], best_solution)
    return best_solution['bins']

def print_solution(bins: List[Bin], algorithm_name: str, execution_time: float):
    print(f"\n{algorithm_name} Solution:")
    print(f"Number of bins used: {len(bins)}")
    print(f"Execution time: {execution_time:.4f} seconds")
    print("Bins details:")
    for bin in bins:
        print(bin)

def read_from_keyboard():
    """Đọc dữ liệu từ bàn phím"""
    print("\nNhập dữ liệu từ bàn phím:")
    try:
        n = int(input("Nhập số lượng món hàng: "))
        bin_capacity = float(input("Nhập dung lượng của mỗi thùng: "))
        
        items = []
        print("\nNhập kích thước cho từng món hàng:")
        for i in range(n):
            size = float(input(f"Kích thước món hàng {i + 1}: "))
            items.append(Item(i, size))
        
        return items, bin_capacity
    except ValueError:
        print("Lỗi: Vui lòng nhập số!")
        return None, None

def read_from_file(filename):
    """Đọc dữ liệu từ file"""
    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
            n, bin_capacity = map(float, lines[0].strip().split())
            items = []
            for i, line in enumerate(lines[1:int(n)+1]):
                size = float(line.strip())
                items.append(Item(i, size))
        return items, bin_capacity
    except Exception as e:
        print(f"Lỗi khi đọc file: {str(e)}")
        return None, None

def get_test_cases():
    """Tạo các test case mẫu"""
    test_cases = [
        {
            "name": "Test case 1 - Ít món hàng",
            "items": [Item(0, 4.5), Item(1, 2.7), Item(2, 3.2)],
            "capacity": 5.0
        },
        {
            "name": "Test case 2 - Nhiều món hàng nhỏ",
            "items": [Item(i, 1.0) for i in range(10)],
            "capacity": 3.0
        },
        {
            "name": "Test case 3 - Món hàng kích thước đa dạng",
            "items": [
                Item(0, 4.5), Item(1, 2.7), Item(2, 3.2),
                Item(3, 1.9), Item(4, 5.0), Item(5, 2.3),
                Item(6, 3.8), Item(7, 4.1)
            ],
            "capacity": 10.0
        }
    ]
    return test_cases

def run_algorithms(items, bin_capacity):
    """Chạy tất cả các thuật toán và trả về kết quả"""
    results = []
    
    # First Fit
    start_time = time.time()
    ff_bins = first_fit(items.copy(), bin_capacity)
    ff_time = time.time() - start_time
    results.append(("First Fit (Greedy)", ff_bins, ff_time))

    # Best Fit
    start_time = time.time()
    bf_bins = best_fit(items.copy(), bin_capacity)
    bf_time = time.time() - start_time
    results.append(("Best Fit (Greedy)", bf_bins, bf_time))

    # Dynamic Programming
    start_time = time.time()
    dp_bins = dp_bin_packing(items.copy(), bin_capacity)
    dp_time = time.time() - start_time
    results.append(("Dynamic Programming", dp_bins, dp_time))

    # Branch and Bound
    start_time = time.time()
    bb_bins = branch_and_bound(items.copy(), bin_capacity)
    bb_time = time.time() - start_time
    results.append(("Branch and Bound", bb_bins, bb_time))

    return results

def print_comparison_table(results, file=None):
    """In bảng so sánh kết quả các thuật toán và có thể lưu vào file"""
    header = "\n" + "=" * 80 + "\n"
    header += f"{'Thuật toán':<25} {'Số thùng':<15} {'Thời gian (s)':<15} {'Độ đầy trung bình':<15}\n"
    header += "-" * 80 + "\n"
    
    content = ""
    for algo_name, bins, time_taken in results:
        num_bins = len(bins)
        if num_bins > 0:
            avg_fullness = sum((bin.capacity - bin.remaining_space) / bin.capacity for bin in bins) / num_bins * 100
        else:
            avg_fullness = 0
        content += f"{algo_name:<25} {num_bins:<15d} {time_taken:<15.4f} {avg_fullness:<15.2f}%\n"
    footer = "=" * 80
    
    # In ra màn hình
    print(header + content + footer)
    
    # Lưu vào file nếu được chỉ định
    if file:
        file.write(header + content + footer + "\n")

def save_detailed_results(results, filename):
    """Lưu kết quả chi tiết của tất cả các thuật toán vào file"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("KẾT QUẢ CHI TIẾT BÀI TOÁN BIN PACKING\n")
        f.write("=" * 50 + "\n\n")
        
        # Lưu bảng so sánh
        print_comparison_table(results, f)
        
        # Lưu chi tiết từng thuật toán
        for algo_name, bins, time_taken in results:
            f.write(f"\nChi tiết giải pháp {algo_name}:\n")
            f.write("-" * 40 + "\n")
            for i, bin in enumerate(bins, 1):
                f.write(f"Thùng {i}:\n")
                f.write(f"  - Dung lượng: {bin.capacity}\n")
                f.write(f"  - Đã sử dụng: {bin.capacity - bin.remaining_space:.1f}\n")
                f.write(f"  - Còn trống: {bin.remaining_space:.1f}\n")
                f.write("  - Các món hàng:\n")
                for item in bin.items:
                    f.write(f"    + Món {item.id}: {item.size:.1f}\n")
                f.write("\n")

def main():
    while True:
        print("\nBin Packing Problem Solver")
        print("1. Nhập dữ liệu từ bàn phím")
        print("2. Đọc dữ liệu từ file")
        print("3. Chạy test cases mẫu")
        print("4. Lưu kết quả gần nhất vào file")
        print("5. Thoát")
        
        choice = input("\nChọn tùy chọn (1-5): ")
        
        if choice == '1':
            items, bin_capacity = read_from_keyboard()
            if items:
                results = run_algorithms(items, bin_capacity)
                print_comparison_table(results)
                for algo_name, bins, _ in results:
                    print(f"\nChi tiết giải pháp {algo_name}:")
                    for bin in bins:
                        print(bin)
        
        elif choice == '2':
            filename = input("Nhập tên file (ví dụ: input.txt): ")
            items, bin_capacity = read_from_file(filename)
            if items:
                results = run_algorithms(items, bin_capacity)
                print_comparison_table(results)
        
        elif choice == '3':
            test_cases = get_test_cases()
            for test_case in test_cases:
                print(f"\n{test_case['name']}")
                print(f"Số lượng món hàng: {len(test_case['items'])}")
                print(f"Kích thước thùng: {test_case['capacity']}")
                results = run_algorithms(test_case['items'], test_case['capacity'])
                print_comparison_table(results)
        
        elif choice == '4':
            if 'results' not in locals():
                print("Chưa có kết quả nào để lưu. Vui lòng chạy một test case trước!")
                continue
            
            filename = input("Nhập tên file để lưu kết quả (ví dụ: results.txt): ")
            try:
                save_detailed_results(results, filename)
                print(f"Đã lưu kết quả vào file {filename}")
            except Exception as e:
                print(f"Lỗi khi lưu file: {str(e)}")
        
        elif choice == '5':
            print("Cảm ơn đã sử dụng chương trình!")
            break
        
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại!")

if __name__ == "__main__":
    main()