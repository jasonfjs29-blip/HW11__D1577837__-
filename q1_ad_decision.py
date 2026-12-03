# HW11 Python 語法觀念：數位行銷隨堂實作
# 姓名：封傑昇
# 學號：D1577837
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# ===== 第一題：廣告素材決策 =====
N = 100 + S
CPA_LIMIT = 80 + S
ads = [
    {"id": f"{student_id}-A", "impressions": 0,     "clicks": 0,           "spend": 0,                       "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100*N, "clicks": 2*N,         "spend": CPA_LIMIT,               "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100*N, "clicks": 2*N,         "spend": 2*CPA_LIMIT,             "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100*N, "clicks": N*(1+S%2),   "spend": CPA_LIMIT,               "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100*N, "clicks": 3*N,         "spend": 2*CPA_LIMIT + 2*(S%3-1), "orders": 2},
]

# 兩組測試只改 CTR 門檻，其餘完全相同
tests = [("測試一", 0.02), ("測試二", 0.025)]

for test_name, CTR_MIN in tests:
    print()
    print("學號", student_id, test_name, "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
    for ad in ads:
        # 前置判斷，避免除以零；無定義時為 None，不當成 0
        if ad["impressions"] == 0:
            ctr = None
        else:
            ctr = ad["clicks"] / ad["impressions"]
        if ad["orders"] == 0:
            cpa = None
        else:
            cpa = ad["spend"] / ad["orders"]

        # 決策優先順序：尚無曝光 > 加碼 > 改落地頁 > 換素材（比較前不四捨五入）
        if ad["impressions"] == 0:
            decision = "尚無曝光"
        elif ctr >= CTR_MIN and ad["orders"] > 0 and ad["spend"] / ad["orders"] <= CPA_LIMIT:
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"
        print(ad["id"], "CTR:", ctr, "CPA:", cpa, "決策:", decision)
