import pandas as pd

# 假設有五個路段的原始資料
data = {
    "路段": ["A", "B", "C", "D", "E"],
    "事故次數": [2, 5, 8, 11, 14],
    "事故嚴重程度": [10, 20, 30, 40, 50],
    "超速比例": [5, 10, 15, 20, 25],
    "道路坡度": [2, 4, 6, 8, 10],
    "彎道曲率": [1, 2, 3, 4, 5],
    "車流量": [100, 200, 300, 400, 500]
}

df = pd.DataFrame(data)

# Min-Max 標準化函數
def normalize(series):
    min_value = series.min()
    max_value = series.max()

    if max_value == min_value:
        return pd.Series(0, index=series.index)

    return (series - min_value) / (max_value - min_value) * 100

# 將各項數據轉換成0～100分
columns = [
    "事故次數",
    "事故嚴重程度",
    "超速比例",
    "道路坡度",
    "彎道曲率",
    "車流量"
]

for col in columns:
    df[col + "分數"] = normalize(df[col])

# 計算綜合危險程度
df["危險總分"] = (
    df["事故次數分數"] * 0.30 +
    df["事故嚴重程度分數"] * 0.25 +
    df["超速比例分數"] * 0.20 +
    df["道路坡度分數"] * 0.10 +
    df["彎道曲率分數"] * 0.10 +
    df["車流量分數"] * 0.05
)

# 依危險程度排序
df = df.sort_values("危險總分", ascending=False)

print(df[["路段", "危險總分"]])

