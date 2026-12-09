atilan_tl=float(input("Atılan TL miktarını giriniz: "))
doviz_kuru=float(input("Güncel döviz kurunu giriniz: "))
doviz_miktari=atilan_tl/doviz_kuru
print(f"Atılan TL miktarı: {atilan_tl} | Güncel döviz kuru: {doviz_kuru} | Hesaplanan döviz miktarı: {doviz_miktari}")