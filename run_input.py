#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script tự động chạy file input_mau.txt với các thuật toán bin packing
"""

from bin_packing_comparison import *

def main():
    # Đọc dữ liệu từ file input_mau.txt
    print("=" * 60)
    print("CHẠY FILE INPUT_MAU.TXT TỰ ĐỘNG")
    print("=" * 60)
    
    input_file = 'input_mau.txt'
    
    # Đọc từ file
    items, bin_capacity = read_from_file(input_file)
    
    if items:
        print(f"\n✓ Đã đọc {len(items)} vật phẩm từ file {input_file}")
        print(f"✓ Dung lượng thùng: {bin_capacity}")
        
        # Hiển thị các vật phẩm
        print("\nDanh sách vật phẩm:")
        for item in items:
            print(f"  - Vật {item.id}: {item.size}")
        
        # Chạy các thuật toán
        print("\n" + "=" * 60)
        print("ĐANG CHẠY CÁC THUẬT TOÁN...")
        print("=" * 60)
        results = run_algorithms(items, bin_capacity)
        
        # In bảng so sánh
        print_comparison_table(results)
        
        # In chi tiết từng thuật toán
        for algo_name, bins, time_taken in results:
            print(f"\n{'='*60}")
            print(f"CHI TIẾT: {algo_name}")
            print('='*60)
            print(f"Số thùng sử dụng: {len(bins)}")
            print(f"Thời gian thực thi: {time_taken:.4f} giây")
            print("\nChi tiết các thùng:")
            for bin in bins:
                print(f"  {bin}")
        
        # Lưu ra file output
        output_file = 'output_ketqua.txt'
        save_detailed_results(results, output_file)
        print(f"\n{'='*60}")
        print(f"✓ ĐÃ LƯU KẾT QUẢ CHI TIẾT VÀO FILE: {output_file}")
        print('='*60)
    else:
        print(f"✗ Lỗi: Không thể đọc file {input_file}")

if __name__ == "__main__":
    main()
