# MODÜLLER: import, math, random, datetime

# zaman saat tarih bilgilerini elde etmek icin

import math
import random
from datetime import datetime, timedelta

print("math.sqrt(16):", math.sqrt(16))
print("math.ceil(4.2):", math.ceil(4.2))

print("random.randint(1,6):", random.randint(1, 6))     # 1 ve 6 dahil
print("random.choice:", random.choice(["a", "b", "c"]))

simdi = datetime.now()
print("Şu an:", simdi.strftime("%d.%m.%Y %H:%M"))
yarin = simdi + timedelta(days=1)
print("Yarın:", yarin.strftime("%d.%m.%Y"))

if __name__ == "__main__":
    print("Bu dosya doğrudan çalıştırıldı")
