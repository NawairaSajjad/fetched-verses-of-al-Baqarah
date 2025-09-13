import requests
from playsound import playsound

    
print('\t****'*10,'\n')
# print("\t\tبِسْمِ ٱللَّٰهِ الرَّحْمَٰنِ الرَّحِيمِ\t\t")
print("\t\t\tTRANSLATION OF LAST RUKU OF SURAH AL-BAQARAH\n")
print("\tIn the name of God, the Most Gracious, the Most Merciful")
 
        
        
responses = requests.get('http://api.alquran.cloud/v1//surah/2/en.asad')
if responses.status_code == 200 :
 ayah = responses.json()["data"]["ayahs"]
 for i in ayah :
     if i["numberInSurah"] in range(284,287):
                print(i["text"])
else:
         print(responses.status_code)           
      
listen = input('\n\n Do you want to listen the recitation of last two ayah  : ')
if listen == 'yes':
 playsound("audio/lastTwo.mp3")
# else:
#     print("Next time")    

