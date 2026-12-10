---
title: MAC540 — Testere Notch Ofset Matrisi
lang: tr
pdf: mac540-saw-notch-offset-tr.pdf
---

# MAC540 — Testere Notch Ofset Matrisi

<div class="document-tools" markdown="1">
[English](saw_notch_offset_en.md) · **[PDF indir](downloads/mac540-saw-notch-offset-tr.pdf)**
</div>

Bu rehber, MAC540'ta 500 mm testereyle açılan notch yüzeylerinin post processor (PP) içindeki ofset matrisiyle nasıl ayarlandığını anlatır. Servis personeli içindir.

Geçerli sürüm: **PP 27.1-sc ve sonrası.** cnc dosyasının başlığında `PP-Ver. 27.1-sc` yazar.

## 1. Ne işe yarar

- 500 mm testereyle açılan notch yüzeyleri, makinedeki küçük ayar farkları yüzünden birkaç onda bir mm kayabilir.
- PP, her notch'a testerenin açısına (A/C) göre bir ofset ekler. Böylece yüzey olması gereken yere gelir.
- Notch = camQuix'teki iş tipi **Notch**.
- Etkilenmeyenler: uç (tam) kesimler, parça arası tam kesimler, frezeler ve 140 mm disk.

## 2. Üstten görünüş

![Profilin üstten görünüşü: baş ve son uçlarda ön ve arka köşelerde notch, X yüzeyi, Y yüzeyi ve köşe çentiği](images/notch_top_view_tr.svg)

| Terim | Anlamı |
| --- | --- |
| Baş / son ucu | Profilin iki ucu. Baş = X küçük taraf, son = X büyük taraf. |
| Ön / arka | Ön = Y küçük taraf (Y = 0). Arka = Y büyük taraf. |
| X yüzeyi | Notch'un X eksenine dik yüzeyi. Notch boyunu (X ölçüsü) belirler. |
| Y yüzeyi | Notch'un Y eksenine dik yüzeyi. Notch derinliğini (Y ölçüsü) belirler. |
| Köşe çentiği | İki kesim köşede birbirini geçince kalan ince yarık. Her köşede iki yönde olabilir: X yönü ve Y yönü. |
| Köşe notch | Profilin köşesinden açılan dikdörtgen notch: bir X yüzeyi ve bir Y yüzeyi. Bölüm 2'deki çizim. |
| Kademe | Profilin ucunda üstten açılan basamak: bir X yüzeyi ve bir üst yatay kesim (A = 0). |

## 3. Matris

Matris PP betiğinin üst kısmındadır (`sawNotchOffsets`). Her satır bir açıdır:

```
[A, C, dX, dY, dZ, taraf, tip]
```

| Alan | Anlamı |
| --- | --- |
| A, C | Notch'un cnc'deki `#CS ON [x,y,z,A,0,C]` satırındaki A ve C değerleri. |
| dX, dY, dZ | Notch başlangıç noktasına eklenen ofset (mm). dZ köşe notch'ta 0; kademenin üst yatay kesiminde (A = 0) derinliği ayarlar. |
| taraf | 0 = ön + arka, 1 = yalnız ön, 2 = yalnız arka. |
| tip | 0 = hepsi, 1 = yalnız köşe notch, 2 = yalnız kademe. Yazılmazsa 0. |

Kurallar:

