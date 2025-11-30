# 📚 TÀI LIỆU HỌC TẬP: BÀI TOÁN BIN PACKING

> **Dự Án Cuối Kì Môn Phân Tích Thiết Kế Giải Thuật**  
> **Chủ đề**: So sánh các thuật toán giải bài toán Bin Packing Problem

---

## 📖 MỤC LỤC

1. [Giới thiệu bài toán](#giới-thiệu-bài-toán)
2. [Các thuật toán đã triển khai](#các-thuật-toán-đã-triển-khai)
3. [Phân tích chi tiết từng thuật toán](#phân-tích-chi-tiết-từng-thuật-toán)
4. [Cấu trúc dự án](#cấu-trúc-dự-án)
5. [Hướng dẫn sử dụng](#hướng-dẫn-sử-dụng)
6. [So sánh hiệu suất](#so-sánh-hiệu-suất)
7. [Kết luận](#kết-luận)

---

## 🎯 GIỚI THIỆU BÀI TOÁN

### Bài toán Bin Packing là gì?

**Bin Packing Problem** (Bài toán đóng gói) là một bài toán tối ưu hóa cổ điển trong khoa học máy tính:

**Đề bài**: Cho một tập hợp các vật phẩm có kích thước khác nhau và một số lượng không giới hạn các thùng (bins) có cùng dung lượng. Hỏi cần tối thiểu bao nhiêu thùng để chứa tất cả các vật phẩm?

**Ví dụ thực tế**:
- 📦 Sắp xếp hàng hóa vào container
- 💾 Phân bổ dữ liệu vào các ổ đĩa
- 🚚 Tối ưu hóa việc vận chuyển
- 🎮 Quản lý bộ nhớ trong game

**Độ phức tạp**: Đây là bài toán **NP-Hard**, nghĩa là không có thuật toán đa thức để tìm ra lời giải tối ưu trong mọi trường hợp.

---

## 🔧 CÁC THUẬT TOÁN ĐÃ TRIỂN KHAI

Dự án này triển khai và so sánh **4 thuật toán** khác nhau:

### 1. **First Fit (Tham lam - Greedy)**
- ⚡ Độ phức tạp: O(n²)
- 🎯 Ý tưởng: Đặt vật vào thùng đầu tiên có đủ chỗ

### 2. **Best Fit (Tham lam - Greedy)**
- ⚡ Độ phức tạp: O(n²)
- 🎯 Ý tưởng: Đặt vật vào thùng có không gian còn lại nhỏ nhất

### 3. **Dynamic Programming (Quy hoạch động)**
- ⚡ Độ phức tạp: O(n × C)
- 🎯 Ý tưởng: Tối ưu hóa việc lấp đầy từng thùng

### 4. **Branch and Bound (Nhánh cận)**
- ⚡ Độ phức tạp: Exponential (worst case)
- 🎯 Ý tưởng: Duyệt cây quyết định với cắt tỉa nhánh

---

## 📊 PHÂN TÍCH CHI TIẾT TỪNG THUẬT TOÁN

### 1️⃣ FIRST FIT (Tham lam)

#### 🧠 Ý tưởng thuật toán

Thuật toán **First Fit** là phương pháp tham lam đơn giản nhất:
1. Duyệt qua từng vật phẩm theo thứ tự
2. Tìm **thùng đầu tiên** có đủ không gian
3. Nếu không tìm thấy → tạo thùng mới

#### 💻 Code minh họa

```python
def first_fit(items: List[Item], bin_capacity: float) -> List[Bin]:
    bins: List[Bin] = []
    
    for item in items:
        # Tìm thùng đầu tiên có thể chứa item
        bin_found = False
        for bin in bins:
            if bin.can_add(item):  # Kiểm tra còn đủ chỗ không
                bin.add_item(item)
                bin_found = True
                break
        
        # Nếu không tìm thấy thùng phù hợp, tạo thùng mới
        if not bin_found:
            new_bin = Bin(bin_capacity, len(bins))
            new_bin.add_item(item)
            bins.append(new_bin)
    
    return bins
```

#### ✅ Ưu điểm
- Rất đơn giản, dễ hiểu
- Tốc độ nhanh: O(n²)
- Không tốn nhiều bộ nhớ

#### ❌ Nhược điểm
- Không đảm bảo tối ưu
- Có thể lãng phí không gian
- Kết quả phụ thuộc vào thứ tự input

---

### 2️⃣ BEST FIT (Tham lam)

#### 🧠 Ý tưởng thuật toán

Cải tiến của First Fit:
1. Duyệt qua từng vật phẩm
2. Tìm thùng có **không gian còn lại nhỏ nhất** mà vẫn chứa được vật
3. Mục tiêu: Giảm thiểu lãng phí không gian

#### 💻 Code minh họa

```python
def best_fit(items: List[Item], bin_capacity: float) -> List[Bin]:
    bins: List[Bin] = []
    
    for item in items:
        best_bin = None
        min_space = float('inf')
        
        # Tìm thùng có không gian còn lại nhỏ nhất
        for bin in bins:
            if bin.can_add(item):
                if bin.remaining_space < min_space:
                    min_space = bin.remaining_space
                    best_bin = bin
        
        # Nếu không tìm thấy thùng phù hợp, tạo thùng mới
        if best_bin is None:
            best_bin = Bin(bin_capacity, len(bins))
            bins.append(best_bin)
        
        best_bin.add_item(item)
    
    return bins
```

#### ✅ Ưu điểm
- Tốt hơn First Fit trong nhiều trường hợp
- Sử dụng không gian hiệu quả hơn
- Vẫn đơn giản và nhanh

#### ❌ Nhược điểm
- Vẫn là thuật toán tham lam → không đảm bảo tối ưu
- Độ phức tạp vẫn là O(n²)

---

### 3️⃣ DYNAMIC PROGRAMMING (Quy hoạch động)

#### 🧠 Ý tưởng thuật toán

Thuật toán này sử dụng **Knapsack Problem** để tối ưu hóa việc lấp đầy từng thùng:

1. **Bước 1**: Sử dụng DP để chọn tập hợp vật phẩm lấp đầy thùng tối ưu nhất
2. **Bước 2**: Lặp lại cho đến khi hết vật phẩm

**Công thức DP (Knapsack)**:
```
dp[i][w] = max(dp[i-1][w], dp[i-1][w-weight[i]] + value[i])
```

Trong đó:
- `dp[i][w]`: Giá trị tối đa khi xét i vật đầu tiên với dung lượng w
- `weight[i]`: Kích thước vật thứ i
- `value[i]`: Giá trị vật thứ i (trong bin packing = kích thước)

#### 💻 Code minh họa

```python
def knapsack_fill(items, capacity):
    n = len(items)
    dp = [[0]*(capacity+1) for _ in range(n+1)]

    # Điền bảng DP
    for i in range(1, n+1):
        for w in range(capacity+1):
            if items[i-1] <= w:
                dp[i][w] = max(dp[i-1][w],
                               dp[i-1][w-items[i-1]] + items[i-1])
            else:
                dp[i][w] = dp[i-1][w]

    # Truy vết để tìm các vật được chọn
    res = dp[n][capacity]
    w = capacity
    chosen = []
    for i in range(n, 0, -1):
        if res <= 0:
            break
        if res == dp[i-1][w]:
            continue
        else:
            chosen.append(items[i-1])
            res -= items[i-1]
            w -= items[i-1]

    return chosen

def dp_bin_packing(items, capacity):
    bins = []
    remaining = items.copy()
    
    # Lặp lại cho đến khi hết vật
    while remaining:
        fill = knapsack_fill(remaining, capacity)
        bins.append(fill)
        for x in fill:
            remaining.remove(x)
    
    return bins
```

#### ✅ Ưu điểm
- Tối ưu hóa việc lấp đầy từng thùng
- Kết quả tốt hơn các thuật toán tham lam
- Đảm bảo tối ưu cục bộ (mỗi thùng)

#### ❌ Nhược điểm
- Độ phức tạp cao: O(n × C × số thùng)
- Tốn bộ nhớ cho bảng DP
- Vẫn không đảm bảo tối ưu toàn cục

---

### 4️⃣ BRANCH AND BOUND (Nhánh cận)

#### 🧠 Ý tưởng thuật toán

Thuật toán này **duyệt cây quyết định** để tìm lời giải tối ưu:

1. **Branching (Nhánh)**: Với mỗi vật, thử tất cả các khả năng (thêm vào thùng hiện có hoặc tạo thùng mới)
2. **Bounding (Cận)**: Tính cận dưới và loại bỏ các nhánh không thể tốt hơn lời giải hiện tại
3. **Pruning (Cắt tỉa)**: Cắt bỏ các nhánh kém hiệu quả

**Công thức tính cận dưới**:
```
lower_bound = ⌈(tổng kích thước còn lại) / dung lượng thùng⌉
```

#### 💻 Code minh họa

```python
def branch_and_bound(items: List[Item], bin_capacity: float) -> List[Bin]:
    def lower_bound(remaining_items: List[Item]) -> int:
        """Tính cận dưới: số thùng tối thiểu cần thêm"""
        return sum(item.size for item in remaining_items) / bin_capacity

    def solve_bb(remaining_items, current_bins, best_solution):
        # Base case: đã phân bổ hết vật
        if not remaining_items:
            if len(current_bins) < best_solution['num_bins']:
                best_solution['num_bins'] = len(current_bins)
                best_solution['bins'] = current_bins.copy()
            return

        # Cắt tỉa: nếu cận dưới >= best hiện tại thì bỏ qua
        lb = lower_bound(remaining_items)
        if len(current_bins) + lb >= best_solution['num_bins']:
            return

        item = remaining_items[0]
        new_remaining = remaining_items[1:]

        # Thử thêm vào các thùng hiện có
        for bin in current_bins:
            if bin.can_add(item):
                bin.add_item(item)
                solve_bb(new_remaining, current_bins, best_solution)
                bin.items.pop()  # Backtrack
                bin.remaining_space += item.size

        # Thử tạo thùng mới
        new_bin = Bin(bin_capacity, len(current_bins))
        new_bin.add_item(item)
        current_bins.append(new_bin)
        solve_bb(new_remaining, current_bins, best_solution)
        current_bins.pop()  # Backtrack

    # Khởi tạo với lời giải First Fit
    initial_solution = first_fit(items.copy(), bin_capacity)
    best_solution = {
        'num_bins': len(initial_solution),
        'bins': initial_solution
    }

    solve_bb(items.copy(), [], best_solution)
    return best_solution['bins']
```

#### ✅ Ưu điểm
- **Đảm bảo tìm được lời giải tối ưu**
- Hiệu quả với input nhỏ và trung bình
- Cắt tỉa giúp giảm không gian tìm kiếm

#### ❌ Nhược điểm
- Độ phức tạp exponential trong trường hợp xấu nhất
- Chậm với input lớn
- Tốn bộ nhớ cho đệ quy

---

## 📁 CẤU TRÚC DỰ ÁN

```
BÀI CUỐI KÌ/
│
├── Huang_ Thuật toán tham lam/
│   ├── file code hàm Greedy/
│   │   ├── GreedyRaw.py          # Code thuật toán First Fit & Best Fit
│   │   └── GreedyRaw.txt
│   ├── file chạy test/
│   │   └── Greedy_test.py        # Test với 100 phần tử ngẫu nhiên
│   └── Huang so sánh 2 thuật toán trong Greedy.docx
│
├── thuật toán nhánh cận/
│   └── thuật toán nhánh cận/
│       └── thuật toán nhánh cận.py    # Code Branch & Bound
│
├── thuật toán quy hoạch động/
│   └── thuật toán quy hoạch động/
│       └── dp.knapsack.py             # Code Dynamic Programming
│
├── bin_packing_comparison.py    # 🌟 CHƯƠNG TRÌNH CHÍNH
├── bin_packing_comparison.md    # Kết quả test
└── TAI_LIEU_HOC_TAP_BIN_PACKING.md  # Tài liệu này
```

### 🌟 File chính: `bin_packing_comparison.py`

Đây là **chương trình hoàn chỉnh** tích hợp tất cả 4 thuật toán với các tính năng:

**Các class chính**:
```python
class Item:      # Đại diện cho 1 vật phẩm
    - id: int
    - size: float

class Bin:       # Đại diện cho 1 thùng
    - id: int
    - capacity: float
    - items: List[Item]
    - remaining_space: float
```

**Các chức năng**:
1. Nhập dữ liệu từ bàn phím
2. Đọc dữ liệu từ file
3. Chạy test cases mẫu
4. So sánh 4 thuật toán
5. Lưu kết quả vào file

---

## 🚀 HƯỚNG DẪN SỬ DỤNG

### Chạy chương trình chính

```bash
cd "d:\Phân Tích Thiết Kế Giải Thuật\BÀI CUỐI KÌ"
python bin_packing_comparison.py
```

### Menu chương trình

```
Bin Packing Problem Solver
1. Nhập dữ liệu từ bàn phím
2. Đọc dữ liệu từ file
3. Chạy test cases mẫu
4. Lưu kết quả gần nhất vào file
5. Thoát
```

### Ví dụ sử dụng

#### Option 1: Nhập từ bàn phím
```
Nhập số lượng món hàng: 5
Nhập dung lượng của mỗi thùng: 10
Kích thước món hàng 1: 4.5
Kích thước món hàng 2: 6.2
...
```

#### Option 2: Đọc từ file
Tạo file `input.txt`:
```
5 10.0
4.5
6.2
3.1
7.8
2.5
```

Dòng đầu: `<số lượng vật> <dung lượng thùng>`  
Các dòng tiếp theo: kích thước từng vật

#### Option 3: Test cases mẫu
Tự động chạy 3 test cases có sẵn và so sánh kết quả

---

## 📈 SO SÁNH HIỆU SUẤT

### Test Case Mẫu

**Input**:
- Số vật phẩm: 8
- Kích thước: [4.5, 2.7, 3.2, 1.9, 5.0, 2.3, 3.8, 4.1]
- Dung lượng thùng: 10.0

### Kết quả so sánh

```
================================================================================
Thuật toán                Số thùng        Thời gian (s)   Độ đầy trung bình
--------------------------------------------------------------------------------
First Fit (Greedy)        4               0.0000          68.75%
Best Fit (Greedy)         4               0.0000          68.75%
Dynamic Programming       4               0.0000          68.75%
Branch and Bound          4               0.0000          68.75%
================================================================================
```

### Chi tiết kết quả

#### First Fit:
```
Bin 0 [Used: 9.1/10.0] Items: Item 0(4.5), Item 1(2.7), Item 3(1.9)
Bin 1 [Used: 8.2/10.0] Items: Item 2(3.2), Item 4(5.0)
Bin 2 [Used: 6.1/10.0] Items: Item 5(2.3), Item 6(3.8)
Bin 3 [Used: 4.1/10.0] Items: Item 7(4.1)
```

#### Best Fit:
```
Bin 0 [Used: 9.1/10.0] Items: Item 0(4.5), Item 1(2.7), Item 3(1.9)
Bin 1 [Used: 8.2/10.0] Items: Item 2(3.2), Item 4(5.0)
Bin 2 [Used: 6.1/10.0] Items: Item 5(2.3), Item 6(3.8)
Bin 3 [Used: 4.1/10.0] Items: Item 7(4.1)
```

#### Dynamic Programming:
```
Bin 0 [Used: 7.2/10.0] Items: Item 0(4.5), Item 1(2.7)
Bin 1 [Used: 5.1/10.0] Items: Item 2(3.2), Item 3(1.9)
Bin 2 [Used: 7.3/10.0] Items: Item 4(5.0), Item 5(2.3)
Bin 3 [Used: 7.9/10.0] Items: Item 6(3.8), Item 7(4.1)  ← Phân bổ đều hơn!
```

### Nhận xét về hiệu suất

| Thuật toán | Số thùng | Thời gian | Độ đầy TB | Độ phức tạp | Tối ưu |
|------------|----------|-----------|-----------|-------------|---------|
| **First Fit** | ⭐⭐⭐ | ⚡⚡⚡ | 📊📊 | O(n²) | ❌ |
| **Best Fit** | ⭐⭐⭐ | ⚡⚡⚡ | 📊📊📊 | O(n²) | ❌ |
| **Dynamic Prog** | ⭐⭐⭐⭐ | ⚡⚡ | 📊📊📊📊 | O(n×C) | ⚠️ |
| **Branch & Bound** | ⭐⭐⭐⭐⭐ | ⚡ | 📊📊📊📊📊 | Exp | ✅ |

**Giải thích**:
- **First Fit**: Nhanh nhưng không tối ưu, có thể lãng phí không gian
- **Best Fit**: Tốt hơn First Fit, sử dụng không gian hiệu quả hơn
- **Dynamic Programming**: Tối ưu hóa từng thùng, phân bổ đều hơn
- **Branch & Bound**: Tìm được lời giải tối ưu nhưng chậm với input lớn

---

## 🎓 KIẾN THỨC CẦN NẮM

### 1. Phân loại thuật toán

#### Thuật toán Tham lam (Greedy)
- **Đặc điểm**: Chọn lựa tối ưu cục bộ ở mỗi bước
- **Ưu điểm**: Đơn giản, nhanh
- **Nhược điểm**: Không đảm bảo tối ưu toàn cục
- **Ví dụ**: First Fit, Best Fit

#### Quy hoạch động (Dynamic Programming)
- **Đặc điểm**: Chia nhỏ bài toán, lưu kết quả để tái sử dụng
- **Ưu điểm**: Tối ưu cho các bài toán con
- **Nhược điểm**: Tốn bộ nhớ, độ phức tạp cao
- **Công thức**: `dp[i][j] = optimal(dp[i-1][...], ...)`

#### Nhánh cận (Branch and Bound)
- **Đặc điểm**: Duyệt cây quyết định với cắt tỉa
- **Ưu điểm**: Đảm bảo tối ưu toàn cục
- **Nhược điểm**: Chậm, độ phức tạp exponential
- **Kỹ thuật**: Branching + Bounding + Pruning

### 2. Độ phức tạp thuật toán

```
First Fit:        O(n²)       - n là số vật phẩm
Best Fit:         O(n²)       - n là số vật phẩm  
Dynamic Prog:     O(n × C)    - C là dung lượng thùng
Branch & Bound:   O(2ⁿ)       - worst case
```

### 3. Khái niệm quan trọng

**NP-Hard**: Lớp bài toán khó, không có thuật toán đa thức cho lời giải tối ưu

**Tham lam (Greedy)**: Chiến lược chọn lựa tốt nhất tại mỗi bước

**Quy hoạch động**: Kỹ thuật giải quyết bài toán bằng cách chia nhỏ

**Nhánh cận**: Kỹ thuật duyệt có hệ thống với cắt tỉa thông minh

---

## 🎯 KẾT LUẬN

### Tóm tắt dự án

Dự án này đã triển khai và so sánh **4 thuật toán** để giải bài toán **Bin Packing**:

1. ✅ Thuật toán **First Fit** (Tham lam đơn giản)
2. ✅ Thuật toán **Best Fit** (Tham lam cải tiến)
3. ✅ Thuật toán **Dynamic Programming** (Quy hoạch động)
4. ✅ Thuật toán **Branch and Bound** (Nhánh cận)

### Bài học rút ra

1. **Không có thuật toán hoàn hảo**: Mỗi thuật toán có ưu nhược điểm riêng
2. **Trade-off giữa tốc độ và độ chính xác**: 
   - Muốn nhanh → dùng Greedy
   - Muốn tối ưu → dùng Branch & Bound
3. **Tầm quan trọng của việc phân tích**: Hiểu rõ bài toán để chọn thuật toán phù hợp

### Khi nào dùng thuật toán nào?

| Tình huống | Thuật toán phù hợp |
|------------|-------------------|
| Cần kết quả nhanh, input lớn | **First Fit** hoặc **Best Fit** |
| Cần tối ưu, input nhỏ-trung bình | **Branch and Bound** |
| Cần cân bằng tốt giữa tốc độ & chất lượng | **Dynamic Programming** |
| Ứng dụng thực tế, cần tốc độ | **Best Fit** |

### Ứng dụng thực tế

- 📦 **Logistics**: Sắp xếp hàng hóa vào container
- 💾 **Hệ thống**: Phân bổ dữ liệu, quản lý bộ nhớ
- 🏭 **Sản xuất**: Cắt nguyên liệu, tối ưu hóa quy trình
- ☁️ **Cloud Computing**: Phân bổ tài nguyên máy chủ

---

## 📚 TÀI LIỆU THAM KHẢO

### Các file code chính

1. [bin_packing_comparison.py](file:///d:/Phân%20Tích%20Thiết%20Kế%20Giải%20Thuật/BÀI%20CUỐI%20KÌ/bin_packing_comparison.py) - Chương trình chính
2. [GreedyRaw.py](file:///d:/Phân%20Tích%20Thiết%20Kế%20Giải%20Thuật/BÀI%20CUỐI%20KÌ/Huang_%20Thuật%20toán%20tham%20lam-20251103T105627Z-1-001/Huang_%20Thuật%20toán%20tham%20lam/file%20code%20hàm%20Greedy/GreedyRaw.py) - First Fit & Best Fit
3. [Greedy_test.py](file:///d:/Phân%20Tích%20Thiết%20Kế%20Giải%20Thuật/BÀI%20CUỐI%20KÌ/Huang_%20Thuật%20toán%20tham%20lam-20251103T105627Z-1-001/Huang_%20Thuật%20toán%20tham%20lam/file%20chạy%20test/Greedy_test.py) - Test Greedy
4. [thuật toán nhánh cận.py](file:///d:/Phân%20Tích%20Thiết%20Kế%20Giải%20Thuật/BÀI%20CUỐI%20KÌ/thuật%20toán%20nhánh%20cận-20251103T105716Z-1-001/thuật%20toán%20nhánh%20cận/thuật%20toán%20nhánh%20cận.py) - Branch & Bound
5. [dp.knapsack.py](file:///d:/Phân%20Tích%20Thiết%20Kế%20Giải%20Thuật/BÀI%20CUỐI%20KÌ/thuật%20toán%20quy%20hoạch%20động-20251103T105733Z-1-001/thuật%20toán%20quy%20hoạch%20động/dp.knapsack.py) - Dynamic Programming

### Lý thuyết

- **Bin Packing Problem**: Bài toán NP-Hard cổ điển
- **Greedy Algorithms**: Thuật toán tham lam
- **Dynamic Programming**: Quy hoạch động
- **Branch and Bound**: Thuật toán nhánh cận

---

## 💡 CÂU HỎI ÔN TẬP

### Câu hỏi lý thuyết

1. **Bin Packing Problem là gì? Tại sao nó là NP-Hard?**
2. **So sánh First Fit và Best Fit. Thuật toán nào tốt hơn?**
3. **Giải thích cách hoạt động của Dynamic Programming trong bài toán này**
4. **Branch and Bound cắt tỉa nhánh như thế nào?**
5. **Trong thực tế, bạn sẽ chọn thuật toán nào và tại sao?**

### Câu hỏi thực hành

1. **Cài đặt thuật toán First Fit Decreasing** (sắp xếp giảm dần trước khi áp dụng First Fit)
2. **Tối ưu hóa thuật toán Best Fit** sử dụng heap để tìm thùng nhanh hơn
3. **Thử nghiệm với input lớn** (1000 vật) và so sánh thời gian
4. **Vẽ biểu đồ** so sánh số thùng cần dùng của các thuật toán

---

## ✨ KẾT THÚC

**Chúc bạn học tốt và hiểu sâu về các thuật toán!** 🎓

Nếu có thắc mắc, hãy xem lại code và chạy thử các test case để hiểu rõ hơn cách hoạt động của từng thuật toán.

**Ghi nhớ**: Không có thuật toán nào là tốt nhất trong mọi trường hợp. Việc chọn thuật toán phù hợp phụ thuộc vào yêu cầu cụ thể của bài toán!

---

*Tài liệu được tạo cho môn Phân Tích Thiết Kế Giải Thuật*  
*Dự án: Bin Packing Problem - So sánh các thuật toán*
