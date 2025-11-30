Tạo test case mẫu với 8 món hàng có kích thước khác nhau
Thiết lập capacity cho mỗi thùng (10.0)
Chạy và so sánh cả 4 thuật toán:
First Fit (Tham lam)
Best Fit (Tham lam)
Dynamic Programming (Quy hoạch động)
Branch and Bound (Nhánh cận)
In kết quả chi tiết của từng thuật toán


Bin Packing Problem
Bin capacity: 10.0
Number of items: 8
Items sizes: ['4.5', '2.7', '3.2', '1.9', '5.0', '2.3', '3.8', '4.1']

Comparing different algorithms:

First Fit (Greedy) Solution:
Number of bins used: 4
Execution time: 0.0000 seconds
Bins details:
Bin 0 [Used: 9.1/10.0] Items: Item 0(4.5), Item 1(2.7), Item 3(1.9)
Bin 1 [Used: 8.2/10.0] Items: Item 2(3.2), Item 4(5.0)
Bin 2 [Used: 6.1/10.0] Items: Item 5(2.3), Item 6(3.8)
Bin 3 [Used: 4.1/10.0] Items: Item 7(4.1)

Best Fit (Greedy) Solution:
Number of bins used: 4
Execution time: 0.0000 seconds
Bins details:
Bin 0 [Used: 9.1/10.0] Items: Item 0(4.5), Item 1(2.7), Item 3(1.9)
Bin 1 [Used: 8.2/10.0] Items: Item 2(3.2), Item 4(5.0)   
Bin 3 [Used: 4.1/10.0] Items: Item 7(4.1)

Dynamic Programming Solution:
Number of bins used: 4
Execution time: 0.0000 seconds
Bins details:
Bin 0 [Used: 7.2/10.0] Items: Item 0(4.5), Item 1(2.7)
Bin 1 [Used: 5.1/10.0] Items: Item 2(3.2), Item 3(1.9)
Bin 2 [Used: 7.3/10.0] Items: Item 4(5.0), Item 5(2.3)
Bin 3 [Used: 7.9/10.0] Items: Item 6(3.8), Item 7(4.1)

Branch and Bound Solution:
Number of bins used: 4
Execution time: 0.0000 seconds
Bins details:
Bin 0 [Used: 9.1/10.0] Items: Item 0(4.5), Item 1(2.7), Item 3(1.9)
Bin 1 [Used: 8.2/10.0] Items: Item 2(3.2), Item 4(5.0)
Bin 2 [Used: 6.1/10.0] Items: Item 5(2.3), Item 6(3.8)
Bin 3 [Used: 4.1/10.0] Items: Item 7(4.1)
PS D:\Phân Tích Thiết Kế Giải Thuật\BÀI CUỐI KÌ>
