# 📝 HƯỚNG DẪN SỬ DỤNG FILE INPUT VÀ OUTPUT

## 📥 FILE INPUT

### Định dạng file input

File input có cấu trúc như sau:

```
<số_lượng_vật_phẩm> <dung_lượng_thùng>
<kích_thước_vật_1>
<kích_thước_vật_2>
<kích_thước_vật_3>
...
```

### Ví dụ file `input_mau.txt`

```
8 10.0
4.5
2.7
3.2
1.9
5.0
2.3
3.8
4.1
```

**Giải thích**:
- Dòng 1: `8 10.0` → 8 vật phẩm, mỗi thùng có dung lượng 10.0
- Dòng 2-9: Kích thước của 8 vật phẩm (4.5, 2.7, 3.2, 1.9, 5.0, 2.3, 3.8, 4.1)

---

## 📂 VỊ TRÍ FILE

### File đã tạo sẵn

✅ **File input mẫu**: `d:\Phân Tích Thiết Kế Giải Thuật\BÀI CUỐI KÌ\input_mau.txt`

### Tạo thêm file input khác

Bạn có thể tạo nhiều file input để test:

**Ví dụ `input_test1.txt`** (Test với 5 vật):
```
5 15.0
7.0
8.0
3.5
4.2
6.8
```

**Ví dụ `input_test2.txt`** (Test với 10 vật nhỏ):
```
10 20.0
5.0
3.0
7.0
2.5
4.5
6.0
8.5
1.5
9.0
3.5
```

---

## 🚀 CÁCH SỬ DỤNG

### Phương án 1: Dùng chương trình chính (`bin_packing_comparison.py`)

```bash
cd "d:\Phân Tích Thiết Kế Giải Thuật\BÀI CUỐI KÌ"
python bin_packing_comparison.py
```

Sau đó chọn option **2 - Đọc dữ liệu từ file**:

```
Bin Packing Problem Solver
1. Nhập dữ liệu từ bàn phím
2. Đọc dữ liệu từ file          ← Chọn này
3. Chạy test cases mẫu
4. Lưu kết quả gần nhất vào file
5. Thoát

Chọn tùy chọn (1-5): 2
Nhập tên file (ví dụ: input.txt): input_mau.txt
```

### Phương án 2: Viết script Python đơn giản

Tạo file `test_input.py`:

```python
from bin_packing_comparison import *

# Đọc từ file
items, bin_capacity = read_from_file('input_mau.txt')

if items:
    print(f"Đã đọc {len(items)} vật phẩm")
    print(f"Dung lượng thùng: {bin_capacity}")
    
    # Chạy các thuật toán
    results = run_algorithms(items, bin_capacity)
    
    # In kết quả
    print_comparison_table(results)
    
    # Lưu ra file output
    save_detailed_results(results, 'output_ketqua.txt')
    print("\nĐã lưu kết quả vào output_ketqua.txt")
```

Chạy:
```bash
python test_input.py
```

---

## 📤 FILE OUTPUT

### Tự động tạo file output

Khi chạy chương trình và chọn **option 4 - Lưu kết quả**, bạn sẽ được hỏi tên file output:

```
Chọn tùy chọn (1-5): 4
Nhập tên file để lưu kết quả (ví dụ: results.txt): output_ketqua.txt
✓ Đã lưu kết quả vào file output_ketqua.txt
```

### Cấu trúc file output

File output sẽ chứa:

1. **Bảng so sánh** các thuật toán
2. **Chi tiết từng thuật toán**:
   - Số thùng cần dùng
   - Thời gian thực thi
   - Chi tiết từng thùng (vật phẩm nào trong thùng, còn trống bao nhiêu)

**Ví dụ nội dung file output**:

```
KẾT QUẢ CHI TIẾT BÀI TOÁN BIN PACKING
==================================================

================================================================================
Thuật toán                Số thùng        Thời gian (s)   Độ đầy trung bình
--------------------------------------------------------------------------------
First Fit (Greedy)        4               0.0001          68.75%
Best Fit (Greedy)         4               0.0001          68.75%
Dynamic Programming       4               0.0002          68.75%
Branch and Bound          4               0.0015          68.75%
================================================================================

Chi tiết giải pháp First Fit (Greedy):
----------------------------------------
Thùng 1:
  - Dung lượng: 10.0
  - Đã sử dụng: 9.1
  - Còn trống: 0.9
  - Các món hàng:
    + Món 0: 4.5
    + Món 1: 2.7
    + Món 3: 1.9

Thùng 2:
  - Dung lượng: 10.0
  - Đã sử dụng: 8.2
  - Còn trống: 1.8
  - Các món hàng:
    + Món 2: 3.2
    + Món 4: 5.0

...
```

---

## 💡 MẸO SỬ DỤNG

### 1. Test nhanh với nhiều file input

Tạo một script tự động test nhiều file:

```python
# test_nhieu_file.py
from bin_packing_comparison import *
import os

input_files = ['input_mau.txt', 'input_test1.txt', 'input_test2.txt']

for input_file in input_files:
    if os.path.exists(input_file):
        print(f"\n{'='*60}")
        print(f"TESTING: {input_file}")
        print('='*60)
        
        items, capacity = read_from_file(input_file)
        if items:
            results = run_algorithms(items, capacity)
            print_comparison_table(results)
            
            # Lưu kết quả
            output_file = f"output_{input_file}"
            save_detailed_results(results, output_file)
```

### 2. Tạo input ngẫu nhiên

```python
import random

def create_random_input(filename, num_items, capacity, min_size=1, max_size=10):
    with open(filename, 'w') as f:
        f.write(f"{num_items} {capacity}\n")
        for _ in range(num_items):
            size = round(random.uniform(min_size, max_size), 1)
            f.write(f"{size}\n")
    print(f"✓ Đã tạo file {filename} với {num_items} vật phẩm")

# Tạo 3 file test ngẫu nhiên
create_random_input('input_random_small.txt', 10, 15.0)
create_random_input('input_random_medium.txt', 50, 20.0)
create_random_input('input_random_large.txt', 100, 25.0)
```

### 3. So sánh output của nhiều lần chạy

Lưu output với timestamp:

```python
from datetime import datetime

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
output_filename = f"output_{timestamp}.txt"
save_detailed_results(results, output_filename)
```

---

## 📊 TÓM TẮT

| Loại file | Tên file | Vị trí | Mục đích |
|-----------|----------|--------|----------|
| **Input mẫu** | `input_mau.txt` | `BÀI CUỐI KÌ/` | Test với 8 vật phẩm |
| **Output** | `output_ketqua.txt` | User tự đặt | Lưu kết quả chi tiết |
| **Hướng dẫn** | `HUONG_DAN_INPUT_OUTPUT.md` | `BÀI CUỐI KÌ/` | File này |

---

## ✅ CHECKLIST

- [x] Đã có file `input_mau.txt` để test
- [ ] Tạo thêm file input theo nhu cầu
- [ ] Chạy chương trình với option 2 (đọc từ file)
- [ ] Lưu kết quả vào file output (option 4)
- [ ] So sánh kết quả các thuật toán

---

**Chúc bạn test thành công!** 🎉
