# UYB207 İşletim Sistemleri - FCFS CPU Zamanlama Simülasyonu

def fcfs_simulasyon(islemler):
    # Varış süresine göre işlemleri sırala
    islemler.sort(key=lambda x: x[1])
    
    gecen_zaman = 0
    toplam_bekleme = 0
    toplam_donus = 0
    
    print("-" * 65)
    print(f"{'İşlem':<10} {'Varış':<10} {'Süre':<10} {'Başlama':<10} {'Bitiş':<10} {'Bekleme':<10}")
    print("-" * 65)
    
    for ad, varis, sure in islemler:
        # Eğer CPU boşta bekliyorsa zamanı işlemin varış süresine ilerlet
        if gecen_zaman < varis:
            gecen_zaman = varis
            
        baslama = gecen_zaman
        bitis = baslama + sure
        bekleme = baslama - varis
        donus = bitis - varis
        
        toplam_bekleme += bekleme
        toplam_donus += donus
        gecen_zaman = bitis
        
        print(f"{ad:<10} {varis:<10} {sure:<10} {baslama:<10} {bitis:<10} {bekleme:<10}")
        
    print("-" * 65)
    n = len(islemler)
    print(f"Ortalama Bekleme Süresi (AWT) : {toplam_bekleme / n:.2f} birim")
    print(f"Ortalama Dönüş Süresi (TAT)   : {toplam_donus / n:.2f} birim")
    print("-" * 65)

# Örnek işlemler: (İşlem Adı, Varış Süresi, Çalışma Süresi)
ornek_islemler = [
    ("P1", 0, 5),
    ("P2", 1, 3),
    ("P3", 2, 8),
    ("P4", 3, 6)
]

print("=== FCFS (İlk Gelen İlk Hizmet Alır) Simülasyonu ===")
fcfs_simulasyon(ornek_islemler)
