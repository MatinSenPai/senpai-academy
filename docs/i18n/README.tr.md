<p align="center" dir="ltr">
  <a href="../../README.fa.md">فارسی</a> · <a href="../../README.md">English</a> · <a href="README.ar.md">العربية</a> · <a href="README.es.md">Español</a> · <a href="README.pt-BR.md">Português&nbsp;(Brasil)</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <strong>Türkçe</strong> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.hi.md">हिन्दी</a>
</p>

<h1 align="center"><img src="../../assets/senpai-academy.png" width="100%" alt="SenPai Academy"></h1>

<p align="center"><strong>Kendi yapay zekâ asistanınla istediğin konuyu öğren</strong></p>

<p align="center" dir="ltr">
  <a href="https://github.com/NousResearch/hermes-agent"><img src="../../assets/agents/hermesagent.svg" width="138" height="32" alt="Hermes Agent"></a>
  <a href="https://github.com/anthropics/claude-code"><img src="../../assets/agents/claudecode-color.svg" width="131" height="32" alt="Claude Code"></a>
  <a href="https://github.com/anomalyco/opencode"><img src="../../assets/agents/opencode.svg" width="113" height="32" alt="OpenCode"></a>
  <a href="https://github.com/openai/codex"><img src="../../assets/agents/codex-color.svg" width="83" height="32" alt="Codex"></a>
  <a href="https://github.com/google-gemini/gemini-cli"><img src="../../assets/agents/geminicli-color.svg" width="117" height="32" alt="Gemini CLI"></a>
  <a href="https://github.com/cline/cline"><img src="../../assets/agents/cline.svg" width="74" height="32" alt="Cline"></a>
</p>

