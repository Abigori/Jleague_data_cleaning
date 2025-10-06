Jリーグ2021試合データ分析
このプロジェクトは、2021年Jリーグの試合結果データを用いて、特定チームや特定期間の試合を抽出・分析し、勝ち点ランキングや可視化を行うPythonスクリプトです。

📂 必要ファイル
Jleague_2021_result.csv

2021年Jリーグの試合結果データ
カラム例: Date, HomeTeam, AwayTeam, HomeGoal, AwayGoal

🛠 環境
Python 3.11.0

ライブラリ:
pandas
matplotlib

Windowsの場合、フォント設定は Meiryo を指定しています。Macの場合は Hiragino Sans などに変更してください。

plt.rcParams['font.family'] = 'Meiryo'  # Windows
# plt.rcParams['font.family'] = 'Hiragino Sans'  # Mac

⚡ 使い方
CSVデータをプロジェクトフォルダに配置します。
スクリプトを実行します。
コンソールにデータ処理結果が表示され、勝ち点ランキングのグラフが描画されます。

📝 処理内容
1. データ読み込み
df = pd.read_csv("./Jleague_2021_result.csv")

2. データ前処理
-欠損値の処理（削除または0で補完）
-重複データの削除
-データ型の変換 
 -Date → datetime)
 -HomeGoal / AwayGoal → 数値型

3. 条件抽出・フィルタリング
-特定チーム（例: セレッソ大阪）の試合抽出
-特定月（例: 5月）の試合抽出
-合計得点が4点以上の試合抽出

4. 勝敗・勝ち点計算
def calculate_points(row):
    if row["HomeGoal"] > row["AwayGoal"]:
        return 3, 0
    elif row["HomeGoal"] < row["AwayGoal"]:
        return 0, 3
    else:
        return 1, 1

-ホーム・アウェイの勝ち点を計算
-チームごとに勝ち点・得点・失点を集計
-合計値を算出し、勝ち点ランキングを作成

5. 可視化
-勝ち点ランキングを棒グラフで表示
-上位3チームを赤、下位3チームを青、その他を灰色で表示

plt.bar(points_rank_may["Team"], points_rank_may["TotalPoints"], color=colors)
plt.title("5月の勝ち点ランキング")
plt.show()

⚙️ カスタマイズ
フィルタ対象チームや月を変更する場合は、以下の部分を書き換え：

cerezo_matches = df[(df["HomeTeam"] == "Cerezo Osaka") | (df["AwayTeam"] == "Cerezo Osaka")]
may_matches = df[df["Date"].dt.month == 5]

上位・下位チームの色を変更する場合は、colors リストを編集。

📊 出力例
コンソール:
-重複データ数
-データ型確認
-特定チームの試合一覧
-5月の勝ち点ランキング

グラフ:
-棒グラフでチーム別勝ち点を表示