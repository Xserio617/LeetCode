Bu yöntem, algoritma dünyasında "Normalleştirme" (Replace Strategy) olarak bilinir. Bir problemi çözmek yerine, problemi "çözülebilir en basit hale" getirmeyi hedefler. Algoritma kurmakla uğraşmak istemeyenler için tam bir "can simidi" yöntemidir.

İşte 3. yöntemin (Replace / Değiştirme) detaylı analizi:
3. Konu Anlatımı: Replace (Normalleştirme Stratejisi)

Roma rakamlarındaki asıl karmaşa, küçük rakamın büyükten önce gelip "çıkarma" yapmasıdır (IV,IX,XL…). Bu yöntemle, bu istisnaları ortadan kaldırıp her şeyi bir "toplama" işlemine dönüştürürüz.
1. Temel Mantık: Problemi Temizle

Roma rakamlarında sadece 6 tane "çıkarma" durumu vardır. Eğer biz string içinde bu 6 durumu yakalayıp, onları sadece toplama yapılabilecek şekillere çevirirsek, döngü içinde if kontrolü yapmamıza gerek kalmaz.

    Örnek: "IV" (4) yerine string'e "IIII" (4) yazarsak değer değişmez ama artık sadece tek tek toplayabiliriz.

    Örnek: "IX" (9) yerine string'e "VIIII" (5+4=9) yazarsak yine sadece toplama yeterli olur.

2. Uygulama Adımları

    Ön Temizlik: String içindeki 6 özel durumu (IV, IX, XL, XC, CD, CM) standart toplama formatına çevir.

    Basit Toplama: Artık elimizde sadece yan yana gelince toplanan harfler var. String'deki her bir karakterin sayısal değerini bul ve topla.

    Sonuç: Toplamı döndür.

3. Python Kod Çözümü
Python

class Solution:
    def romanToInt(self, s: str) -> int:
        # 1. Adım: Çıkarma durumlarını toplama durumlarına çeviriyoruz
        # Bu işlem string'i "normalleştirir"
        s = s.replace("IV", "IIII").replace("IX", "VIIII")
        s = s.replace("XL", "XXXX").replace("XC", "LXXXX")
        s = s.replace("CD", "CCCC").replace("CM", "DCCCC")
        
        # 2. Adım: Değer haritası
        roman_map = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50, 
            'C': 100, 'D': 500, 'M': 1000
        }
        
        # 3. Adım: Her karakteri tek tek topla
        # Python'un sum() fonksiyonu ve list comprehension ile tek satırda!
        return sum(roman_map[char] for char in s)

4. Neden Bu Yöntemi Seçmelisin?

    Sıfır Mantık Hatası: if-else karmaşası, i+1 kontrolü veya tersten okuma gibi kafa karıştırıcı adımlar yoktur.

    Okunabilirlik: Koda bakan birisi ne yapıldığını anında anlar.

    Hız: Küçük ve orta ölçekli stringlerde (s uzunluğu 15-20 karakter ise) performansı diğer yöntemlerle neredeyse aynıdır.

5. Örnek Çalışma: s = "MCM" (1900)

    Replace Öncesi: "MCM"

    Replace İşlemi: s.replace("CM", "DCCCC") çalışır.

    Yeni String: "MDCCCC"

    Hesaplama:

        M = 1000

        D = 500

        C = 100

        C = 100

        C = 100

        C = 100

        TOPLAM: 1000+500+100+100+100+100=1900

6. Teknik Analiz

    Zaman Karmaşıklığı: O(n)

        replace fonksiyonu string üzerinde birkaç kez geçer, bu yüzden sabit bir çarpan ekler ama teknik olarak hala lineerdir.

    Alan Karmaşıklığı: O(n)

        Yeni bir string oluşturulduğu için (Python'da stringler değiştirilemez/immutable olduğu için) bellekte geçici bir yer kaplar.