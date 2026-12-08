metin = input("Metin girin: ")

# Boşlukları siliyoruz ve büyük/küçük harf farkı olmasın diye hepsini küçük harf yapıyoruz
temiz_metin = metin.replace(" ", "").lower()

# Metnin tersini tutmak için boş bir string oluşturuyoruz
ters_metin = ""

# Harfleri tek tek alıp en başa ekleyerek metni tersten oluşturuyoruz
for harf in temiz_metin:
    ters_metin = harf + ters_metin

# Boş bir string palindrom sayılmadığı için önce uzunluğun 0'dan büyük olduğuna bakıyoruz
if len(temiz_metin) > 0 and temiz_metin == ters_metin:
    print("It's a palindrome")
else:
    print("It's not a palindrome")
