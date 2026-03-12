Roma Rakamından Tam Sayıya Dönüştürme: Soldan Sağa Bakış Stratejisi

Bu yöntem, Roma rakamlarını bir insanın okuma mantığına en yakın şekilde, karakterleri sırayla inceleyerek çözer. Temel esprisi, o anki rakamı işlerken "sağında kendisinden daha büyük bir rakam olup olmadığını" kontrol etmektir.
1. Altın Kural (Karar Mekanizması)

Roma rakamlarında sistem toplama üzerine kuruludur, ancak bir "çıkarma" istisnası vardır:

    Çıkarma: Eğer mevcut rakamın değeri, bir sonraki rakamdan küçükse (Örn: IV -> 1<5), mevcut rakamı toplamdan çıkarırız.

    Toplama: Eğer mevcut rakam, bir sonrakinden büyük veya ona eşitse (Örn: VI -> 5>1), mevcut rakamı toplama ekleriz.

2. Uygulama Adımları

    Değer Haritası (Map): Önce tüm Roma sembollerini ve sayısal değerlerini içeren bir sözlük oluşturulur (I:1,V:5…).

    Döngü: Sayının (string) ilk harfinden son harfine kadar bir tur atılır.

    İleriye Bakış (Lookahead): i < n - 1 kontrolü yapılarak, dizinin dışına taşmadan bir sonraki karakterin değerine bakılır.

    İşlem: Yukarıdaki "Altın Kural" uygulanarak total değişkeni güncellenir.

    Sonuç: Döngü bittiğinde elde edilen toplam döndürülür.

3. Python Kod Çözümü
Python

class Solution:
    def romanToInt(self, s: str) -> int:
        # Sembolleri tanımlıyoruz
        roman_map = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50, 
            'C': 100, 'D': 500, 'M': 1000
        }
        
        total = 0
        n = len(s)
        
        for i in range(n):
            # Eğer sağda bir rakam varsa ve o rakam şu ankinden büyükse
            if i < n - 1 and roman_map[s[i]] < roman_map[s[i+1]]:
                total -= roman_map[s[i]] # Çıkar
            else:
                total += roman_map[s[i]] # Topla
                
        return total    

4. Teknik Analiz (Performans)

    Zaman Karmaşıklığı (O(n)): String'in uzunluğu ne kadarsa o kadar işlem yapılır. 100 karakterlik bir Roma rakamı için döngü sadece 100 kez döner. Oldukça hızlıdır.

    Alan Karmaşıklığı (O(1)): Kullandığımız roman_map her zaman 7 elemanlıdır. Girdi ne kadar büyük olursa olsun, bellekte kapladığı yer değişmez.

5. Örnek Çalışma: s = "MCMXCIV"

    M (1000): Sağında C (100) var. 1000>100→ +1000

    C (100): Sağında M (1000) var. 100<1000→ -100

    M (1000): Sağında X (10) var. 1000>10→ +1000

    X (10): Sağında C (100) var. 10<100→ -10

    C (100): Sağında I (1) var. 100>1→ +100

    I (1): Sağında V (5) var. 1<5→ -1

    V (5): Sağında kimse yok. → +5

    SONUÇ: 1000−100+1000−10+100−1+5=1994