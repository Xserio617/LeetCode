def dogrusal_birlestirme(nums1: list[int], nums2: list[int]) -> float:
    """
    Yöntem 2: Doğrusal Birleştirme
    - Merge sort tarzı iki pointer ile birleştirme
    - Zaman: O(m+n)
    - Alan: O(1)  ← ek dizi oluşturmuyoruz
    """
    m, n = len(nums1), len(nums2)
    toplam = m + n
    
    # ← Medyanın bulunduğu konumları belirle
    # Çift toplam: (toplam//2 - 1) ve (toplam//2) indekslerinin ortalaması
    # Tek toplam: toplam//2 indeksi
    hedef = toplam // 2
    
    i = 0   # ← nums1 pointer'ı
    j = 0   # ← nums2 pointer'ı
    onceki = 0   # ← bir önceki eleman (çift eleman sayısı için)
    guncel = 0   # ← mevcut eleman
    
    for sayac in range(hedef + 1):
        onceki = guncel
        
        # ← nums1 tükendiyse nums2'den al
        if i >= m:
            guncel = nums2[j]
            j += 1
        # ← nums2 tükendiyse nums1'den al
        elif j >= n:
            guncel = nums1[i]
            i += 1
        # ← Her ikisinden küçüğünü seç (merge adımı)
        elif nums1[i] <= nums2[j]:
            guncel = nums1[i]
            i += 1
        else:
            guncel = nums2[j]
            j += 1
    
    # ← Tek eleman sayısı → sadece güncel
    if toplam % 2 == 1:
        return float(guncel)
    else:
        # ← Çift eleman sayısı → önceki ve güncel'in ortalaması
        return (onceki + guncel) / 2.0


# ─── Hızlı Test ───
print("nums1=[1,3], nums2=[2]   →", dogrusal_birlestirme([1,3], [2]))
print("nums1=[1,2], nums2=[3,4] →", dogrusal_birlestirme([1,2], [3,4]))
print("nums1=[], nums2=[1]      →", dogrusal_birlestirme([], [1]))
print("nums1=[3], nums2=[-2,-1] →", dogrusal_birlestirme([3], [-2,-1]))
