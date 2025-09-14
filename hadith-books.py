import requests
 
response = requests.get('https://hadithapi.com/api/books?apiKey=$2y$10$wFpzPIsfUZ3phbHdd50jKeiw4FrlG6dex6WCBUKetECwTY7C6bi')
if response.status_code == 200 :
    bookList = response.json()["books"]
    for i in bookList : 
        
     print(i["bookName"])
     
    