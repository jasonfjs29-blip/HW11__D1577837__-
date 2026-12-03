# HW11 Python 語法觀念：數位行銷隨堂實作
# 姓名：封傑昇
# 學號：D1577837
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# ===== 第三題：折扣碼轉換報表 =====
for test_name, r6_visits in [("測試一", 2), ("測試二", 3)]:
    # 每組測試都重新建立資料並從零統計
    records = [
        {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
        {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
        {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
        {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
        {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
        {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
        {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
        {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
        {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
    ]
    records[5]["visits"] = r6_visits

    print()
    print("學號", student_id, test_name, "R6設定", records[5])
    counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
    total_visits = 0
    total_orders = 0

    for record in records:
        visits = record["visits"]
        orders = None
        rate = None
        if record["raw_orders"] is None:             # 1. 缺漏：不轉型
            status = "缺漏"
        else:
            try:
                orders = int(record["raw_orders"])   # 2. 轉型
            except ValueError:
                status = "格式錯誤"
                orders = None
            else:
                if not (0 <= orders <= visits):      # 3. 範圍檢查
                    status = "範圍錯誤"
                    orders = None
                else:                                # 4. 有效
                    status = "有效"
                    total_visits += visits
                    total_orders += orders
                    if visits > 0:
                        rate = orders / visits
        counts[status] += 1
        print(record["id"], status, "兌換次數:", orders, "單筆轉換率:", rate)

    print("筆數統計:", counts, "合計:", sum(counts.values()), "資料筆數:", len(records))
    print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders)
    if total_visits == 0:
        overall = None
    else:
        overall = total_orders / total_visits
    print("加總轉換率:", overall)
