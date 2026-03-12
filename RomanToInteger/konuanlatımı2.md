Bu yöntem, algoritma dünyasında "Geri Vites" (Right-to-Left) stratejisi olarak bilinir. Birinci yöntemdeki "ileri bakma" (i+1) zorunluluğunu ve dolayısıyla hata yapma riskini ortadan kaldıran, daha "zarif" bir yaklaşımdır.

İşte 2. yöntemin (Sağdan Sola Tarama) derinlemesine analizi:
2. Konu Anlatımı: Sağdan Sola Tarama (Geri Vites Stratejisi)

Roma rakamlarını sondan başa doğru okuduğumuzda, çıkarma kuralı çok daha basit bir hal alır. Çünkü sağdaki rakam her zaman "referans" noktamızdır.
1. Temel Mantık: Geçmişi Hatırla

Sondan başa giderken, karşılaştığımız her rakamı bir önceki (yani sağındaki) rakamla kıyaslarız.

    Kural: Eğer şu anki rakam, sağındaki rakamdan küçükse, bu bir çıkarma durumudur (Örn: IV -> Tersten okurken V’den sonra I gelir, 1<5 olduğu için çıkarılır).

    Kural: Eğer şu anki rakam, sağındakinden büyük veya eşitse, toplama devam edilir.

2. Uygulama Adımları

    Başlangıç Değerleri: total = 0 ve prev_value = 0 (başlangıçta sağda rakam olmadığı için 0 kabul edilir) değişkenleri tanımlanır.

    Ters Döngü: String'in en sonundan başına doğru bir döngü kurulur (Python'da reversed() fonksiyonu ile çok kolaydır).

    Kıyaslama: Mevcut değer (curr_value), bir önceki değerden (prev_value) küçük mü diye bakılır.

    Güncelleme: İşlem yapıldıktan sonra, mevcut değer bir sonraki adımın "önceki değeri" (prev_value) olur.

3. Python Kod Çözümü
Python

class Solution:
    def romanToInt(self, s: str) -> int:
        roman_map = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50, 
            'C': 100, 'D': 500, 'M': 1000
        }
        
        total = 0
        prev_value = 0 # Sağdaki karakterin değeri
        
        # String'i tersten okuyoruz
        for char in reversed(s):
            curr_value = roman_map[char]
            
            # Eğer mevcut değer, sağındakinden küçükse (Örn: IV'deki I)
            if curr_value < prev_value:
                total -= curr_value
            else:
                total += curr_value
            
            # Bir sonraki adım için mevcut değeri 'önceki' olarak kaydet
            prev_value = curr_value
            
        return total

4. Neden Bu Yöntem Daha Güvenli?

    Index Hatası Yok: i + 1 gibi kontroller yapmadığımız için string dışına çıkma (IndexError) ihtimalimiz sıfırdır.

    Daha Temiz Mantık: "Geleceği tahmin etmek" yerine "neyin üzerinden geçtiğini bilmek" her zaman daha az kafa karıştırır.

5. Örnek Çalışma: s = "IX" (9)

Tersten okuyoruz: X → I

    Karakter: X (10)

        curr_value = 10, prev_value = 0

        10≥0 olduğu için → total = 10

        prev_value artık 10.

    Karakter: I (1)

        curr_value = 1, prev_value = 10

        1<10 olduğu için (Çıkarma!) → total = 10 - 1 = 9

        prev_value artık 1.

SONUÇ: 9
6. Teknik Analiz

    Zaman Karmaşıklığı: O(n) (Yine tek bir tur atıyoruz).

    Alan Karmaşıklığı: O(1) (Ekstra bir yapı kullanmıyoruz).