import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 日本語フォントを指定（WindowsならMeiryo、MacならHiragino Sansあたり）
plt.rcParams['font.family'] = 'Meiryo'   # Windowsの場合

#===========1. データ読み込み============
df = pd.read_csv("./Jleague_2021_result.csv")

#===========2. データ前処理============
#(A) 欠損値処理
#1) 欠損行を削除
df = df.dropna()

#2) 欠損が少ない場合は0で補完
#df = df.fillna(0)

#(B) 重複データ処理
print("\n重複データ数：", df.duplicated().sum())
df = df.drop_duplicates()

#(C) データ型変換
df["Date"] = pd.to_datetime(df["Date"], errors="coerce") #日付をdatetime型に
df["HomeGoal"] = pd.to_numeric(df["HomeGoal"], errors="coerce")
df["AwayGoal"] = pd.to_numeric(df["AwayGoal"], errors="coerce")

print("\nデータ型確認：")
print(df.dtypes)

#===========3. 条件抽出・フィルタリング============

#(A) 特定チーム(セレッソ大阪)の試合
cerezo_matches = df[(df["HomeTeam"] == "Cerezo Osaka") | (df["AwayTeam"] == "Cerezo Osaka")]
print("\nセレッソ大阪の試合：")
print(cerezo_matches.head())

#(B) 5月の試合のみ抽出
may_matches = df[df["Date"].dt.month == 5]
print("\n5月の試合：")
print(may_matches.head())

#(C) 得点合計が4点以上の試合
high_score_matches = df[(df["HomeGoal"] + df["AwayGoal"]) >= 4]
print("\n合計得点4点以上の試合：")
print(high_score_matches.head())

#===========4. ソート・ランキング============

#勝敗・勝ち点を計算
def calculate_points(row):
    if row["HomeGoal"] > row["AwayGoal"]:
        return 3, 0
    elif row["HomeGoal"] < row["AwayGoal"]:
        return 0, 3
    else:
        return 1, 1

#5月の試合に勝ち点を付与
may_matches[["HomePoints", "AwayPoints"]] = may_matches.apply(
    lambda row: pd.Series(calculate_points(row)), axis=1
)

#チームごとの集計(ホーム)
home_stats_may = may_matches.groupby("HomeTeam").agg(
    Points=("HomePoints", "sum"),
    GoalsFor=("HomeGoal", "sum"),
    GoalsAgainst=("AwayGoal", "sum")
).reset_index().rename(columns={"HomeTeam": "Team"})

#チームごとの集計(アウェイ)
away_stats_may = may_matches.groupby("AwayTeam").agg(
    Points=("AwayPoints", "sum"),
    GoalsFor=("AwayGoal", "sum"),
    GoalsAgainst=("HomeGoal", "sum")
).reset_index().rename(columns={"AwayTeam": "Team"})

#ホーム+アウェイを結合
team_stats_may = pd.merge(home_stats_may, away_stats_may, on="Team", suffixes=("_home", "_away"))

#合計列を作成
team_stats_may["TotalPoints"] = team_stats＿may["Points_home"] + team_stats_may["Points_away"]
team_stats_may["TotalGoalsFor"] = team_stats_may["GoalsFor_home"] + team_stats_may["GoalsFor_away"]
team_stats_may["TotalGoalsAgainst"] = team_stats_may["GoalsAgainst_home"] + team_stats_may["GoalsAgainst_away"]

#勝ち点ランキング
points_rank_may = team_stats_may.sort_values("TotalPoints", ascending=False)

print("\n===5月の勝ち点ランキング===")
print(points_rank_may[["Team", "TotalPoints"]])

#======グラフ表示========
# 色分け設定
colors = []
for i in range(len(points_rank_may)):
    if i < 3:  # 上位3チーム
        colors.append("red")
    elif i >= len(points_rank_may) - 3:  # 下位3チーム
        colors.append("blue")
    else:  # それ以外
        colors.append("gray")

# グラフ描画
plt.figure(figsize=(12,6))
plt.bar(points_rank_may["Team"], points_rank_may["TotalPoints"], color=colors, align='center')
plt.title("5月の勝ち点ランキング", fontsize=16)
plt.xlabel("チーム名", fontsize=12)
plt.ylabel("勝ち点", fontsize=12)
plt.xticks(rotation=45, ha="right")  # 右寄せで見やすく
plt.tight_layout()  # レイアウト自動調整
plt.show()