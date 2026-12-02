INDIRIM_ORANI=0.15
urun_fiyatı=float(input("ürünün fiyatını giriniz"))
print(typ(urun_fiyatı))
indirim_tutarı=urun_fiyatı*INDIRIM_ORANI
indirimli_satis_fiyatı=urun_fiyatı-indirim_tutarı
print(f"indirim tutarı:{indirim_tutarı}TL")
print("indirimli satıs fiyatı:{indirimli_satis_fiyatı}TL")