- 360° eşdeğer açılar aynı sayılır: C 90 = C −270.
- Matriste olmayan açı = ofset 0.
- Aynı açı (ve aynı taraf, tip) iki satırda varsa **üstteki satır** geçer.
- Ön / arka ayrımı: notch'un Y konumu profil genişliğinin yarısından küçükse ön, değilse arka.
- Köşe / kademe ayrımını PP kendisi yapar (camQuix'teki kesim çizgisinin yönünden). Ayırt edemezse (eğik kesim) **üstteki köşe satırı** geçer.
- Ondalık ayırıcı **nokta**: `0.25`. Virgül yazmayın; virgül değerleri böler.
- Satırlar arasında virgül olur, **son satırdan sonra virgül olmaz**.
- Yazım hatasında camQuix "Error in Post Processor" verir ve NC yazmaz.

## 4. Hangi satır hangi yüzey

| Köşe / yüzey | A | C | taraf | Ayarlanan bileşen |
| --- | --- | --- | --- | --- |
| Baş X yüzeyi (ön / arka) | 90 | −90 | 1 / 2 | dX (yüzey), dY (Y yönü çentik) |
| Son X yüzeyi (ön / arka) | 90 | −270 | 1 / 2 | dX (yüzey), dY (Y yönü çentik) |
| Baş-arka Y yüzeyi | 90 | −180 | 0 | dY (yüzey), dX (X yönü çentik) |
| Baş-ön Y yüzeyi | −90 | −180 | 0 | dY (yüzey), dX (X yönü çentik) |
| Son-ön Y yüzeyi | 90 | 0 | 0 | dY (yüzey), dX (X yönü çentik) |
| Son-arka Y yüzeyi | −90 | 0 | 0 | dY (yüzey), dX (X yönü çentik) |

Köşe notch satırlarının tipi 1'dir. Kademe satırları:

| Kademe yüzeyi | A | C | taraf | tip | Ayarlanan bileşen |
| --- | --- | --- | --- | --- | --- |
| Baş X yüzeyi | 90 | −90 | 0 | 2 | dX (yüzey) |
| Son X yüzeyi | 90 | −270 | 0 | 2 | dX (yüzey) |
| Baş üst yatay kesim | 0 | −90 | 0 | 0 | dZ (kademe derinliği) |
| Son üst yatay kesim | 0 | −270 | 0 | 0 | dZ (kademe derinliği) |

X yüzeyleri ön ve arkada aynı A/C ile kesilir. Bu yüzden ön ve arka için iki ayrı satır (taraf 1 ve 2) gerekir.

Kademenin X yüzeyi, köşe notch'un X yüzeyiyle de aynı A/C ile kesilir. Tip sütunu olmadan kademe, köşe notch'un X ofsetini alır ve X yüzeyi yaklaşık 1 mm kayar (köşe ofsetleri ±1 mm civarındadır). Bu yüzden kademe X için ayrı satır (tip 2) gerekir.

Örnek matris (bir makinenin ayar sonrası değerleri; **örnektir**, her makinede ölçülerek bulunur):

```
sawNotchOffsets = [
//    A     C      dX     dY    dZ  taraf tip
    [ 90, -180, -0.13,  1.00, 0.0, 0, 1],   // bas-arka Y yuzeyi (kose)
    [-90, -180, -0.15, -0.85, 0.0, 0, 1],   // bas-on Y yuzeyi (kose)
    [ 90,    0,  0.25, -0.70, 0.0, 0, 1],   // son-on Y yuzeyi (kose)
    [-90,    0,  0.35,  1.25, 0.0, 0, 1],   // son-arka Y yuzeyi (kose)
    [ 90,  -90, -0.95,  0.00, 0.0, 1, 1],   // bas X yuzeyi on (kose)
    [ 90,  -90, -0.95,  0.20, 0.0, 2, 1],   // bas X yuzeyi arka (kose)
    [ 90, -270,  1.00,  0.00, 0.0, 1, 1],   // son X yuzeyi on (kose)
    [ 90, -270,  1.17,  0.35, 0.0, 2, 1],   // son X yuzeyi arka (kose)
    [ 90,  -90,  0.00,  0.00, 0.0, 0, 2],   // bas X yuzeyi (kademe)
    [ 90, -270,  0.00,  0.00, 0.0, 0, 2],   // son X yuzeyi (kademe)
    [  0,  -90,  0.00,  0.00, 0.0, 0, 0],   // bas ust yatay kesim (kademe)
    [  0, -270,  0.00,  0.00, 0.0, 0, 0]    // son ust yatay kesim (kademe)
];
```

## 5. Ölçüm

- Kumpasla ölçün.
- Notch yüzeyinin **düz kısmından** ölçün; köşedeki çentikten uzakta, köşeden yaklaşık 10 mm içeride.
- Her köşe için iki ölçü alın:

| Ölçü | Nereden nereye |
| --- | --- |
| X (notch boyu) | Parça ucundan X yüzeyine. |
| Y (notch derinliği) | Ön köşede ön yüzden, arka köşede arka yüzden Y yüzeyine. |
| Kademe X | Parça ucundan kademenin X yüzeyine. |
| Kademe derinliği | Profilin üst yüzünden kademenin yatay yüzüne. |

- **Sapma** = ölçülen − nominal. Nominal, cnc'deki notch ölçüsüdür.
- **Profil genişliği:** arka köşenin Y derinliği arka yüzden ölçülür, makine ise ön dayamaya göre keser. Profil nominalden geniş ya da dar ise iki arka köşenin Y sapması birlikte aynı miktar kayar. İki arka Y birlikte sapıyor, ön Y'ler doğruysa önce profil genişliğini kumpasla ölçün; fark profilden geliyorsa matrise dokunmayın.
- **Çentik** = köşede ölçülen − düz yüzeyde ölçülen (o yöndeki yarık uzunluğu).

## 6. Düzeltme kuralları

| Ne ölçüldü | Hangi satır | Yeni değer |
| --- | --- | --- |
| Baş X yüzeyi sapması | Baş X yüzeyi (taraf 1 / 2), dX | eski dX − X sapması |
| Son X yüzeyi sapması | Son X yüzeyi (taraf 1 / 2), dX | eski dX + X sapması |
| Ön köşe Y yüzeyi sapması | O köşenin Y yüzeyi, dY | eski dY − Y sapması |
| Arka köşe Y yüzeyi sapması | O köşenin Y yüzeyi, dY | eski dY + Y sapması |
| X yönü çentik, baş köşe | O köşenin Y yüzeyi, dX | eski dX − çentik |
| X yönü çentik, son köşe | O köşenin Y yüzeyi, dX | eski dX + çentik |
| Y yönü çentik, ön köşe | O köşenin X yüzeyi (taraf 1), dY | eski dY − çentik |
| Y yönü çentik, arka köşe | O köşenin X yüzeyi (taraf 2), dY | eski dY + çentik |
| Kademe baş X yüzeyi sapması | Baş X kademe (tip 2), dX | eski dX − X sapması |
| Kademe son X yüzeyi sapması | Son X kademe (tip 2), dX | eski dX + X sapması |
| Kademe derinliği sapması (o uç) | O ucun üst yatay kesimi (A 0), dZ | eski dZ + derinlik sapması |

- X yönü çentik: Y yüzeyi kesimi X yüzeyini geçmiştir.
- Y yönü çentik: X yüzeyi kesimi Y yüzeyini geçmiştir.
- dZ artı = yatay kesim yukarı kayar, kademe sığlaşır. Kademe derin geldiyse (sapma artı) dZ artar.
- Bir satırın yüzeye paralel bileşeni yüzeyi kaydırmaz; yalnız kesimin köşede nerede bittiğini değiştirir.
- **Yüzeyi kaydırınca o köşenin çentiği de aynı miktar değişir.** Örnek: son X yüzeyini dX ile 0,17 mm sona doğru kaydırırsanız, Y yüzeyi kesimi yerinde kaldığı için o köşede yaklaşık 0,17 mm X yönü çentik açılır. Yüzey düzeltmesiyle birlikte o köşenin diğer satırını da (burada Y yüzeyi satırının dX'i) aynı miktar düzeltin, ya da bir sonraki ölçümde çentiğe bakın.

Dikkat:

- **Çentiği sıfırın altına indirmeyin.** İki kesim köşede buluşmazsa hurda blok kopmaz. 0–0,05 mm çentik bırakın. Değişiklikten sonra hurdanın temiz koptuğunu kontrol edin.
- Ölçüm turdan tura ±0,1 mm oynar. **0,1 mm altındaki sapmayı düzeltmeye çalışmayın.**
- Bir seferde yalnız ölçtüğünüz köşelerin satırlarını değiştirin.

> **Örnek hesap**
>
> Nominal notch: 30 × 30 mm. Son-arka köşe ölçüldü:
>
> - X, düz yüzeyde: 30,17 mm → sapma +0,17 mm.
> - Y, düz yüzeyde: 30,10 mm; Y, köşede: 30,45 mm → Y yönü çentik = 30,45 − 30,10 = 0,35 mm.
>
> Son X yüzeyi → yeni dX = eski dX + sapma = 1,00 + 0,17 = **1,17**.
>
> Arka köşede Y yönü çentik → son X yüzeyi arka satırının dY'si = eski dY + çentik = 0,00 + 0,35 = **0,35**.
>
> Satır (A 90, C −270, taraf 2): `[90, -270, 1.17, 0.35, 0.0, 2]`

## 7. Uygulama adımları

1. `C:\ProgramData\camProx\Machpar\MAC540.pp` dosyasını `Machpar` dışındaki bir klasöre tarihli adla yedekleyin (ör. `C:\ProgramData\camProx\Yedek_PP\MAC540_2026-12-10.pp`).
2. Değişiklikten önce, ölçtüğünüz işin cnc dosyasını saklayın (karşılaştırma için).
3. camProx PP düzenleyicisinden `MAC540.pp`'yi açın. Düzenleyici şifrelidir; şifre servis birimindedir.
4. `sawNotchOffsets` satırlarını düzenleyin. Ondalıkta nokta kullanın; son satırdan sonra virgül koymayın. Yeni satır eklerken 7 değer yazın (taraf ve tip dahil).
5. Kaydedin.
6. camQuix'i kapatıp yeniden açın.
7. İşi yeniden post edin.
8. cnc dosyasını kontrol edin:
    - Başlıkta `PP-Ver. 27.1-sc` yazmalı.
    - Değiştirdiğiniz notch'un `#CS ON` satırında X/Y = nominal + ofset olmalı. Eski cnc ile fark, matristeki değişiklik kadar olmalı.
    - Uç kesim satırları değişmemiş olmalı.
9. Kesin, ölçün. Gerekirse 5. bölümden tekrarlayın.

**Geri dönüş:** yedeği `MAC540.pp` adıyla `Machpar` klasörüne geri kopyalayın, camQuix'i kapatıp açın.

## 8. Sınırlar

- Profil camQuix'te ters çevrilmiş (Turn) post edilirse ön ve arka yer değiştirebilir. Bu durumda arka X yüzeyi satırının ofsetinin doğru notch'a gittiğini cnc'de kontrol edin.
- Profil genişliği okunamazsa ön / arka ayrımı yapılmaz; o açıdaki **üstteki satır** geçer.
- Tip sütunu 2026-12-10 sürümüyle geldi. Eski 6 değerli satırlar çalışır (tip = 0, köşe ve kademeye birlikte uygulanır).
- Değerler profile ve notch boyuna göre ±0,1–0,2 mm değişebilir. Farklı bir profilde ilk kesimde ölçüm yapın.
