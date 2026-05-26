while True:

    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    # ===== KIỂM TRA NHẬP LIỆU =====
    if not choice.isdigit():
        print("[Lỗi] Vui lòng nhập số!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 4:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")
        continue

    # ===== CHỨC NĂNG 1 =====
    if choice == 1:

        print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
        print(f"{'Tên Cơ Sở':<30} | {'Doanh Thu':<12} | {'Trạng Thái'}")
        print("-" * 65)

        for i in range(len(branch_names)):

            status = "Đạt" if target_achieved[i] else "Không Đạt"

            print(f"{branch_names[i]:<30} | {daily_revenues[i]:<12} | {status}")

        total = sum(daily_revenues)

        print("-" * 65)
        print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total} VND")

    # ===== CHỨC NĂNG 2 =====
    elif choice == 2:

        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        print("\n--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")

        print(f"- Cơ sở có doanh thu CAO NHẤT: "
              f"{branch_names[max_index]} ({max_revenue} VND)")

        print(f"- Cơ sở có doanh thu THẤP NHẤT: "
              f"{branch_names[min_index]} ({min_revenue} VND)")

    # ===== CHỨC NĂNG 3 =====
    elif choice == 3:

        failed_branches = []

        for i in range(len(target_achieved)):

            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])

        print("\n--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ---")
        print(failed_branches)

    # ===== CHỨC NĂNG 4 =====
    elif choice == 4:

        print("\nHệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break