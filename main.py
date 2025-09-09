# 必要なライブラリ（道具）をインポートする
import requests
from bs4 import BeautifulSoup  # BeautifulSoupを追加

# 情報を取得したいWebサイトのURL
URL = "https://www.yahoo.co.jp/"

print("Webサイトから情報を取得します...")

try:
    # requests.get()で、指定したURLにアクセスして情報を取得する
    response = requests.get(URL)
    response.raise_for_status() # エラーチェック
    
    print("情報の取得に成功しました！")
    
    # BeautifulSoupを使って、取得したHTMLを解析（パース）する
    # response.textでHTMLの文字列を取得し、"html.parser"で解析するよう指定
    soup = BeautifulSoup(response.text, "html.parser")
    
    # soup.find_all()を使って、指定した要素をすべて見つけ出す
    # 最初の引数に「タグ名」、次のclass_引数に「クラス名」を指定します
    elements = soup.find_all("span", class_="fQMqQTGJTbIMxjQwZA2zk _1alzSpTqJzvSVUWqpx82d4") # 例：Yahooニュースの主要トピックス
    
    print("\n--- ニュース見出し一覧 ---")
    # 見つかったすべての要素を一つずつ処理する（forループ）
    for element in elements:
        # .get_text()で、HTMLタグを取り除いたテキスト部分だけを取得する
        title = element.get_text()
        print(title)
    print("--------------------------")


except requests.exceptions.RequestException as e:
    # アクセスに失敗した場合
    print(f"エラー：情報の取得に失敗しました。")
    print(e)