**[Başlangıç paketini indir](https://github.com/MatinSenPai/senpai-academy/releases/download/v0.7.0/academy-starter.zip)** · [▶ İngilizce video · 58 sn](https://matinsenpai.github.io/senpai-academy/?v=0.7.0#film) · [فارسی](https://matinsenpai.github.io/senpai-academy/fa.html?v=0.7.0#film)

ZIP dosyasını çıkar. Başlamak için Markdown dosyaları ve kendi asistanın yeterli. Python kurman gerekmiyor.

Proje klasörünü Markdown dosyalarını okuyabilen bir yapay zekâ asistanında aç. Asistandan [AGENTS.md](../../AGENTS.md) dosyasını okumasını iste ve ne öğrenmek istediğini söyle. Anlatım, kaynaklar ve ders notları için ayrı ayrı dil seçebilirsin. Tüm seçenekleri görmek için menüyü iste veya `/academy` yaz.

Yalnızca sohbet kullanıyorsan [CHAT.md](../../adapters/CHAT.md) içindeki yönergeleri yapıştır ve dosya açmasını istemeden hedefini anlat.

<details>
<summary>Örnekleri ve isteğe bağlı araçları tüm Git geçmişini indirmeden al</summary>

```sh
git clone --depth 1 --single-branch https://github.com/MatinSenPai/senpai-academy.git
cd senpai-academy
```

</details>

## Bir alıştırma dene

Sıfırdan başlıyorsan “Önce kısa bir örnekle anlat, sonra bir adımı kendim deneyeyim” diyebilirsin. Doğrudan pratik yapmak için aşağıdaki mesajı kullan.

```text
AGENTS.md dosyasını oku. Fransızca tren bileti alma pratiği yapmak istiyorum. Gişe görevlisi rolünde bana Fransızca bir soru sor. Cevabımı bekle, sonra Türkçe geri bildirim ver. Hiçbir şey kaydetme.
```

Tek bir soru veya alıştırmayla hemen başlayabilirsin. Takılırsan “Bana tek bir ipucu ver, sonra tekrar deneyeyim” diyebilirsin.

Bir Python döngüsündeki hatayı bulmayı, bir fizik grafiğini yorumlamayı veya iş görüşmesi yapmayı da deneyebilirsin.

## Bir ders programı oluştur

Rehberin hedefini netleştirmene yardımcı olur ve sana kısa bir öneri sunar. Öneriyi onayladıktan sonra seviye tespiti yapabilir veya bu adımı atlayabilirsin. Ardından yol haritasının tamamını ve ilk bölümün ayrıntılarını görürsün.

## Kaldığın yerden devam et

Yalnızca sohbette çalışabilirsin. İlerlemeni kaydetmek istersen proje dışında özel bir klasöre veya [Obsidian kasandaki](../../OBSIDIAN.md) bir alt klasöre yazma izni ver. Son denemenin ve aldığın ipuçlarının kaydedilmesini iste. Döndüğünde kursun adını söyle. Dosya kullanmadan devam etmek için yeni sohbete yapıştırabileceğin bir özet iste. Kurs bittikten sonra tekrar yapıp yapmayacağına sen karar verirsin.

İpucu aldıysan yeni bir soruyu tek başına çözmeyi dene. Son görevi yapmadan kursu bitirebilirsin. Konuya hâkim olduğunu doğrulamak için bu görevi başarman gerekir.

<p align="center"><a href="#start">Başla</a> · <a href="#uses">Kullanımlar</a> · <a href="#lesson">Ders</a> · <a href="#course">Yolculuk</a> · <a href="#notebook">Devam et</a> · <a href="#faq">SSS</a></p>

<a id="start"></a>

## Buradan başla

1. Başlangıç paketini indirip aç veya yalnızca sohbet yönergelerini kullan.
2. `AGENTS.md` dosyasının bulunduğu klasörü ajanında aç.
3. Hedefini ve kendi başına ne yapabilmek istediğini anlat.

Başlamak için Python veya Obsidian kurman gerekmez. Ajanının kendi model erişimi olmalıdır.

<a id="uses"></a>

## Neler öğrenebilirsin?

| Hedef | Örnek |
| --- | --- |
| Programlama | Küçük bir projeyle Python veya Rust öğren ve ilk adımı kendin yaz. |
| Diller | Fransızca veya İngilizceyi gerçekçi konuşmalarda dene, sonra düzeltme al. |
| Okul ve üniversite | Fizik, matematik veya araştırma özetini kanıtlarla varsayımları ayırarak çalış. |
| Sınavlar | Cevapları görmeden yeni ve benzer sorular çöz. |
| Ağlar ve bilgisayar | Bir HTTP isteğini veya ağ paketini adım adım takip et. |
| Sosyal beceriler | Mülakat ya da zor bir konuşmayı somut geri bildirimle prova et. |

<a id="course"></a>

## Uzun bir kurs nasıl ilerler?

Ciddi bir hedef için mentor önce görünür bir Blueprint gösterir ve onayını bekler. Ardından Academy kurs klasörünü oluşturmak için **ayrı olarak** izin ister; yolu, dosyaları ve yalnızca sohbet seçeneğini gösterir. Depolama onayından sonra bağlantılı ders notları veya sürekli bir defter isteyip istemediğini sorar. Daha sonra Obsidian'ın mevcut olup olmadığını ya da kurulum önerisi isteyip istemediğini sorar. Açık onayın olmadan not yazılmaz ve yazılım kurulmaz. Düz Markdown her zaman yeterlidir.

Programlama projesi kurs kayıtlarından ayrı bir klasörde kalır. Dosya oluşturma, kod çalıştırma ve araç kurma ayrı izinler gerektirir. Kısa bir soru veya alıştırma tam kurs başlangıç akışını zorunlu kılmaz.

<a id="notebook"></a>

## Duraklat ve geri dön

Kopyalanabilir bir özet seç veya proje dışında özel bir klasöre izin ver. Dosya izni vermezsen sohbet ve Markdown ile devam edebilirsin. Denemelerin ve ipuçların yalnızca onayından sonra kaydedilir. Dosyalarını ve öğrenme geçmişini karar vermeden paylaşma.

<a id="faq"></a>

## Sık sorulan sorular

<details><summary>Ajan beni otomatik olarak hatırlar mı?</summary>

Hayır. Ajanlar otomatik olarak senkronize olmaz. Kurs klasörü, ders notları ve Obsidian ayrı izinler gerektiren seçeneklerdir. Paylaşmadan önce dosyaları kontrol et.
</details>

<details><summary>Başka bir ajan kullanabilir miyim?</summary>

Evet. Proje klasörünü veya `CHAT.md` dosyasını okuyabilen bir ajan kullan. `AGENTS.md` dosyasını okumasını ve erişemiyorsa bunu açıkça söylemesini iste.
</details>

<details><summary>Final görevi zorunlu mu?</summary>

Görevi yapmadan kursu bitirebilirsin. Hâkimiyeti doğrulamak için bağımsız final görevini geçmek gerekir.
</details>

<a id="lesson"></a>

## Kısa bir ders

100 liralık bir fiyat önce %20 artıyor, sonra yeni fiyat üzerinden %20 düşüyor. Sonuç 100'den büyük mü, küçük mü, yoksa tam 100 mü? Cevabı açmadan önce tahmin et.

<details><summary>Cevabı kontrol et</summary>

Yeni fiyat 120. İndirim, 120'nin %20'si olan 24. Sonuç **96**. Yüzdeler aynı, fakat yüzde hesabının başlangıç miktarı değişti.
</details>

## Rehber ve yararlı bağlantılar

[Öğretim becerileri](../../skills/README.md) · [Obsidian rehberi](../../OBSIDIAN.md) · [İzinler ve gizlilik](../../docs/PERMISSIONS.md) · [Güncellemeler ve geri alma](../../UPDATES.md) · [Testler](../../tests/acceptance.md)

## Katkıda bulunma

Projeyi MatinSenPai sürdürüyor. Hataları ve önerileri Issue olarak gönder. Pull Request gönderme.


## Lisans

SenPai Academy, [Apache License 2.0](../../LICENSE) ile lisanslanan bağımsız bir projedir.

[Sorun bildir veya öneride bulun](https://github.com/MatinSenPai/senpai-academy/issues/new/choose) · [AGENTS.md](../../AGENTS.md) · [Privacy](../../PRIVACY.md) · [Apache 2.0](../../LICENSE)
<a id="guide"></a>

## Proje rehberi

Teknik referans, izinler ve gizlilik için aşağıdaki bağlantılara bakın. [Protocol](../../SPEC.md) · [Permissions](../../docs/PERMISSIONS.md) · [Privacy](../../PRIVACY.md) · [Teaching skills](../../skills/README.md)

<a id="contributing"></a>

## Katkıda bulunma

Projeyi MatinSenPai sürdürüyor. Hataları ve önerileri Issue olarak gönderin, Pull Request göndermeyin.

<a id="license"></a>

## Lisans

SenPai Academy Apache-2.0 lisansını kullanır. [LICENSE](../../LICENSE)
