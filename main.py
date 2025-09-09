# 必要なライブラリ（道具）をインポートする
import requests

# 情報を取得したいWebサイトのURL
# 今回は練習としてYahoo!ニュースのトップページを使います
URL = "https://www.yahoo.co.jp/"

print("Webサイトから情報を取得します...")

# try...exceptは、エラーが起きてもプログラムが止まらないようにするおまじないです
try:
    # requests.get()で、指定したURLにアクセスして情報を取得する
    # サーバーからの返事がresponseという変数に入る
    response = requests.get(URL)
    
    # HTTPステータスコードが良いか（200 OKか）を確認する
    # 200は「リクエスト成功」を意味する universal なコードです
    response.raise_for_status()
    
    print("情報の取得に成功しました！")
    
    # 取得したHTMLの中身を、最初の500文字だけ表示してみる
    # 全部表示すると長すぎるので、頭の部分だけ見て確認します
    print("--- 取得したHTML（先頭部分） ---")
    print(response.text[:500])
    print("---------------------------------")

except requests.exceptions.RequestException as e:
    # アクセスに失敗した場合（インターネット接続がない、URLが間違っているなど）
    print(f"エラー：情報の取得に失敗しました。")
    print(e)