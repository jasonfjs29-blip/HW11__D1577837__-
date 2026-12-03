# HW11 Python 語法觀念：數位行銷隨堂實作
# 姓名：封傑昇
# 學號：D1577837
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# ===== 第二題：再行銷邀請名單 =====
BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,        "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,        "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,         "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                "unsubscribed": False},
]

for test_name, MAX_SENDS in [("測試一", 3), ("測試二", 4)]:
    print()
    print("學號", student_id, test_name, "預算", BUDGET, "人數上限", MAX_SENDS)
    # 每組測試都從頭初始化
    remaining = BUDGET
    sent_ids = []
    i = 0
    checked = 0
    while i < len(candidates):
        # 規則 1：達人數上限，立即中止，後面不再檢查
        if len(sent_ids) >= MAX_SENDS:
            break
        person = candidates[i]
        i += 1            # 先更新索引，避免 continue 後重複處理同一筆
        checked += 1
        if person["id"] in sent_ids:                 # 規則 2
            status = "重複"
        elif person["unsubscribed"]:                 # 規則 3
            status = "已退訂"
        elif person["cost"] > remaining:             # 規則 4：不 break，後面可能有更便宜的
            status = "預算不足"
        else:                                        # 規則 5
            status = "已發送"
            remaining -= person["cost"]
            sent_ids.append(person["id"])
        print(person["id"], status, "剩餘預算:", remaining, "累計成功:", len(sent_ids))
        if status != "已發送":
            continue
    print("成功ID清單:", sent_ids)
    print("總花費:", BUDGET - remaining, "剩餘預算:", remaining)
    print("實際檢查筆數:", checked, "未檢查筆數:", len(candidates) - checked)
