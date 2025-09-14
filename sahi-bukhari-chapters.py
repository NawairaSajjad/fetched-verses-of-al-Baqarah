import requests

response = requests.get('https://hadithapi.com/api/sahih-bukhari/chapters?apiKey=$2y$10$wFpzPIsfUZ3phbHdd50jKeiw4FrlG6dex6WCBUKetECwTY7C6bi')
if response.status_code == 200 :
    chalptersList = response.json()["chapters"]
    userChoice = input("Which chapter you want to read : ")
    for i in chalptersList :
     if i["chapterNumber"] == userChoice :
      print(i["chapterEnglish"],' -',i["bookSlug"])