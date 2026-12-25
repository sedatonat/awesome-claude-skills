<a id="top"></a>

# Awesome Claude Skills

[English](README.md) · **Türkçe**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) ![Skills](https://img.shields.io/badge/skills-41-d97757) [![Stars](https://img.shields.io/github/stars/sedatonat/awesome-claude-skills?style=social)](https://github.com/sedatonat/awesome-claude-skills/stargazers)

**10 kategoride 41 Claude skill'i, eklentisi ve aracı. Her birinin orijinal repo bağlantısı, sade açıklaması ve kurulum komutu burada.**

İyi Claude skill'leri GitHub'a ve sosyal medyaya dağılmış durumda, kopyaları da aslıyla karıştırmak kolay. Bu liste her zaman **orijinal kaynağa** bağlantı verir, skill'in ne yaptığını ve ne zaman işe yaradığını anlatır; lisans kısıtı, API anahtarı gibi sürprizleri kurmadan önce söyler.

⭐ Elinin altında olsun ve yeni eklenenleri gör diye **bu repoya yıldız ver**.

## Skill bul

| Kategori | Skill'ler |
|---|---|
| 🧊 **[3D](#3d)** | [Blender Skills](#blender-skills) |
| 🤖 **[Claude Verimlilik ve Ajanlar](#productivity)** | [Superpowers](#superpowers) · [ECC](#ecc) · [Ruflo](#ruflo) · [Graphify](#graphify) · [RTK](#rtk) · [Agent Reach](#agent-reach) |
| 🎨 **[Tasarım ve Arayüz](#design)** | [UI UX Pro Max](#ui-ux-pro-max) · [Taste](#taste) · [Impeccable](#impeccable) · [Hallmark](#hallmark) · [Emil Kowalski Skills](#emil-kowalski-skills) · [Unslop](#unslop) · [Modern Web Guidance](#modern-web-guidance) · [21st MCP (Magic MCP)](#21st-mcp-magic-mcp) · [Hairline](#hairline) |
| 📄 **[Doküman ve İçerik](#documents)** | [MarkItDown](#markitdown) · [Craft Anything](#craft-anything) · [Astryx](#astryx) |
| 🌐 **[Alan Adı ve Marka](#domains)** | [ChatDomain Researcher](#chatdomain-researcher) · [Domain Name Brainstormer](#domain-name-brainstormer) |
| 💻 **[Programlama ve Kod](#programming)** | [Rattle](#rattle) |
| 🔎 **[SEO](#seo)** | [SEO Audit](#seo-audit) · [Technical SEO](#technical-seo) · [SEO AEO GEO Ultimate](#seo-aeo-geo-ultimate) · [Search Console](#search-console) |
| 📚 **[Skill Koleksiyonları](#collections)** | [Awesome Claude Skills (Composio)](#awesome-claude-skills-composio) |
| 🎬 **[Video, Ses ve Animasyon](#video)** | [HyperFrames](#hyperframes) · [OpenMontage](#openmontage) · [Lemo Opuscar](#lemo-opuscar) · [OneTake](#onetake) · [Reanimate](#reanimate) · [Claude Animation Base](#claude-animation-base) · [Collage B-Roll](#collage-b-roll) · [Earshot](#earshot) · [Sfxwright](#sfxwright) · [Open Generative AI](#open-generative-ai) · [Wan 2.2](#wan-2-2) |
| 🖥️ **[Web Sitesi ve Klonlama](#websites)** | [AI Website Cloner](#ai-website-cloner) · [Replica](#replica) · [Pagination Independence](#pagination-independence) |

## Skill nasıl kurulur?

- **Eklenti:** `/plugin ...` satırlarını Claude Code içinde yaz, `claude plugin ...` satırlarını terminalde çalıştır.
- **`npx skills add ...`:** terminalde çalıştır ve sorulduğunda Claude Code'u seç. Node.js gerekir.
- **`git clone` ya da `cp`:** skill klasörünü `~/.claude/skills/` (tüm projeler) veya `.claude/skills/` (tek proje) içine koyar.
- **Claude uygulaması:** içinde `SKILL.md` olan klasörü zip'le ve skill ayarlarından yükle.

> [!IMPORTANT]
> Skill'ler bilgisayarında kod çalıştırabilir. Kurmadan önce `SKILL.md` dosyasını ve betiklerini oku. Burada listelenmesi güvenlik incelemesinden geçtiği anlamına gelmez.

<a id="3d"></a>

## 🧊 3D

Bir istemle modelleme, kaplama, rig ve dışa aktarma.

<a id="blender-skills"></a>

### [Blender Skills](https://github.com/arjun988/blender-skills)

![Stars](https://img.shields.io/github/stars/arjun988/blender-skills?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** MIT

Ajanını Blender için bir teknik sanat ekibine çeviren 95 uzman skill. İlk taslaktan oyun motoruna aktarıma kadar tüm hattı kapsar; ana obje, karakter, ortam ve modüler kit için hazır iş akışları vardır. İşlemler Blender MCP üzerinden doğrudan Blender içinde çalışır.

- **Ne zaman kullanılır:** 3D modelleri tarif ederek üretmek istiyorsan.
- **Bilmekte fayda var:** Blender ve [BlenderMCP eklentisi](https://github.com/ahujasid/blender-mcp) gerekir.
- **Kaynak:** [arjun988/blender-skills](https://github.com/arjun988/blender-skills)

**Kurulum**

```bash
git clone https://github.com/arjun988/blender-skills.git
cp -r blender-skills/.claude/skills /path/to/your/project/.claude/skills/
```

[↑ Başa dön](#top)

<a id="productivity"></a>

## 🤖 Claude Verimlilik ve Ajanlar

Claude Code'a daha iyi alışkanlıklar, daha geniş erişim ve daha düşük token maliyeti kazandır.

<a id="superpowers"></a>

### [Superpowers](https://github.com/obra/superpowers)

![Stars](https://img.shields.io/github/stars/obra/superpowers?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** MIT

Birbirine eklenebilen skill'ler halinde paketlenmiş eksiksiz bir yazılım geliştirme yöntemi. Ajan önce niyeti netleştirir, plan yazar, test önce çalışır, hatanın kök nedenini arar, kod incelemesi ister ve bitti demeden önce sonucu doğrular.

- **Ne zaman kullanılır:** Gerçek kod projeleri için tek ve disiplinli bir iş akışı istiyorsan.
- **Kaynak:** [obra/superpowers](https://github.com/obra/superpowers)

**Kurulum**

```bash
/plugin install superpowers@claude-plugins-official
```

<a id="ecc"></a>

### [ECC](https://github.com/affaan-m/ECC)

![Stars](https://img.shields.io/github/stars/affaan-m/ECC?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** MIT

Ajanlar için geniş bir mühendislik araç kutusu: planlama, inceleme, test, güvenlik, doküman ve veri için 72 ajan ve 328 skill; ayrıca hook'lar, kurallar, kalıcı hafıza ve AgentShield güvenlik taraması.

- **Ne zaman kullanılır:** Kendi kurulumunu parça parça toplamak yerine hazır ve kapsamlı bir set istiyorsan.
- **Bilmekte fayda var:** Yazar kopyalara karşı uyarıyor: yalnızca resmi repo, npm paketi veya `ecc@ecc` eklentisinden kur.
- **Kaynak:** [affaan-m/ECC](https://github.com/affaan-m/ECC)

**Kurulum**

```bash
npx ecc-universal setup
```

<a id="ruflo"></a>

### [Ruflo](https://github.com/ruvnet/ruflo)

![Stars](https://img.shields.io/github/stars/ruvnet/ruflo?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** MIT

Claude Code ve Codex için bir ajan altyapısı (eski adı claude-flow). Tek bir iş üzerinde birden çok ajanı koordine eder; projene hafıza, hook'lar ve bir MCP sunucusu ekler.

- **Ne zaman kullanılır:** İş birkaç ajana bölünecek kadar büyükse.
- **Bilmekte fayda var:** `npx ruflo@latest init` tam sürümü kurar ve projene dosya yazar; eklenti yolu yazmaz.
- **Kaynak:** [ruvnet/ruflo](https://github.com/ruvnet/ruflo)

**Kurulum**

```bash
/plugin marketplace add ruvnet/ruflo
/plugin install ruflo-core@ruflo
```

<a id="graphify"></a>

### [Graphify](https://github.com/Graphify-Labs/graphify)

![Stars](https://img.shields.io/github/stars/Graphify-Labs/graphify?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill + CLI · **Lisans:** Apache-2.0

Bir projenin tamamını (kod, doküman, PDF, görsel, video) bilgi grafiğine dönüştürür; ajan dosyaları tek tek taramak yerine bu grafiği sorgular. Kod yerelde ayrıştırılır.

- **Ne zaman kullanılır:** Büyük ya da tanımadığın bir kod tabanında çalışıyorsan.
- **Bilmekte fayda var:** Python paketinin adı gerçekten iki y ile `graphifyy` şeklindedir.
- **Kaynak:** [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)

**Kurulum**

```bash
uv tool install graphifyy
graphify install
# then, in Claude Code:
/graphify .
```

<a id="rtk"></a>

### [RTK](https://github.com/rtk-ai/rtk)

![Stars](https://img.shields.io/github/stars/rtk-ai/rtk?style=flat&label=%E2%98%85&color=d97757) **Tür:** CLI tool · **Lisans:** Apache-2.0

Test, diff, log ve build çıktılarını ajan okumadan önce sıkıştırır. 100'den fazla komutu destekler; projeye göre komut çıktısı %90'a kadar azalır. `rtk gain` ne kadar tasarruf ettiğini gösterir.

- **Ne zaman kullanılır:** Uzun komut çıktıları bağlam pencereni dolduruyorsa.
- **Bilmekte fayda var:** crates.io'da aynı adlı başka bir proje var. `rtk gain` çalışıyorsa doğru olanı kurmuşsundur.
- **Kaynak:** [rtk-ai/rtk](https://github.com/rtk-ai/rtk)

**Kurulum**

```bash
brew install rtk
rtk init -g
```

<a id="agent-reach"></a>

### [Agent Reach](https://github.com/Panniantong/Agent-Reach)

![Stars](https://img.shields.io/github/stars/Panniantong/Agent-Reach?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill + CLI · **Lisans:** MIT

Ajanın normalde ulaşamadığı yerleri okumasını sağlar: YouTube ve Bilibili altyazıları, Reddit, X, LinkedIn, Xiaohongshu, V2EX ve GitHub. Hepsi tek komut satırından çalışır.

- **Ne zaman kullanılır:** Araştırman sosyal medya ya da video içeriğine dayanıyorsa.
- **Bilmekte fayda var:** Giriş isteyen sitelerde Chrome'undaki oturumu kopyalar. Yazar ikinci bir hesap kullanmayı öneriyor. Dokümanlar ağırlıklı olarak Çince.
- **Kaynak:** [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)

**Kurulum**

```bash
# Paste this to your agent:
Install Agent Reach: https://raw.githubusercontent.com/Panniantong/Agent-Reach/main/docs/install.md
```

[↑ Başa dön](#top)

<a id="design"></a>

## 🎨 Tasarım ve Arayüz

Yapay zekâ üretimi gibi görünen arayüzlerden kurtul.

<a id="ui-ux-pro-max"></a>

### [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

![Stars](https://img.shields.io/github/stars/nextlevelbuilder/ui-ux-pro-max-skill?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** MIT

80 arayüz stili içeren aranabilir bir tasarım kütüphanesi. Ayrıca brief'ini okuyup eksiksiz bir tasarım sistemi üretir: sayfa düzeni, stil, renkler, tipografi ve kaçınılacaklar.

- **Ne zaman kullanılır:** Boş sayfadan başlıyorsan ve bir tasarım yönü arıyorsan.
- **Kaynak:** [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)

**Kurulum**

```bash
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

<a id="taste"></a>

### [Taste](https://github.com/Leonxlnx/taste-skill)

![Stars](https://img.shields.io/github/stars/Leonxlnx/taste-skill?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** MIT

Ajanı sıradan bir açılış sayfası yerine özenli kurumsal siteler üretmeye yönlendirir. Sade metin, tek tasarım sistemi, tutarlı hizalar ve gerçek fotoğraflar ister; sonucu tarayıcıda kontrol eder.

- **Ne zaman kullanılır:** Tanıtım ya da şirket sitesi yapıyorsan.
- **Bilmekte fayda var:** Node 22+ ve Chrome, Edge ya da Chromium gerekir.
- **Kaynak:** [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill)

**Kurulum**

```bash
/plugin marketplace add Leonxlnx/taste-skill
/plugin install taste-skill@taste-skill
```

<a id="impeccable"></a>

### [Impeccable](https://github.com/pbakaus/impeccable)

![Stars](https://img.shields.io/github/stars/pbakaus/impeccable?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill + CLI · **Lisans:** Apache-2.0

`polish`, `bolder`, `critique` ve `audit` gibi 24 komuttan oluşan bir tasarım dili. Ayrıca tipik yapay zekâ tasarım izlerini model çağırmadan bulan 62 kurallı bir dedektör içerir.

- **Ne zaman kullanılır:** Elinde bir arayüz var ve adım adım iyileştirmek istiyorsan.
- **Kaynak:** [pbakaus/impeccable](https://github.com/pbakaus/impeccable)

**Kurulum**

```bash
npx impeccable install
# then, in Claude Code:
/impeccable init
```

<a id="hallmark"></a>

### [Hallmark](https://github.com/Nutlope/hallmark)

![Stars](https://img.shields.io/github/stars/Nutlope/hallmark?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** MIT

Her sayfayı ziyaretçinin amacına göre kurar, elli malzemelik bir katalogdan üç tema sunar ve sonucu gerçek bir tarayıcıda yapay zekâ izlerine karşı denetler.

- **Ne zaman kullanılır:** Tek bir varsayılan görünüm yerine farklı tema seçenekleri istiyorsan.
- **Kaynak:** [Nutlope/hallmark](https://github.com/Nutlope/hallmark)

**Kurulum**

```bash
npx skills add nutlope/hallmark -g
```

<a id="emil-kowalski-skills"></a>

### [Emil Kowalski Skills](https://github.com/emilkowalski/skills)

![Stars](https://img.shields.io/github/stars/emilkowalski/skills?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** MIT

Vercel ve Linear'da çalışmış bir tasarımcı-mühendisin animasyon ve arayüz birikimi. Animasyon kurma, inceleme, iyileştirme ve kaldırma, hareketler ve yerleşim kayması için ayrı skill'ler içerir.

- **Ne zaman kullanılır:** Arayüzündeki hareketler yavaş, ağır ya da tuhaf hissettiriyorsa.
- **Kaynak:** [emilkowalski/skills](https://github.com/emilkowalski/skills)

**Kurulum**

```bash
/plugin marketplace add emilkowalski/skills
/plugin install emil@emilkowalski
```

<a id="unslop"></a>

### [Unslop](https://github.com/heydamir/unslop)

![Stars](https://img.shields.io/github/stars/heydamir/unslop?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** CC-BY-4.0

Aceleyle üretilmiş ekranların izlerini bulur (mor geçişler, parıltılar, emoji etiketler, bağıran metinler, düzensiz boşluklar), ürününe göre bir yön belirler ve ekranı aşama aşama düzeltir.

- **Ne zaman kullanılır:** Bitmiş ama yapay zekâ işi gibi duran bir ekranın varsa.
- **Kaynak:** [heydamir/unslop](https://github.com/heydamir/unslop)

**Kurulum**

```bash
claude plugin install unslop --marketplace heydamir/unslop
```

<a id="modern-web-guidance"></a>

### [Modern Web Guidance](https://github.com/GoogleChrome/modern-web-guidance)

![Stars](https://img.shields.io/github/stars/GoogleChrome/modern-web-guidance?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** Apache-2.0

Ajanı güncel web platformu özellikleri konusunda bilgili tutar. Chrome, Edge, Firefox ve MDN ekipleri yönetir; ajan içinde arama yapabilir, rehber çekebilir veya projeyi eski kalıplara karşı tarayabilir.

- **Ne zaman kullanılır:** Ajanın sürekli eski usul CSS ya da JavaScript yazıyorsa.
- **Kaynak:** [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance)

**Kurulum**

```bash
/plugin marketplace add GoogleChrome/modern-web-guidance
/plugin install modern-web-guidance@googlechrome
```

<a id="21st-mcp-magic-mcp"></a>

### [21st MCP (Magic MCP)](https://github.com/21st-dev/magic-mcp)

![Stars](https://img.shields.io/github/stars/21st-dev/magic-mcp?style=flat&label=%E2%98%85&color=d97757) **Tür:** MCP server · **Lisans:** ISC

Editörünü 21st.dev bileşen kütüphanesine bağlar. Ajan gerçek arayüz bileşenlerini kodlarıyla bulur, seçenek sunar ve yazdığı arayüzü kontrol eder.

- **Ne zaman kullanılır:** Hazır React bileşenlerini iş akışına katmak istiyorsan.
- **Bilmekte fayda var:** Magic MCP'nin yeni adı 21st MCP. Eski paket uyumluluk için çalışmaya devam ediyor.
- **Kaynak:** [21st-dev/magic-mcp](https://github.com/21st-dev/magic-mcp)

**Kurulum**

```bash
npx @21st-dev/cli@latest init --client claude
```

<a id="hairline"></a>

### [Hairline](https://github.com/lucasmarkes/hairline)

![Stars](https://img.shields.io/github/stars/lucasmarkes/hairline?style=flat&label=%E2%98%85&color=d97757) **Tür:** library + skill · **Lisans:** MIT

İmlece tepki veren otuz üç izometrik çizgi illüstrasyon. React ya da düz DOM ile çalışır, bağımlılığı yoktur ve bir ajan skill'iyle birlikte gelir.

- **Ne zaman kullanılır:** Boş ekran, özellik ızgarası ya da giriş alanı için hafif bir illüstrasyon gerekiyorsa.
- **Kaynak:** [lucasmarkes/hairline](https://github.com/lucasmarkes/hairline)

**Kurulum**

```bash
npx skills add lucasmarkes/hairline
npm i @lucasmarkes/hairline
```

[↑ Başa dön](#top)

<a id="documents"></a>

## 📄 Doküman ve İçerik

İçeriği dönüştür, düzenle ve yeniden üret.

<a id="markitdown"></a>

### [MarkItDown](https://github.com/microsoft/markitdown)

![Stars](https://img.shields.io/github/stars/microsoft/markitdown?style=flat&label=%E2%98%85&color=d97757) **Tür:** CLI tool · **Lisans:** MIT

Microsoft'un PDF, Word, PowerPoint, Excel ve diğer biçimleri modelin okuyabileceği temiz Markdown'a çeviren aracı.

- **Ne zaman kullanılır:** Ofis dokümanlarını Claude'a okutman gerekiyorsa.
- **Bilmekte fayda var:** Bu bir skill değil, araçtır. Kullanıcı hesabının erişebildiği her şeyi açabilir; güvenmediğin girdilerde dikkatli ol.
- **Kaynak:** [microsoft/markitdown](https://github.com/microsoft/markitdown)

**Kurulum**

```bash
pip install 'markitdown[all]'
```

<a id="craft-anything"></a>

### [Craft Anything](https://github.com/storytold/craft-anything)

![Stars](https://img.shields.io/github/stars/storytold/craft-anything?style=flat&label=%E2%98%85&color=d97757) **Tür:** app + MCP · **Lisans:** Apache-2.0

Bir web sitesi, uygulama, oyun ya da dosya gösterirsin; aslının nasıl yapıldığını inceler, bir kod ajanına yeni proje kurdurur, ikisini karşılaştırıp iyileştirir. CLI ve MCP üzerinden kullanılabilen 320 inceleme aracı vardır.

- **Ne zaman kullanılır:** Var olan bir yazılımı yeniden kurarak öğrenmek istiyorsan.
- **Bilmekte fayda var:** Güncel bir Rust kurulumu (1.97+) gerekir.
- **Kaynak:** [storytold/craft-anything](https://github.com/storytold/craft-anything)

**Kurulum**

```bash
git clone https://github.com/storytold/craft-anything && cd craft-anything
cargo install --path apps/craft-anything-cli
craft-anything-cli doctor
```

<a id="astryx"></a>

### [Astryx](https://github.com/meta/astryx)

![Stars](https://img.shields.io/github/stars/meta/astryx?style=flat&label=%E2%98%85&color=d97757) **Tür:** design system · **Lisans:** MIT

Meta'nın açık kaynak React tasarım sistemi: 150'den fazla erişilebilir bileşen, tema desteği, karanlık mod, şablonlar ve CLI. Dokümanları hem insanlar hem ajanlar için yazılmıştır.

- **Ne zaman kullanılır:** Ajanların doğrudan kullanabileceği eksiksiz bir bileşen sistemi istiyorsan.
- **Bilmekte fayda var:** Beta aşamasında. React 19+ gerekir.
- **Kaynak:** [meta/astryx](https://github.com/meta/astryx)

**Kurulum**

```bash
npm install @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex
npm install -D @astryxdesign/cli
npx @astryxdesign/cli init
```

[↑ Başa dön](#top)

<a id="domains"></a>

## 🌐 Alan Adı ve Marka

Hâlâ boşta olan bir isim bul.

<a id="chatdomain-researcher"></a>

### [ChatDomain Researcher](https://github.com/madarco/chatdomain-researcher)

![Stars](https://img.shields.io/github/stars/madarco/chatdomain-researcher?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** MIT

Rakiplerini inceler, isim fikirleri üretir, çok sayıda uzantıda uygunluğu aynı anda kontrol eder ve en iyileri sıralar. Uygunluk API'si ücretsizdir, kayıt firması fiyatlarını da gösterir.

- **Ne zaman kullanılır:** Ürün adını ve boştaki alan adını birlikte arıyorsan.
- **Kaynak:** [madarco/chatdomain-researcher](https://github.com/madarco/chatdomain-researcher)

**Kurulum**

```bash
npx skills add https://github.com/madarco/chatdomain-researcher --skill domain-researcher
```

<a id="domain-name-brainstormer"></a>

### [Domain Name Brainstormer](https://github.com/ComposioHQ/awesome-claude-skills/tree/HEAD/domain-name-brainstormer)

![Stars](https://img.shields.io/github/stars/ComposioHQ/awesome-claude-skills?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** See repo

Projen için yaratıcı alan adları öneren hafif bir skill. .com, .io, .dev, .ai ve diğerlerini kontrol eder, ilk tercihin doluysa alternatif sunar.

- **Ne zaman kullanılır:** Ek araç kurmadan hızlı bir beyin fırtınası istiyorsan.
- **Kaynak:** [ComposioHQ/awesome-claude-skills/domain-name-brainstormer](https://github.com/ComposioHQ/awesome-claude-skills/tree/HEAD/domain-name-brainstormer)

**Kurulum**

```bash
git clone https://github.com/ComposioHQ/awesome-claude-skills.git
cp -r awesome-claude-skills/domain-name-brainstormer ~/.claude/skills/
```

[↑ Başa dön](#top)

<a id="programming"></a>

## 💻 Programlama ve Kod

Doğru kod yazmak için diller ve araçlar.

<a id="rattle"></a>

### [Rattle](https://github.com/anthropics/rattle)

![Stars](https://img.shields.io/github/stars/anthropics/rattle?style=flat&label=%E2%98%85&color=d97757) **Tür:** language + skills · **Lisans:** Apache-2.0

Anthropic'in araştırma önizlemesi olan, Rust benzeri bir dil. Programların doğruluğu çalışan baytlara kadar ispatlanabilir. Repoda biri Rattle, diğeri ispat asistanı AnTT için iki ajan skill'i vardır.

- **Ne zaman kullanılır:** Yapay zekâyla yazılan, biçimsel olarak doğrulanmış kodu merak ediyorsan.
- **Bilmekte fayda var:** Kendi README'sine göre bakımı yapılmıyor, güvenlik denetiminden geçmedi ve üretim için uygun değil. Yalnızca `anthropics` reposunu kullan; benzer adlı kopyalar var.
- **Kaynak:** [anthropics/rattle](https://github.com/anthropics/rattle)

**Kurulum**

```bash
git clone https://github.com/anthropics/rattle.git
cp -r rattle/skills/* ~/.claude/skills/
```

[↑ Başa dön](#top)

<a id="seo"></a>

## 🔎 SEO

Yapay zekâ aramaları dahil arama görünürlüğünü denetle, ölç ve artır.

<a id="seo-audit"></a>

### [SEO Audit](https://github.com/JeffLi1993/seo-audit-skill)

![Stars](https://img.shields.io/github/stars/JeffLi1993/seo-audit-skill?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** MIT

Bir URL ver, HTML rapor al. Kesin kontrolleri (durum kodu, site haritası, başlıklar, şema) Python betikleri yapar; niyet ve içerik kalitesini model değerlendirir. Temel ve tam olmak üzere iki sürümü vardır.

- **Ne zaman kullanılır:** Tek bir sayfayı hızlıca denetlemek istiyorsan.
- **Bilmekte fayda var:** Tam denetim için Google PageSpeed Insights API anahtarı gerekir.
- **Kaynak:** [JeffLi1993/seo-audit-skill](https://github.com/JeffLi1993/seo-audit-skill)

**Kurulum**

```bash
npx skills add JeffLi1993/seo-audit-skill
```

<a id="technical-seo"></a>

### [Technical SEO](https://github.com/AndacGuven/technical-seo-skill)

![Stars](https://img.shields.io/github/stars/AndacGuven/technical-seo-skill?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** BSD-3-Clause + attribution

Büyük bir siteyi kaldığı yerden devam edebilen taramayla gezer ve sorunları Excel dosyasına aktarır: kırık bağlantılar, kopyalar, canonical, hreflang, yapısal veri, görseller ve robots ya da llms.txt sorunları. Her biri için çözüm önerir.

- **Ne zaman kullanılır:** Ekibe teslim edilecek, tüm siteyi kapsayan bir teknik denetim gerekiyorsa.
- **Bilmekte fayda var:** Özel lisansı, halka açık ya da ticari kullanımda görünür atıf şartı koyar.
- **Kaynak:** [AndacGuven/technical-seo-skill](https://github.com/AndacGuven/technical-seo-skill)

**Kurulum**

```bash
git clone https://github.com/AndacGuven/technical-seo-skill ~/.claude/skills/technical-seo
```

<a id="seo-aeo-geo-ultimate"></a>

### [SEO AEO GEO Ultimate](https://github.com/oegeyilmaz9/seo-aeo-geo-ultimate)

![Stars](https://img.shields.io/github/stars/oegeyilmaz9/seo-aeo-geo-ultimate?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** Apache-2.0

Klasik SEO, yanıt motorları ve üretken arama için 27 odaklı skill'i yöneten tek bir yönlendirici. Hedefi sade bir dille yazarsın; uzmanları o seçer ve kanıtları takip eder.

- **Ne zaman kullanılır:** Google'ın yanında yapay zekâ yanıtlarında da görünmek istiyorsan.
- **Bilmekte fayda var:** [Türkçe rehberi](https://github.com/oegeyilmaz9/seo-aeo-geo-ultimate/blob/HEAD/docs/REHBER-TR.md) var.
- **Kaynak:** [oegeyilmaz9/seo-aeo-geo-ultimate](https://github.com/oegeyilmaz9/seo-aeo-geo-ultimate)

**Kurulum**

```bash
/plugin marketplace add oegeyilmaz9/seo-aeo-geo-ultimate
/plugin install seo-aeo-geo-ultimate@oegeyilmaz9-skills
```

<a id="search-console"></a>

### [Search Console](https://github.com/yevworks/claude-skill-search-console)

![Stars](https://img.shields.io/github/stars/yevworks/claude-skill-search-console?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** MIT

Google Search Console'u doğrudan okur: site haritasındaki her URL'nin dizin durumu, site haritası durumu ve arama analitiği. Ayrıca giriş gerektirmeyen bir hreflang ve canonical denetimi yapar. Salt okunurdur, üçüncü taraf sunucu kullanmaz.

- **Ne zaman kullanılır:** Kendi arama verini Claude içinde güvenle kullanmak istiyorsan.
- **Kaynak:** [yevworks/claude-skill-search-console](https://github.com/yevworks/claude-skill-search-console)

**Kurulum**

```bash
git clone https://github.com/yevworks/claude-skill-search-console
mkdir -p ~/.claude/skills/search-console
cp -r claude-skill-search-console/{SKILL.md,scripts} ~/.claude/skills/search-console/
```

[↑ Başa dön](#top)

<a id="collections"></a>

## 📚 Skill Koleksiyonları

Özel bir şey ararken gezilecek büyük listeler.

<a id="awesome-claude-skills-composio"></a>

### [Awesome Claude Skills (Composio)](https://github.com/ComposioHQ/awesome-claude-skills)

![Stars](https://img.shields.io/github/stars/ComposioHQ/awesome-claude-skills?style=flat&label=%E2%98%85&color=d97757) **Tür:** collection · **Lisans:** See repo

GitHub'ın en çok yıldız alan skill listelerinden biri; 1000'den fazla skill ve eklenti tanıtıyor. MCP oluşturucu, web uygulaması testi, dosya ve fatura düzenleyici, changelog üretici gibi hazır klasörler de içerir.

- **Ne zaman kullanılır:** Aradığını bu sayfada bulamadıysan.
- **Kaynak:** [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)

**Kurulum**

```bash
git clone https://github.com/ComposioHQ/awesome-claude-skills.git
cp -r awesome-claude-skills/skill-name ~/.claude/skills/
```

[↑ Başa dön](#top)

<a id="video"></a>

## 🎬 Video, Ses ve Animasyon

Kod ajanınla film, ses ve hareket üret.

<a id="hyperframes"></a>

### [HyperFrames](https://github.com/heygen-com/hyperframes)

![Stars](https://img.shields.io/github/stars/heygen-com/hyperframes?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** Apache-2.0

HeyGen'in HTML, CSS ve JavaScript'i MP4 videoya çeviren açık kaynak altyapısı. Ajan çekimlerini düzenler, beğendiğin bir klibi yeniden yapar, başlık ya da kesme gibi tek ayrıntıları değiştirir.

- **Ne zaman kullanılır:** Ürün tanıtımı, anlatım videosu ya da altyazılı sosyal medya klibi gerekiyorsa.
- **Bilmekte fayda var:** Node.js 22.19+ ve FFmpeg gerekir.
- **Kaynak:** [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)

**Kurulum**

```bash
claude plugin marketplace add heygen-com/hyperframes
claude plugin install hyperframes@hyperframes
```

<a id="openmontage"></a>

### [OpenMontage](https://github.com/calesthio/OpenMontage)

![Stars](https://img.shields.io/github/stars/calesthio/OpenMontage?style=flat&label=%E2%98%85&color=d97757) **Tür:** agent project · **Lisans:** AGPL-3.0

Kod asistanını bir video stüdyosuna çevirir: araştırma, senaryo, görseller, seslendirme, müzik, altyazı ve son render. Ücretsiz ve açık arşivlerden gerçek görüntü de kurgulayabilir.

- **Ne zaman kullanılır:** Tek cümleden komple bir video istiyorsan.
- **Bilmekte fayda var:** Python 3.10+, Node.js ve FFmpeg gerekir. Bazı video ve ses sağlayıcıları ücretlidir.
- **Kaynak:** [calesthio/OpenMontage](https://github.com/calesthio/OpenMontage)

**Kurulum**

```bash
git clone https://github.com/calesthio/OpenMontage.git
cd OpenMontage
make setup
```

<a id="lemo-opuscar"></a>

### [Lemo Opuscar](https://github.com/lemomo-ai/lemo-opuscar)

![Stars](https://img.shields.io/github/stars/lemomo-ai/lemo-opuscar?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** Mixed, partly CC BY-NC 4.0

Tamamen kodla yapılmış 99 film stili; her birinin stil istemi ve örnek filmi var. Stili seç, hikâyeni ver, ajan filmi video modeli kullanmadan üretsin.

- **Ne zaman kullanılır:** Üretim ücreti ödemeden güçlü bir görsel stil istiyorsan.
- **Bilmekte fayda var:** Ürettiğin filmleri ticari kullanabilirsin, ancak stil kütüphanesinin kendisi ticari kullanıma kapalıdır. Lisansını oku.
- **Kaynak:** [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar)

**Kurulum**

```bash
claude plugin marketplace add lemomo-ai/lemo-opuscar
claude plugin install lemo-opuscar@lemolab
```

<a id="onetake"></a>

### [OneTake](https://github.com/feitangyuan/onetake)

![Stars](https://img.shields.io/github/stars/feitangyuan/onetake?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** PolyForm Noncommercial 1.0.0

Ürün lansman filmlerini ve tanıtımları tek kesintisiz kamera hareketiyle üretir. Her sahne slayt gibi geçmek yerine bir öncekinin içinden doğar.

- **Ne zaman kullanılır:** Slayt gösterisi gibi durmayan bir lansman filmi istiyorsan.
- **Bilmekte fayda var:** Yalnızca ticari olmayan kullanımda ücretsizdir; müşteri ve şirket işleri için ücretli lisans gerekir.
- **Kaynak:** [feitangyuan/onetake](https://github.com/feitangyuan/onetake)

**Kurulum**

```bash
git clone https://github.com/feitangyuan/onetake.git ~/.claude/skills/onetake
```

<a id="reanimate"></a>

### [Reanimate](https://github.com/NiazMorshed2007/reanimate)

![Stars](https://img.shields.io/github/stars/NiazMorshed2007/reanimate?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** MIT

Bir siteden, videodan ya da GIF'ten animasyonu kaydeder, senin kodunla yeniden kurar, kopyayı aynı şekilde kaydeder ve ölçümler tutana kadar düzeltir.

- **Ne zaman kullanılır:** İnceleyip yeniden kurmak istediğin bir hareket efekti gördüysen.
- **Bilmekte fayda var:** macOS ya da Linux üzerinde Bun 1.1+ gerekir.
- **Kaynak:** [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate)

**Kurulum**

```bash
npx skills add NiazMorshed2007/reanimate -g
```

<a id="claude-animation-base"></a>

### [Claude Animation Base](https://github.com/JohnHeibel/ClaudeAnimationBase)

![Stars](https://img.shields.io/github/stars/JohnHeibel/ClaudeAnimationBase?style=flat&label=%E2%98%85&color=d97757) **Tür:** starter kit · **Lisans:** MIT

p5.js ve p5.brush ile elle boyanmış görünümlü çizgi film başlangıç kiti. 31 duygusu hazır Clawd karakterini ve modele storyboard çizmeyi, kendi işini kontrol etmeyi öğreten bir rehberi içerir.

- **Ne zaman kullanılır:** Kısa bir karakter animasyonu yapmak istiyorsan.
- **Bilmekte fayda var:** Node.js, Chrome ve FFmpeg gerekir. Ekran kartı yoksa render yavaştır.
- **Kaynak:** [JohnHeibel/ClaudeAnimationBase](https://github.com/JohnHeibel/ClaudeAnimationBase)

**Kurulum**

```bash
git clone https://github.com/JohnHeibel/ClaudeAnimationBase.git
cd ClaudeAnimationBase
npm install
```

<a id="collage-b-roll"></a>

### [Collage B-Roll](https://github.com/pyang5166/gbro-collage-broll)

![Stars](https://img.shields.io/github/stars/pyang5166/gbro-collage-broll?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** MIT

Beş saniyelik bir seslendirme cümlesini yarım ton kâğıt kolaj klibine çevirir. Önce görsel metaforu, sonra durağan kareyi onaylarsın; video üretimine ancak ondan sonra para harcanır.

- **Ne zaman kullanılır:** Konuşma videosunun altına şık B-roll gerekiyorsa.
- **Bilmekte fayda var:** Ücretli Gemini API anahtarı gerekir; durağan kare adımı Codex'in yerleşik görsel aracına dayanır. Dokümanlar ağırlıklı olarak Çince.
- **Kaynak:** [pyang5166/gbro-collage-broll](https://github.com/pyang5166/gbro-collage-broll)

**Kurulum**

```bash
git clone https://github.com/pyang5166/gbro-collage-broll.git ~/.claude/skills/gbro-collage-broll
```

<a id="earshot"></a>

### [Earshot](https://github.com/Leonxlnx/earshot)

![Stars](https://img.shields.io/github/stars/Leonxlnx/earshot?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill + CLI · **Lisans:** MIT

Duyamayan ajanlar için ses efektleri. Kelimelerle istersin; 922 tasarımlık katalogdan yeni bir kayıt üretir ya da sıfırdan ses kurar. Ses modeli olmadan işlemcinde çalışır.

- **Ne zaman kullanılır:** Uygulaman, oyunun ya da videon ses efekti istiyorsa.
- **Kaynak:** [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot)

**Kurulum**

```bash
npx skills add Leonxlnx/earshot
pip install "earshot @ git+https://github.com/Leonxlnx/earshot"
```

<a id="sfxwright"></a>

### [Sfxwright](https://github.com/m4bwav/sfxwright)

![Stars](https://img.shields.io/github/stars/m4bwav/sfxwright?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** MIT

Ses efektlerini planlar, üretir ve ölçer; her dosyanın kaynağını ve lisansını yanında saklar, böylece neyi yayınlayabileceğini sonradan da bilirsin. Hazır üretim tarifleri ve isteğe bağlı ComfyUI desteği vardır.

- **Ne zaman kullanılır:** Seslerin lisans takibi senin için önemliyse.
- **Kaynak:** [m4bwav/sfxwright](https://github.com/m4bwav/sfxwright)

**Kurulum**

```bash
claude plugin marketplace add m4bwav/sfxwright
claude plugin install sfxwright@sfxwright
```

<a id="open-generative-ai"></a>

### [Open Generative AI](https://github.com/Anil-matcha/Open-Generative-AI)

![Stars](https://img.shields.io/github/stars/Anil-matcha/Open-Generative-AI?style=flat&label=%E2%98%85&color=d97757) **Tür:** app · **Lisans:** MIT

Görsel, video, ses ve dudak senkronu üretimi için kendi bilgisayarında çalıştırabileceğin bir stüdyo. Yüzlerce modeli tek arayüzde toplar.

- **Ne zaman kullanılır:** Çok sayıda üretim modelini tek yerde karşılaştırmak istiyorsan.
- **Bilmekte fayda var:** Bu bir skill değil, uygulamadır ve içerik filtresi olmadan çalışır. Modeller Muapi üzerinden gelir; maliyetleri kontrol et ve sorumlu kullan.
- **Kaynak:** [Anil-matcha/Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI)

**Kurulum**

```bash
git clone --recurse-submodules https://github.com/Anil-matcha/Open-Generative-AI.git
```

<a id="wan-2-2"></a>

### [Wan 2.2](https://github.com/Wan-Video/Wan2.2)

![Stars](https://img.shields.io/github/stars/Wan-Video/Wan2.2?style=flat&label=%E2%98%85&color=d97757) **Tür:** video model · **Lisans:** Apache-2.0

Metinden ve görselden video üreten açık bir model. 5B sürümü saniyede 24 kareyle 720p üretir ve RTX 4090 gibi bir tüketici kartında çalışabilir.

- **Ne zaman kullanılır:** Videoyu kendi donanımında üretmek istiyorsan.
- **Bilmekte fayda var:** Bu bir skill değil, modeldir ve güçlü bir ekran kartı ister.
- **Kaynak:** [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2)

**Kurulum**

```bash
git clone https://github.com/Wan-Video/Wan2.2.git
cd Wan2.2
pip install -r requirements.txt
```

[↑ Başa dön](#top)

<a id="websites"></a>

## 🖥️ Web Sitesi ve Klonlama

Web sitelerini yeniden kur, incele ve yapılandır.

<a id="ai-website-cloner"></a>

### [AI Website Cloner](https://github.com/JCodesMore/ai-website-cloner-template)

![Stars](https://img.shields.io/github/stars/JCodesMore/ai-website-cloner-template?style=flat&label=%E2%98%85&color=d97757) **Tür:** template + skill · **Lisans:** MIT

`/clone-website` komutu içeren bir proje şablonu. URL verirsin; ajan sayfayı tarayıcıda inceler ve temiz bir Next.js uygulaması olarak yeniden kurar.

- **Ne zaman kullanılır:** Kendi siteni modern koda taşıyorsan.
- **Bilmekte fayda var:** Ajanın tarayıcı erişimi olmalı.
- **Kaynak:** [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template)

**Kurulum**

```bash
git clone https://github.com/JCodesMore/ai-website-cloner-template.git
cd ai-website-cloner-template
npm install
# then, in Claude Code:
/clone-website https://example.com
```

<a id="replica"></a>

### [Replica](https://github.com/Jakeschincariol/replica-skill)

![Stars](https://img.shields.io/github/stars/Jakeschincariol/replica-skill?style=flat&label=%E2%98%85&color=d97757) **Tür:** plugin · **Lisans:** MIT

Bir uygulamayı araştırmadan yayına taşıyan on bir skill: özellikleri çözümler, teknolojiyi planlar, yeniden kurar, test eder, aslıyla karşılaştırıp puanlar, sonra kendi markanla yayına alır.

- **Ne zaman kullanılır:** Var olan bir uygulama türünün kendi yorumunu yapmak istiyorsan.
- **Bilmekte fayda var:** Uygulamanın yaptığını yeniden kurar; kodunu, logosunu ya da içeriğini kopyalamaz.
- **Kaynak:** [Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill)

**Kurulum**

```bash
/plugin marketplace add Jakeschincariol/replica-skill
/plugin install replica-skill@replica-skill
```

<a id="pagination-independence"></a>

### [Pagination Independence](https://github.com/rebelytics/pagination-independence-architecture)

![Stars](https://img.shields.io/github/stars/rebelytics/pagination-independence-architecture?style=flat&label=%E2%98%85&color=d97757) **Tür:** skill · **Lisans:** CC-BY-4.0

E-ticaret ve liste siteleri için ileri düzey SEO mimarisi. Gerçek talebe dayanan alt kategoriler planlar; böylece ürünler 2., 3. ve sonraki sayfalara bağlı kalmadan bulunabilir.

- **Ne zaman kullanılır:** Büyük bir kataloğun var ve sayfalanmış listelerle ne yapacağını düşünüyorsan.
- **Kaynak:** [rebelytics/pagination-independence-architecture](https://github.com/rebelytics/pagination-independence-architecture)

**Kurulum**

```bash
git clone https://github.com/rebelytics/pagination-independence-architecture.git ~/.claude/skills/pagination-independence-architecture
```

[↑ Başa dön](#top)

## Katkı

Buraya yakışan bir skill mi biliyorsun? Orijinal repo bağlantısıyla [issue aç](https://github.com/sedatonat/awesome-claude-skills/issues/new) ya da pull request için [CONTRIBUTING.md](CONTRIBUTING.md) dosyasına bak.

## Emeği geçenler ve lisans

Derleyen: [Sedat Onat](https://github.com/sedatonat). Her skill kendi yazarına aittir ve kendi lisansını korur; bu repo yalnızca bağlantı verir. Listenin metni [CC BY 4.0](LICENSE) ile paylaşılır. Anthropic ile bağlantılı değildir.
