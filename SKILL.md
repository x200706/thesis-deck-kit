---
name: thesis-deck-kit
description: 做論文口試、計畫發表、進度報告、研討會等研究型簡報（.pptx），以及簡報裡的研究圖表：分群散布圖、預測與觀測對比圖、長條圖、流程圖、表格，並寫每頁口稿。預設無彩色，重點用亮桃紅和螢光黃，也可以換成使用者給的顏色。使用者說「做口試簡報」「論文簡報」「報告投影片」「幫我寫口稿」「畫分群圖」「畫預測對比圖」「這個表格怎麼排」，或要修改這類簡報、把論文變成簡報時，都先讀這個技能，即使他沒有提到技能名稱。
---

# 論文簡報工具箱

目標是一份**講者講得順、聽眾跟得上、之後改得動**的研究簡報。聽眾手上常常已經有論文，所以簡報負責講重點，細節留給論文和口稿。

用使用者的語言做簡報和溝通；下面的例句用繁體中文。

## 流程

1. **問清楚**（見下一節），一次問完。
2. **先對齊再動手**：列出每一頁的標題和放什麼，使用者點頭才做。修改舊簡報時，先列「要改哪幾頁、改成什麼」。
3. **寫程式產生簡報**：把本檔最後的程式存成 `deckkit.py`，另寫一支 `build.py` 呼叫它。之後改內容只改 `build.py`。
4. **自動檢查** `audit()`，再**逐頁轉成圖片親眼看**。
5. **交件**：說清楚改了哪幾頁、哪些數字是新算的、哪裡沒把握。

## 先問使用者

能從他給的檔案看出來的就不要問。

| 要問的事 | 為什麼 | 沒回答時 |
|---|---|---|
| **配色** | 預設是無彩色（白、灰、黑），重點用亮桃紅和螢光黃，適合大多數場合。使用者想要自己的顏色時，給一個主色或二到五色都可以（色碼、形容、配色圖），第一個當主色 | 用無彩色預設，交件時說一聲可以換 |
| **題目與材料** | 論文、數據、圖檔在哪裡 | 一定要有 |
| **頁數或時間** | 一頁大約 1～1.5 分鐘 | 用時間換算頁數，先列大綱 |
| **聽眾是誰** | 決定講多深，見下表 | 假設是同領域的老師 |
| 重點色 | 只用在「要大家看的那一個」 | 亮桃紅；跟使用者給的顏色太像時自動改用靛藍或綠 |
| 有沒有必放或不放的東西 | 學校規定、上次被問的問題 | 照論文章節 |

| 聽眾 | 想聽什麼 | 怎麼調整 |
|---|---|---|
| 口試委員 | 上次的問題改了什麼、證據在哪 | 問題 → 回覆 → 結果，標論文頁碼 |
| 指導老師 | 方法對不對、下一步 | 先給結果表，再說問題和選項 |
| 主管、計畫審查 | 成果、能用在哪 | 兩三頁，技術細節不講 |
| 應用領域專家 | 現象、個案 | 用他們領域的指標，指出是哪一天、哪個地點 |
| 一般來賓 | 這能做什麼 | 像介紹產品，先錄好示範影片，不靠現場網路 |

## 內容原則

- **嘴巴沒講的，就不放上畫面。** 其餘放口稿或備用頁。這是最常要刪東西的原因。
- **標題直接寫結論**：「分群模型讓 5 群的誤差全部下降」，不要只寫「實驗結果」。
- **一頁一個重點，一頁一個門檻。** 有多種門檻或指標時，每頁挑最能說明那個問題的一種，其他指到論文頁碼。
- **先講動機。** 聽眾隔了幾個月就忘了，用 2～3 分鐘回顧為什麼做、要解決什麼，再進細節。
- **有前有後。** 有上一版時，放一頁「之前 → 現在」對照，看得出這段時間多做了什麼。參數也一樣，預設值和最後值並列。
- **先講好的，再講壞的**，但壞的一定要有。畫面不用「很差」「代價」這種替自己扣分的標題，改寫成中性的事實；同時在口稿備好誠實的答案，因為聽眾翻論文就看得到。
- **回答問題用問答式**：小字 `Q1｜對方的問題`，標題 `R1｜一句話回覆`。畫面不寫是誰問的，口稿再稱呼。
- **公式先講成一句話**，例如「離得越近，影響越大」，公式放旁邊。
- **用詞從頭到尾一致**，第一次出現就說明。畫面沒有的縮寫，口稿也不要唸。
- **數字一致**：摘要、表格、結論裡同一個數字要一樣。新算的數字要註明「新增分析」和算法，不要混在論文原有的結果裡。

## 頁面類型

| 頁面 | 用什麼 | 規則 |
|---|---|---|
| 封面 | `cover` | 題目、報告人、單位、日期、**地點** |
| 目錄 | `toc` | 每章一行短說明，不要囉嗦 |
| 章節頁 | `chapter` | **只有編號、章名、一行副標，垂直置中。** 不放摘要卡片或色塊，講者會被它們干擾 |
| 小節過場 | `section` | 一章裡換主題時插一頁，提醒講者接下來講什麼。一個小節有兩頁以上才用，不要緊接在章節頁後面 |
| 動機 | `card` × 3 ＋ 核心問題 | 每張卡片一個大數字、一句「所以呢」 |
| 問答 | `slide(kicker=…)` | 上面結論或表格，下面做法與依據 |
| 圖＋說明 | `picture`＋`card` | 圖占六成以上，旁邊最多兩張卡 |
| 比較 | `bars`／`table`＋`stat` | 大數字卡最多三張 |
| 結論 | 左結論、右未來方向 | 各 2～4 點，每點三行內 |
| 結束 | `end` | 文字和圖形整組垂直置中 |

**版面**：16:9。左側是章節導航，目前章節亮起來；標題固定在同一個位置；右上角頁碼。內容從 x＝2.02 到 12.94 吋。標題 24 pt、內文 14 pt 以上、圖中文字 12 pt 以上、來源註記 11 pt。卡片高度跟著內容走，不要留一大塊空白。

**螢光筆**（`mark=True`）和**粗框**（`frame=True`）是給講者的提醒，標在「一緊張就會忘記講」的地方，一頁最多兩處，口稿同一段寫【記得講】。

## 配色

預設是**無彩色**：白底、淺灰、近黑的字，看不出是哪一種風格，誰用都合適。顏色只留給重點：**亮桃紅**給自己的方法、預測線和要大家看的那一個，**螢光黃**畫重點句。

```text
Deck(["章節一", "章節二"])                          # 無彩色預設
Deck([…], "1B3C73")                                 # 使用者給了主色
Deck([…], ["1B3C73", "AFC4E8"], accent="FF8A3D")    # 給了整組，第一個是主色；重點色也可以自己指定
```

- 使用者沒提顏色就用預設，不要替他加顏色。
- 給一整組時，照他給的順序，**第一個就是主色**。給的是配色圖時，先取出色碼，列給他確認，並問哪一個是主色。
- 不要拿最深的顏色鋪大面積；主色偏灰偏髒時，先附一個更乾淨的版本讓他比。

| 名稱 | 用在哪 | 無彩色預設 | 使用者給顏色時 |
|---|---|---|---|
| `brand` | 導航色帶、目前章節、表頭、編號圓圈 | C9CED6 | 主色原色 |
| `ink`／`deep` | 標題、大數字、`brand` 上的字（`on_brand`） | 23262B | 給的顏色裡最深的；沒有就用主色加深 |
| `text`／`slate` | 內文／次要的字 | 33373D | 帶一點主色的灰 |
| `tint`／`rail` | 卡片底／導航底 | F3F4F6／F8F9FA | 主色調到很淡 |
| `line` | 所有框線、格線、表格線 | 同一個淺灰 | 同一個淡主色 |
| `mute` | 對照組長條 | C3C8D0 | 搭配色；沒有就用主色的淡色 |
| `obs` | 觀測線（粗） | AEB5BF | 主色 |
| `accent`／`pred` | 自己的方法、預測線（細）、▼、重點框 | FF4F9A 亮桃紅 | 同左，或使用者指定 |
| `marker`／`accent_tint` | 螢光筆／表格重點欄的底 | FFF04D／FFF9BF 螢光黃 | 同左 |

讓整份看起來協調的規則：

- **除了灰，一頁只有桃紅和螢光黃**（分群圖因為要分群例外）。多一種顏色就要說得出它代表什麼。
- **重點色一頁只指向一件事**，畫線、長條、框線和記號，**不寫字**。重點數字用深色字，外面加重點色的框。不要為了對比把重點色壓暗，亮桃紅壓暗會變得又暗又紫。
- **深色不鋪大面積。** 表頭、橫幅、大色塊都不用最深的顏色，整頁會變得很重。
- **淡色底的明度要一致**，不要一張很淡、一張很濃。螢光筆下面的底用白色最清楚。
- **不要用磚紅、暗紅、咖啡紅、橘粉底**，看起來像警告，會嚇到人，除非使用者自己給了紅色。
- **裝飾圖形只留線條。** 封面和感謝頁的三個圈全部鏤空，實心會顯得笨重。
- 顏色寫進 PowerPoint 的佈景主題，使用者之後可以從「設計 → 變化 → 色彩」調整。matplotlib 的圖要重新產生。
- **同一個東西全份同一色。** 旁邊的小長條要跟左邊的圖同色，不然聽眾會以為是另一種資料。
- 換過配色後，把整份縮圖排在一起看一次：哪一頁特別重、特別花，就先改那一頁。
- 主色太淺時，文字會自動改用 `deep`，不要硬把原色拿來寫字。`fig_clusters`、`fig_compare` 也要傳同一組 `colors`，圖和頁面才會同色。

## 圖表規則

**每張圖都要**：X 軸和 Y 軸的名稱與單位、看得出誰是誰的圖例、回答一個問題。答不出來是哪個問題，就刪掉。口稿先說 X 軸、Y 軸，再說看到什麼。

| 圖 | 函式 | 規則 |
|---|---|---|
| **分群圖** | `fig_clusters` | 每群**不同顏色＋不同形狀**，實心空心交錯，黑白列印也分得出來。代表點放大加深色粗框、寫名字。顏色用柔和的淡色加深一點的外框；淡色在色弱眼中可能相近，所以形狀一定要不同。圖例寫每群數量。有地理位置就畫輪廓、北方、等比例；沒有就用降維座標並寫清楚。旁邊放表格說明每群的特徵。代表點怎麼選要講明，不要說成「代表整群」 |
| **預測和觀測對比** | `fig_compare` | 每個方法一格，上下並列，**同一段時間、同一個 Y 軸範圍**。觀測用灰色（或主色）粗線在下，**預測用重點色細線在上**，一眼看出差在哪。要講的時間點畫 ▼，旁邊用 `hbars` 列出那一刻的數字，顏色和粗細跟著圖走（觀測灰、粗；預測重點色、用 `thin` 畫細）。選哪段時間要有規則並寫出來 |
| **長條圖** | `bars` | 用原生圖表，PowerPoint 裡能改。對照組用灰（`mute`）、自己的方法用重點色，數字直接標上。Y 軸從 0 開始 |
| **流程圖** | `flow` | **一律無彩色**：白底、灰底、細黑框、直角。五顏六色的圓角方塊看起來像 AI 隨手做的。上下是資料流，左右是判斷，菱形只放是非題。這次新增的步驟用淺灰底加粗框。方塊可以直接在 PowerPoint 裡搬 |
| **表格** | `table` | 只留要比較的欄位。單位寫在表頭。最重要的一欄或一列用 `best_col`／`best_row`。第一欄靠左，數字置中，小數位數一致。沒有值寫「—」並註明原因 |

- 不要雙 Y 軸。單位不同就分兩張圖。
- 圖用 1:1 尺寸輸出（圖寬＝投影片上的寬度），字級才是真的。輸出 300 dpi。
- 論文原圖的字放到投影片上通常太小，**重畫一張簡報專用的**，不要覆蓋論文的圖檔。
- 該領域有慣用配色時照慣例，例如氣溫圖用冷暖色階。
- 拿到的如果只是平均、標準差，就不要編出資料點來畫圖。

## 口稿

放在每頁的備忘稿，寫成可以直接唸的話。

1. **接上一頁**：一句話說這頁要回答什麼。
2. **怎麼看圖**：X 軸、Y 軸、顏色是誰。
3. **看到什麼**：先結論，再一兩個數字。
4. **帶到下一頁**。

- 一般頁 150～350 字。中文大約一分鐘 200～250 字，但自己唸會比工具唸慢，請講者一定要自己計時。
- 數字換成好懂的說法：「一年 8,760 小時裡，誤報 20 小時」比只說「誤報率很高」清楚。
- 可能被追問的，寫成（若被問到……：……）放在最後，不算在講稿時間裡。答案要誠實，不知道就寫不知道。
- 找不到原因時不要替講者編理由，直接請他補。

## 修改既有簡報

- **先備份、再比對。** 使用者可能手動改過，拿他現在手上那份當底，不要用自己的舊版蓋過去。
- **只改他說的地方。** 看起來怪的設計可能是他刻意做的，先問。
- 他說「先不要改」就只回答問題，不動檔案。論文正文和簡報分開，改一邊不等於可以改另一邊。
- 改了數字，就一起找出所有出現同一個數字的頁面和口稿。
- 雲端預覽會換字型、把圖表變模糊。先用 PowerPoint 開來看，再判斷是不是真的壞了。

## 交件前檢查

- [ ] `audit()` 沒有問題，或每一項都看過了
- [ ] 每一頁都轉成圖片看過：沒有跑版、缺字、一個字掉到下一行、文字壓到線
- [ ] 每張圖都有 X、Y 軸名稱和單位；同一個東西全份同一色
- [ ] 流程圖是無彩色
- [ ] 整份縮圖排在一起看：輕、清爽，沒有大塊深色、沒有磚紅暗紅；重點色一頁只指向一件事
- [ ] 章節頁沒有多餘的色塊，有垂直置中
- [ ] 標題連起來唸一遍，就是整個故事
- [ ] 同一個數字在每一頁和口稿都一樣，新算的有註明
- [ ] 每頁都有口稿；畫面上沒講到的都刪了
- [ ] 封面的地點、日期、姓名請使用者自己再看一次

轉圖片：`soffice --headless --convert-to pdf deck.pptx && pdftoppm -png -r 80 deck.pdf page`。環境裡沒有微軟正黑體時會用別的字型代替，換行可能不同，交件時請使用者用 PowerPoint 翻一次。

## 怎麼用程式

需要 `python-pptx`、`numpy`、`matplotlib`。把下面整段存成 `deckkit.py`：

```bash
python3 -c "import re;s=open('SKILL.md',encoding='utf-8').read();open('deckkit.py','w',encoding='utf-8').write(re.search(r'\x60{3}python\n(\"{3}deckkit.*?)\n\x60{3}',s,re.S)[1])"
```

`build.py` 的寫法（題目換成使用者的；要換色就在章節後面加色碼）：

```text
from deckkit import *
d = Deck(["問題與回覆", "實驗結果", "結論"], rail_title="論文口試", rail_foot="學校\n系所")
d.cover("題目第一行\n題目第二行", "副標", [("報告人：", "…"), ("地點：", "…")], "口稿")
d.toc(["一行說明", "一行說明", "一行說明"], "口稿")
d.chapter(1, "一行副標", "口稿")
s = d.slide("R1｜一句話回覆", 1, "口稿", kicker="Q1｜對方的問題")
table(s, X0, 1.1, W, [["項目", "之前", "現在"], ["…", "…", "…"]], best_col=2)
card(s, X0, 4.2, 5.3, 1.8, "依據", ["• 第一點", "• 第二點"], tone="accent")
fig_clusters("c.png", xy, labels, {0: (12, "代表點名稱")}, "X 軸（單位）", "Y 軸（單位）")
picture(s, "c.png", X0, 1.0, 6.3, "給看不到圖的人的一句描述", "圖說")
d.save("deck.pptx"); print("\n".join(audit("deck.pptx")))
```

座標單位是英吋，`X0`、`X1`、`W` 是內容區的左界、右界和寬度。顏色一律寫名稱（`"brand"`、`"accent"`…），不要寫死色碼，換配色才會一起變。函式不夠用時，直接用 `box`、`text` 和 python-pptx 組合。

```python
"""deckkit：預設無彩色，也能由一個主色或一整組顏色推出整套配色，並畫出論文／研究簡報的常用頁面與圖表。
需要 python-pptx、numpy、matplotlib。座標單位都是英吋，投影片 13.333 × 7.5。"""
import copy, math, re
import numpy as np
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_THEME_COLOR as TC
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.oxml import parse_xml
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# ---------- 1. 配色：不給顏色就用無彩色；給主色或一組顏色就推出整套（OKLCH 推算，對比度用 WCAG 公式檢查） ----------
_M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]])
_M2 = np.array([[.2104542553, .793617785, -.0040720468], [1.9779984951, -2.428592205, .4505937099], [.0259040371, .7827717662, -.808675766]])
_CVD = [np.eye(3),   # 正常、紅色弱、綠色弱（Machado 2009，最嚴重程度）
        np.array([[.152286, 1.052583, -.204868], [.114503, .786281, .099216], [-.003882, -.048116, 1.051998]]),
        np.array([[.367322, .860646, -.227968], [.280085, .672501, .047413], [-.01182, .04294, .968881]])]


def _lin(hexc):
    c = np.array([int(hexc.strip("# ")[i:i + 2], 16) for i in (0, 2, 4)]) / 255
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)


def _hex(lin):
    c = np.clip(lin, 0, 1)
    c = np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
    return "".join(f"{round(v * 255):02X}" for v in c)


def _lab(lin): return _M2 @ np.cbrt(np.clip(_M1 @ lin, 0, None))


def to_lch(hexc):
    L, a, b = _lab(_lin(hexc))
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360


def lch(L, C, h):
    """OKLCH → hex；超出螢幕色域就慢慢降彩度，色相不跑掉。"""
    while True:
        lab = np.array([L, C * math.cos(math.radians(h)), C * math.sin(math.radians(h))])
        lin = np.linalg.solve(_M1, np.linalg.solve(_M2, lab) ** 3)
        if C <= .002 or (lin.min() >= -.001 and lin.max() <= 1.001): return _hex(lin)
        C -= .004


def contrast(a, b):
    y = sorted((_lin(c) @ [.2126, .7152, .0722] for c in (a, b)), reverse=True)
    return (y[0] + .05) / (y[1] + .05)


def readable(L, C, h, bg="FFFFFF", ratio=4.5):
    while contrast(lch(L, C, h), bg) < ratio and L > .15: L -= .01
    return lch(L, C, h)


NEUTRAL = dict(brand="C9CED6", ink="23262B", text="33373D", white="FFFFFF", tint="F3F4F6", rail="F8F9FA", mute="C3C8D0", deep="23262B",
               on_brand="23262B", obs="AEB5BF", accent="FF4F9A", marker="FFF04D", accent_tint="FFF9BF")      # 預設：無彩色＋亮桃紅＋螢光黃


def _colors(colors):
    """'1B3C73'、'1B3C73,AFC4E8' 或 ['1B3C73', 'AFC4E8'] 都可以，照給的順序，第一個是主色。沒給就是無彩色。"""
    return [c.strip("# ").upper() for c in (re.split(r"[,\s]+", colors.strip()) if isinstance(colors, str) else colors or [NEUTRAL["brand"]])]


def _apart(a, b): return abs((a - b + 180) % 360 - 180)


def make_palette(colors=None, accent=None):
    """colors 不給＝無彩色預設；給一個主色，或二到五色的整組配色，第一個就是主色。accent＝重點色，沒給就用亮桃紅，跟給的顏色太像時改用靛藍或綠。
    分工：主色當主角；最深的只寫字和畫細線；其餘當對照組；重點色給預測線、自己的方法和要大家看的那一個；螢光黃畫重點句。"""
    p = dict(NEUTRAL)
    if colors:
        cs = _colors(colors); lab = {c: to_lch(c) for c in cs}; brand = cs[0]; L, C, h = lab[brand]
        k = min(1, C / .08)                      # 主色接近灰時，其他顏色也跟著收斂
        dark = min((c for c in cs if lab[c][0] < .45), key=lambda c: lab[c][0], default=None)
        side = next((c for c in cs[1:] if c != dark and lab[c][0] >= .6), None); tint = lch(.965, .026 * k, h); ink = dark or lch(.33, .06 * k, h)
        used = [v[2] for v in lab.values() if v[1] > .05]; room = lambda t: min([_apart(t, u) for u in used] or [180])
        ah = next((t for t in (358, 270, 165) if room(t) >= 40), max((358, 270, 165), key=room))
        p.update(brand=brand, ink=ink, text=lch(.33, .035 * k, to_lch(ink)[2]), tint=tint, rail=lch(.982, .014 * k, h), mute=side or lch(.85, .05 * k, h),
                 deep=dark or readable(min(L, .52), max(C * .8, .02), h, bg=tint), obs=lch(min(max(L, .66), .80), min(max(C, .05 * k), .10), h),
                 on_brand=ink if contrast(ink, brand) >= 4.5 else max(("FFFFFF", ink), key=lambda c: contrast(c, brand)))
        if ah != 358: p["accent"] = lch(.66, .19, ah)
    if accent: p["accent"] = accent.strip("# ").upper()                 # 重點色原色照用，不壓暗：畫線、長條、框線和記號，不寫字
    p["pred"] = p["accent"]                                             # 觀測：灰或主色、粗；預測：重點色、細
    return p


def cluster_colors(colors, k):
    """柔和的分群色：先用使用者給的顏色（調成差不多的明度），再加重點色，不夠再逐一挑「在正常與色弱視覺下，跟已選顏色都離最遠」的。"""
    views = lambda c: [_lab(np.clip(m @ _lin(c), 0, 1)) for m in _CVD]
    dist = lambda a, b: min(np.linalg.norm(x - y) * (.6 if i == 0 else 1) for i, (x, y) in enumerate(zip(a, b)))
    far = lambda c: min((dist(seen[c], seen[o]) for o in out), default=1)
    pool = [lch(l, c, t) for l in (.62, .70, .78, .84) for c in (.09, .13, .16) for t in range(0, 360, 15) if 165 <= t < 300 or l > .69 and t >= 300]      # 不自動挑紅、橘、黃、土色和黃綠，使用者自己給的才用
    pool = [c for c in pool if to_lch(c)[1] >= .08]; seen, out = {c: views(c) for c in pool}, []
    cs = _colors(colors) + [make_palette(colors)["accent"]]
    for i, c in enumerate(cs):                     # 接近白或灰的跳過；重點色一定放，色弱時跟主色相近就靠形狀分
        L, C, h = to_lch(c)
        if i and (L > .945 or C < .04): continue
        c2 = min(max(C, .14 if 70 < h < 115 else .12 if L > .84 else .10), .18); ls = [.55] if L < .45 else [min(max(L, .58), .86 if 70 < h < 115 else .77)]
        if 0 < i < len(cs) - 1 and L > .84: ls += [.70, .73, .83, .86]          # 很淡的搭配色：加深到跟前面的顏色分得最開
        for l in ls: seen[lch(l, c2, h)] = views(lch(l, c2, h))
        c = max((lch(l, c2, h) for l in ls), key=far)
        if len(out) < k and (far(c) > .045 or i == len(cs) - 1): out.append(c)
    while len(out) < k:                            # 盡量不挑同色系的（色相差 35 度以上），沒得挑了才放寬
        out.append(max([c for c in pool if all(_apart(to_lch(c)[2], to_lch(o)[2]) >= 35 for o in out)] or pool, key=far))
    return out


def edge(c):
    """淡色點的外框：同色相加深，白底上才看得清楚。粉紅加深會變暗紅，所以只加深一點點。"""
    L, C, h = to_lch(c); return lch(max(L - (.05 if _apart(h, 0) < 35 else .22 if L > .8 else .14), .42), C, h)


# ---------- 2. 簡報骨架：左側導航、標題、頁碼都做在版面配置，投影片上只放內容 ----------
X0, X1, W = 2.02, 12.94, 10.92          # 內容區左右界與寬度
_SLOT = dict(text=(TC.TEXT_1, 0), white=(TC.BACKGROUND_1, 0), ink=(TC.TEXT_2, 0), rail=(TC.BACKGROUND_2, 0), brand=(TC.ACCENT_1, 0),
             accent=(TC.ACCENT_2, 0), tint=(TC.ACCENT_3, 0), accent_tint=(TC.ACCENT_4, 0), mute=(TC.ACCENT_5, 0), deep=(TC.ACCENT_6, 0),
             slate=(TC.TEXT_1, .25), line=(TC.ACCENT_1, .65))
_AL = dict(l=PP_ALIGN.LEFT, c=PP_ALIGN.CENTER, r=PP_ALIGN.RIGHT)
_AN = dict(t=MSO_ANCHOR.TOP, m=MSO_ANCHOR.MIDDLE, b=MSO_ANCHOR.BOTTOM)


class Deck:
    def __init__(self, chapters, colors=None, accent=None, rail_title="研究報告", rail_foot="", font="Microsoft JhengHei"):
        """chapters＝章節名稱清單（最多 9 個）。colors 不給＝無彩色；給主色或整組配色時，第一個是主色。顏色寫進佈景主題，之後在 PowerPoint 換佈景主題色彩也有效。"""
        self.pal, self.chapters = make_palette(colors, accent), chapters; put.marker = self.pal["marker"]
        _SLOT["on_brand"] = _SLOT["white" if self.pal["on_brand"] == "FFFFFF" else "ink"]
        self.prs = prs = Presentation()
        prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
        self._theme(font)
        prs.core_properties.author, prs.core_properties.last_modified_by, prs.core_properties.title = "", "", rail_title
        L = list(prs.slide_layouts); base = copy.deepcopy(L[5].shapes._spTree)
        for ph in list(base):
            if ph.tag == qn("p:sp") and ph.find(".//" + qn("p:ph")).get("type") != "title": base.remove(ph)
        for n, lay in enumerate(L):
            if n > len(chapters): prs.slide_layouts.remove(lay); continue
            tree = lay._element.cSld.spTree; tree.getparent().replace(tree, copy.deepcopy(base))
            lay._element.set("type", "titleOnly")
            lay._element.cSld.set("name", f"{n:02d} {chapters[n - 1]}" if n else "00 封面與開場")
            t = lay.placeholders[0]; t.left, t.top, t.width, t.height = map(Inches, (X0, .23, 10.1, .55))
        self.layouts = list(prs.slide_layouts)
        for n, lay in enumerate(self.layouts): self._rail(lay, n, rail_title, rail_foot)

    def _theme(self, font):
        p, m = self.pal, self.prs.slide_master
        part = m.part.part_related_by(RT.THEME); x = part.blob.decode("utf-8")
        cols = dict(dk1="text", lt1="white", dk2="ink", lt2="rail", accent1="brand", accent2="accent", accent3="tint",
                    accent4="accent_tint", accent5="mute", accent6="deep", hlink="deep", folHlink="ink")
        x = re.sub(r"<a:clrScheme.*?</a:clrScheme>", '<a:clrScheme name="deckkit">' + "".join(
            f'<a:{k}><a:srgbClr val="{p[v]}"/></a:{k}>' for k, v in cols.items()) + "</a:clrScheme>", x, flags=re.S)
        x = re.sub(r'(<a:m(?:aj|in)orFont>\s*)<a:latin[^>]*/>\s*<a:ea[^>]*/>',
                   lambda g: f'{g[1]}<a:latin typeface="{font}"/><a:ea typeface="{font}"/>', x)
        part._blob = re.sub(r'(script="Hant" typeface=")[^"]*', lambda g: g[1] + font, x).encode("utf-8")
        s = m._element.find(".//" + qn("p:titleStyle") + "/" + qn("a:lvl1pPr")); s.set("algn", "l")
        r = s.find(qn("a:defRPr")); r.set("sz", "2400"); r.set("b", "1"); r.find(".//" + qn("a:schemeClr")).set("val", "tx2")
        for ph in list(m.placeholders):
            if ph.placeholder_format.type is not None and ph.placeholder_format.idx in (10, 11, 12): ph._element.getparent().remove(ph._element)

    def _rail(self, lay, n, title, foot):
        s = self.prs.slides.add_slide(lay); k = len(self.chapters); step = min(1.0, 4.4 / k)
        box(s, 0, 0, 1.71, 7.5, "rail", name="導航底"); box(s, 0, 0, .08, 7.5, "brand", name="導航色帶")
        text(s, .21, .4, 1.4, .33, [title], 14, "ink", True); text(s, .21, .76, 1.4, .3, ["報告導航"], 12, "slate")
        for i, c in enumerate(self.chapters, 1):
            on = i == n
            b = box(s, .21, 1.56 + (i - 1) * step, 1.32, min(.72, step - .1), "brand" if on else "white", None if on else "line", round_=.12, name=f"導航 {i:02d}")
            put(b, [[(f"{i:02d}", dict(size=11))], [(c, dict(size=12))]], 12, "on_brand" if on else "slate", on, "c", "m", .03)
        if foot: text(s, .19, 6.3, 1.45, .8, foot.split("\n"), 11, "slate", align="c")
        num = text(s, 12.29, .31, .65, .31, ["#"], 14, "deep", True, "r")
        r = num._element.find(".//" + qn("a:r")); r.tag = qn("a:fld"); r.set("id", "{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}"); r.set("type", "slidenum")
        for sp in list(s.shapes):                                   # 畫好的東西搬進版面配置，暫用投影片丟掉
            if not sp.is_placeholder: lay._element.cSld.spTree.append(sp._element)
        ids = self.prs.slides._sldIdLst; self.prs.part.drop_rel(ids[-1].rId); ids.remove(ids[-1])

    # ---- 頁面類型 ----
    def slide(self, title, chapter=0, note="", kicker=None):
        """內容頁。kicker 是標題上方的小字，用在問答頁：kicker='Q1｜…'、title='R1｜…'。"""
        s = self.prs.slides.add_slide(self.layouts[chapter]); s.shapes.title.text_frame.text = title
        put(s.shapes.title, [title], 24, "ink", True, "l", "m", 0)
        rule = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(X0), Inches(.83), Inches(X1), Inches(.83)); _line(rule, "brand", 1.5); rule.name = "標題線"
        if kicker:
            _move(s.shapes.title, X0, .36, 10.1, .42); a, _, b = kicker.partition("｜")
            text(s, X0, .06, 10.1, .3, [[(a + "｜", dict(color="deep", bold=True)), (b, {})]], 14, "slate")
        s.notes_slide.notes_text_frame.text = note
        return s

    def _big(self, chapter, title, sub, note, top, y, size=36):
        s = self.prs.slides.add_slide(self.layouts[chapter]); _move(s.shapes.title, X0 + .15, y, 10.2, .8)
        put(s.shapes.title, [title], size, "ink", True, "l", "m", 0)
        text(s, X0 + .15, y + .85, 10.2, .5, [sub], 16, "slate"); top and top(s)
        s.notes_slide.notes_text_frame.text = note
        return s

    def cover(self, title, sub, info, note="", tag=None):
        """title 可用 \\n 分兩行；info＝[(欄位, 內容), …]。"""
        s = self.prs.slides.add_slide(self.layouts[0]); _move(s.shapes.title, X0 + .15, 1.35, 7.6, 1.5)
        put(s.shapes.title, title.split("\n"), 32, "ink", True, "l", "b", 0); text(s, X0 + .15, 3.0, 7.6, .7, [sub], 16, "slate")
        for i, (a, b) in enumerate(info): text(s, X0 + .15, 4.35 + i * .42, 7.6, .4, [[(a + "　", dict(color="slate")), (b, {})]], 16)
        self._circles(s, 1.55)
        if tag: put(box(s, X0 + .15, .75, 2.9, .4, "tint", None, round_=.5, name="標記"), [tag], 14, "ink", True, "c", "m")
        s.notes_slide.notes_text_frame.text = note
        return s

    def _circles(self, s, y):
        """封面和感謝頁的三個圈，全部鏤空。"""
        for x, dy, d, c in ((9.75, 0, 2.5, "brand"), (10.95, 1.75, 1.5, "mute"), (9.75, 2.35, .7, "accent")):
            box(s, x, y + dy, d, d, None, c, 2.5, shape=MSO_SHAPE.OVAL, name="封面圓圈")

    def toc(self, subs, note=""):
        s = self.slide("目錄", 0, note); n = len(self.chapters); gap = .4 if n <= 3 else .15; h = min(1.45, (5.75 + gap) / n - gap); k = min(.84, h * .68)
        for i, (c, d) in enumerate(zip(self.chapters, subs)):
            y = 1.2 + i * (h + gap); m = y + h / 2; box(s, X0, y, W, h, "white", "line", round_=.06, name="目錄列"); badge(s, X0 + .3, m - k / 2, k, f"{i + 1:02d}", "brand", 20 if h > 1 else 14)
            if h > 1.1: text(s, X0 + 1.5, m - .46, 9, .5, [c], 24, "ink", True); text(s, X0 + 1.5, m + .1, 9, .4, [d], 15, "slate")
            else: text(s, X0 + 1.4, m - .22, 3.4, .44, [c], 20, "ink", True, anchor="m"); text(s, X0 + 4.9, m - .22, 5.8, .44, [d], 14, "slate", anchor="m")
        return s

    def chapter(self, n, sub, note=""):
        """章節頁：只有編號、章名、一行副標，垂直置中。不要加摘要卡片。"""
        return self._big(n, self.chapters[n - 1], sub, note, lambda s: text(s, X0 + .1, 1.75, 4, 1.75, [f"{n:02d}"], 96, "brand", True, anchor="b"), 3.55)

    def section(self, n, title, sub, note=""):
        """小節過場頁：換主題前停一下，提醒講者接下來講什麼。"""
        return self._big(n, title, sub, note, lambda s: text(s, X0 + .15, 2.95, 10, .4, [f"{n:02d}　{self.chapters[n - 1]}"], 16, "slate", True), 3.4)

    def end(self, title="感謝聆聽", sub="敬請指教", note=""):
        return self._big(0, title, sub, note, lambda s: self._circles(s, 2.05), 3.1, 40)

    def save(self, path): self.prs.save(path); return path


# ---------- 3. 零件 ----------
def _color(fmt, c):
    if c in _SLOT:
        fmt.theme_color, b = _SLOT[c]
        if b: fmt.brightness = b
    else: fmt.rgb = RGBColor.from_string(c.strip("#"))


def _line(sh, c, w=1.0, arrow=False):
    st = sh._element.find(qn("p:style")); st is not None and sh._element.remove(st)      # 拿掉預設陰影
    _color(sh.line.color, c); sh.line.width = Pt(w)
    if arrow: ln = sh.line._get_or_add_ln(); ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle"}))


def _move(sh, x, y, w, h): sh.left, sh.top, sh.width, sh.height = map(Inches, (x, y, w, h))


def put(sh, paras, size=14, color="text", bold=False, align="l", anchor="t", pad=.0, gap=0):
    """paras 每一項是一段：字串，或 [(文字, {size, color, bold, mark}), …]。mark=True 畫螢光。段首「• 」會變成真的項目符號。"""
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = _AN[anchor]
    tf.margin_left = tf.margin_right = Inches(pad); tf.margin_top = tf.margin_bottom = Inches(min(pad, .05))
    while len(tf.paragraphs) > 1: tf._txBody.remove(tf.paragraphs[-1]._p)
    for i, runs in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        for r in list(p.runs): p._p.remove(r._r)
        p.alignment = _AL[align]; runs = [(runs, {})] if isinstance(runs, str) else runs
        if gap and i: p.space_before = Pt(gap)
        if runs and runs[0][0].startswith("• "):
            runs = [(runs[0][0][2:], runs[0][1])] + list(runs[1:]); pp = p._p.get_or_add_pPr(); pp.set("marL", "201168"); pp.set("indent", "-201168")
            pp.append(parse_xml('<a:buChar xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" char="•"/>'))
        for t, o in runs:
            r = p.add_run(); r.text = t; f = r.font; f.size, f.bold = Pt(o.get("size", size)), o.get("bold", bold); _color(f.color, o.get("color", color))
            rp = r._r.get_or_add_rPr(); rp.set("lang", "zh-TW")
            if o.get("mark"): rp.append(parse_xml('<a:highlight xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:srgbClr val="%s"/></a:highlight>' % put.marker))
    return sh


put.marker = NEUTRAL["marker"]      # 螢光色


def text(s, x, y, w, h, paras, size=14, color="text", bold=False, align="l", anchor="t", gap=0):
    return put(s.shapes.add_textbox(*map(Inches, (x, y, w, h))), paras, size, color, bold, align, anchor, 0, gap)


def box(s, x, y, w, h, fill="white", line=None, lw=1.0, round_=None, shape=None, name=None):
    b = s.shapes.add_shape(shape or (MSO_SHAPE.ROUNDED_RECTANGLE if round_ else MSO_SHAPE.RECTANGLE), *map(Inches, (x, y, w, h)))
    st = b._element.find(qn("p:style")); st is not None and b._element.remove(st)
    if round_ and not shape: b.adjustments[0] = min(.5, round_ if round_ == .5 else .1 / min(w, h))
    if fill: b.fill.solid(); _color(b.fill.fore_color, fill)
    else: b.fill.background()
    _line(b, line, lw) if line else b.line.fill.background()
    if name: b.name = name
    return b


def badge(s, x, y, d, t, color="brand", size=14):
    return put(box(s, x, y, d, d, color, shape=MSO_SHAPE.OVAL, name=f"編號 {t}"), [str(t)], size, "on_brand" if color == "brand" else "white", True, "c", "m")


def card(s, x, y, w, h, head, body=(), tone="brand", num=None, frame=False, size=14):
    """tone：'brand' 主色淡底；'plain' 白底細框；'accent' 白底加重點色框，一頁最多一張。frame=True 把框加粗（提醒講者要講）。"""
    fill = dict(brand="tint", plain="white", accent="white")[tone]
    box(s, x, y, w, h, fill, "accent" if tone == "accent" else "brand" if frame else "line" if tone == "plain" else None, 2.25 if frame else 1.5 if tone == "accent" else 1, .1, name=f"卡片｜{head}")
    if num is not None: badge(s, x + .18, y + .16, .42, num)
    text(s, x + (.72 if num is not None else .22), y + .17, w - .4 - (.5 if num is not None else 0), .42, [head], 16, "deep", True, anchor="m")
    if body: text(s, x + .22, y + .7, w - .44, h - .82, list(body), size, gap=4)


def stat(s, x, y, w, h, big, small, tone="brand", size=28):
    """大數字卡。數字下面一定要寫指標名稱和單位。tone='accent' 是白底加重點色框，一頁最多一張。數字一律深色。"""
    a = tone == "accent"; box(s, x, y, w, h, "white" if a else "tint", "accent" if a else None, 1.75, .1, name=f"數字｜{small}")
    text(s, x + .22, y + .12, w - .44, h * .5, [big], size, "deep", True, anchor="m"); text(s, x + .22, y + .16 + h * .5, w - .44, h * .4, [small], 14)


def caption(s, x, y, w, t, align="l"): return text(s, x, y, w, .3, [t], 11, "slate", align=align)


def table(s, x, y, w, rows, cols=None, row_h=.5, size=14, best_col=None, best_row=None, mark=(), merges=(), left=(0,)):
    """第 1 列是表頭。best_col／best_row 用底色標出要看的那欄或那列；mark＝[(列, 欄)] 畫螢光；merges＝[(r0, c0, r1, c1)]。"""
    cols = cols or [1] * len(rows[0]); g = s.shapes.add_table(len(rows), len(cols), *map(Inches, (x, y, w, row_h * len(rows)))); t = g.table
    t._tbl.tblPr.set("bandRow", "0"); sid = t._tbl.tblPr.find(qn("a:tableStyleId")); sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    for j, c in enumerate(cols): t.columns[j].width = Inches(w * c / sum(cols))
    for i, row in enumerate(rows):
        t.rows[i].height = Inches(row_h)
        for j, v in enumerate(row):
            c = t.cell(i, j); pr = c._tc.get_or_add_tcPr(); hot = i and (j == best_col or i == best_row); head = i == 0
            for e in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                pr.append(parse_xml(f'<{e} xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" w="9525"><a:solidFill><a:schemeClr val="accent1"><a:lumMod val="35000"/><a:lumOff val="65000"/></a:schemeClr></a:solidFill></{e}>'))
            c.fill.solid(); _color(c.fill.fore_color, "brand" if head else "accent_tint" if hot else "white" if i % 2 else "rail"); c.vertical_anchor = MSO_ANCHOR.MIDDLE
            col = "on_brand" if head else "ink" if hot or j == 0 else "text"
            put(c, [[(q, dict(mark=(i, j) in mark))] for q in str(v).split("\n")], size, col, bool(head or hot or j == 0), "l" if j in left and not head else "c", "m", .08)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE; c.margin_left = c.margin_right = Inches(.08)
    for r0, c0, r1, c1 in merges: t.cell(r0, c0).merge(t.cell(r1, c1))
    return t


def bars(s, x, y, w, h, cats, series, xlabel, ylabel, fmt="0.00", vmax=None, best=-1):
    """原生長條圖（PowerPoint 裡可改數字）。series＝[(名稱, 數值)]，best 那組用重點色，其餘用灰或主色的淡色。"""
    d = CategoryChartData(); d.categories = cats
    for n, v in series: d.add_series(n, v)
    ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, *map(Inches, (x, y, w, h)), d).chart
    ch.font.size = Pt(12); _color(ch.font.color, "text"); ch.has_title = False; ch.has_legend = len(series) > 1
    if ch.has_legend: ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(13)
    pl = ch.plots[0]; pl.gap_width, pl.overlap = 55, -6; pl.has_data_labels = True; dl = pl.data_labels
    dl.number_format, dl.number_format_is_linked, dl.position = fmt, False, XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(12)
    for i, se in enumerate(pl.series): se.format.fill.solid(); _color(se.format.fill.fore_color, "accent" if i == best % len(series) else "mute" if i == 0 else "line")
    for ax, lab in ((ch.category_axis, xlabel), (ch.value_axis, ylabel)):
        ax.has_title = True; tf = ax.axis_title.text_frame; tf.text = lab; f = tf.paragraphs[0].runs[0].font; f.size, f.bold = Pt(13), False; _color(f.color, "slate"); _color(ax.format.line.color, "line")
    ch.value_axis.minimum_scale = 0; ch.value_axis.maximum_scale = vmax; _color(ch.value_axis.major_gridlines.format.line.color, "line"); ch.value_axis.tick_labels.number_format, ch.value_axis.tick_labels.number_format_is_linked = fmt, False
    return ch


def hbars(s, x, y, w, rows, unit="", label_w=1.5, step=.55, colors=None, fmt="{:.1f}", thin=()):
    """小型橫條，放在圖旁邊比單一時間點。colors 要跟旁邊那張圖同色；thin＝要畫成細條的列，對應圖上的細線。"""
    top = max(v for _, v in rows); full = w - label_w - .95
    for i, (n, v) in enumerate(rows):
        yy = y + i * step; c = (colors or ["mute"] * (len(rows) - 1) + ["accent"])[i]; t = .09 if i in thin else .26; bw = max(.03, full * v / top)
        text(s, x, yy, label_w, .34, [n], 13, anchor="m"); box(s, x + label_w, yy + .17 - t / 2, bw, t, c, name=f"橫條｜{n}")
        text(s, x + label_w + bw + .08, yy, .9, .34, [fmt.format(v) + unit], 13, "ink", True, anchor="m")


def flow(s, nodes, edges):
    """流程圖一律無彩色。nodes＝{代號: (x, y, w, h, 標題, 說明, 種類)}，種類 'box'、'if'（菱形，只放是非題）、'new'（本次新增，灰底粗框）。
    edges＝[(起, 迄, 標籤)] 或 [(起, 迄, 標籤, [(x, y), …])]，中間點用來繞路。上下是資料流，左右是判斷。"""
    sh = {}
    for k, (x, y, w, h, t, d, kind) in nodes.items():
        b = sh[k] = box(s, x, y, w, h, "ECEEEF" if kind == "new" else "F8F9F9" if kind == "if" else "FFFFFF", "text", 2.25 if kind == "new" else 1, shape=MSO_SHAPE.DIAMOND if kind == "if" else None, name=f"流程｜{t}")
        put(b, [[(t, dict(size=15, bold=True))]] + ([[(d, dict(size=12))]] if d else []), 14, "text", align="c", anchor="m", pad=.04)
    side = lambda n: {0: (n[0] + n[2] / 2, n[1]), 1: (n[0], n[1] + n[3] / 2), 2: (n[0] + n[2] / 2, n[1] + n[3]), 3: (n[0] + n[2], n[1] + n[3] / 2)}
    for a, b, lab, *via in edges:
        A, B, pts = side(nodes[a]), side(nodes[b]), list(via[0]) if via else []
        near = lambda S, q: min(S, key=lambda i: math.dist(S[i], q))
        i, j = (near(A, pts[0]), near(B, pts[-1])) if pts else min(((i, j) for i in A for j in B), key=lambda q: math.dist(A[q[0]], B[q[1]]))
        path = [A[i], *pts, B[j]]
        for n, (p, q) in enumerate(zip(path, path[1:])):
            c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *map(Inches, (*p, *q))); _line(c, "text", 1.5, n == len(path) - 2); c.name = f"箭頭｜{a}→{b}"
            if n == 0: c.begin_connect(sh[a], i)
            if n == len(path) - 2: c.end_connect(sh[b], j)
        if lab:
            (ax, ay), (bx, by) = path[0], path[1]; v = abs(ax - bx) < .02
            text(s, (ax + bx) / 2 + (.08 if v else -.4), (ay + by) / 2 - (.15 if v else .32), .8, .3, [lab], 13, "text", True, "l" if v else "c")


def picture(s, path, x, y, w, alt, cap=None):
    p = s.shapes.add_picture(path, Inches(x), Inches(y), width=Inches(w)); p._element.nvPicPr.cNvPr.set("descr", alt); h = p.height / 914400
    if cap: caption(s, x, y + h + .04, w, cap, "c")
    return h


# ---------- 4. 研究圖（matplotlib，輸出尺寸＝投影片上的尺寸，所以字級就是實際字級） ----------
def _plt(p):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": ["Microsoft JhengHei", "PingFang TC", "Noto Sans CJK TC", "WenQuanYi Zen Hei", "DejaVu Sans"], "axes.unicode_minus": False, "font.size": 12,
                         **{k: "#" + p["text"] for k in ("text.color", "axes.labelcolor", "xtick.color", "ytick.color", "axes.edgecolor")}, "axes.linewidth": .7, "grid.color": "#" + p["tint"]})
    import logging; logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
    return plt


MARKS = "osD^vPX*"      # 每群不同形狀；單數群實心、雙數群空心，黑白列印也分得出來


def fig_clusters(out, xy, labels, reps, xlabel, ylabel, colors=None, title="", names=None, land=(), water=(), size=(6.4, 5.6), geo=True):
    """分群散布圖。labels 從 0 開始；reps＝{群: (點的索引, 名稱)}；land／water 是 (n, 2) 的輪廓點，沒有地圖就不給、geo=False。"""
    p = make_palette(colors); plt = _plt(p); xy, labels = np.asarray(xy), np.asarray(labels); k = labels.max() + 1; cols = cluster_colors(colors, k); rim, cols = ["#" + edge(c) for c in cols], ["#" + c for c in cols]
    fig, ax = plt.subplots(figsize=size)
    for q in land: ax.fill(*np.asarray(q).T, fc="#" + p["rail"], ec="#" + p["brand"], lw=.9, zorder=0)
    for q in water: ax.fill(*np.asarray(q).T, fc="white", ec="#" + p["brand"], lw=.9, zorder=1)
    for g in range(k):
        m = labels == g; hollow = g % 2 == 1
        ax.scatter(*xy[m].T, s=34, marker=MARKS[g], fc="white" if hollow else cols[g], ec=rim[g], lw=1.3 if hollow else .8, label=f"{names[g] if names else f'群 {g + 1}'}（{m.sum()}）", zorder=3)
    for g, (i, n) in reps.items(): ax.scatter(*xy[i], s=210, marker=MARKS[g], fc=cols[g], ec="#" + p["ink"], lw=1.8, zorder=5)
    ax.scatter([], [], s=110, marker="o", fc="white", ec="#" + p["ink"], lw=1.8, label="代表點（粗框）")
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=3, fontsize=12, frameon=False, handletextpad=.3, columnspacing=1.2)
    if geo: ax.set_aspect("equal"); ax.annotate("北", xy=(.05, .98), xytext=(.05, .85), xycoords="axes fraction", ha="center", fontsize=12, arrowprops=dict(arrowstyle="-|>", color="#" + p["ink"], lw=1.8))
    if title: fig.suptitle(title, fontsize=14, weight="bold")
    _axes(ax, xlabel, ylabel, "both"); fig.tight_layout(); fig.canvas.draw(); P, taken = ax.transData.transform(xy), []
    for g, (i, n) in reps.items():                          # 代表點的名字：試 8 個方向，挑蓋到最少點、不壓到別的名字的
        best = None
        for dx, dy in ((14, 12), (-14, 12), (14, -12), (-14, -12), (0, 20), (0, -20), (20, 0), (-20, 0)):
            a = ax.annotate(n, xy[i], xytext=(dx, dy), textcoords="offset points", ha="left" if dx > 0 else "right" if dx < 0 else "center", va="center", fontsize=13, weight="bold", zorder=6, bbox=dict(boxstyle="round,pad=.22", fc="white", ec="#" + p["brand"], lw=.8))
            b = a.get_window_extent().padded(6); cost = ((P > b.min) & (P < b.max)).all(1).sum() + 50 * sum(b.overlaps(o) for o in taken) + 50 * sum(b.contains(*P[j]) for j, _ in reps.values())
            if best is None or cost < best[0]: best and best[1].remove(); best = (cost, a, b)
            else: a.remove()
        taken.append(best[2])
    fig.savefig(out, dpi=300, facecolor="white"); plt.close(fig); return out


def _axes(ax, xlabel, ylabel, grid="y"):
    ax.set_xlabel(xlabel, fontsize=13); ax.set_ylabel(ylabel, fontsize=13); ax.tick_params(labelsize=12)
    ax.grid(axis=grid, lw=.9); ax.set_axisbelow(True); ax.spines[["top", "right"]].set_visible(False)


def fig_compare(out, t, obs, preds, xlabel, ylabel, colors=None, accent=None, event=None, size=(7.3, 5.6), ymax=None, date_fmt="%m/%d", ticks=7):
    """預測與觀測對比圖。preds＝{方法: 數列}，上下並列、同一段時間、同一個 Y 軸。event＝要講的那個時間點的索引（畫 ▼）。"""
    p = make_palette(colors, accent); plt = _plt(p); import matplotlib.dates as md; n = len(preds)
    fig, axs = plt.subplots(n, 1, figsize=size, sharex=True, squeeze=False); top = ymax or float(np.ceil(max(np.nanmax(obs), *(np.nanmax(v) for v in preds.values())) * 1.08 / 10) * 10)
    for ax, (name, v) in zip(axs[:, 0], preds.items()):
        a, = ax.plot(t, obs, color="#" + p["obs"], lw=3.2, solid_capstyle="round", zorder=2); b, = ax.plot(t, v, color="#" + p["pred"], lw=1.9, zorder=3)
        ax.set_ylim(0, top); ax.set_xlim(t[0], t[-1]); ax.set_title(name, fontsize=13, weight="bold", color="#" + p["ink"], pad=7); _axes(ax, "", "")
        if event is not None: ax.plot([t[event]], [top * 1.05], marker="v", ms=9, color="#" + p["accent"], clip_on=False, zorder=6)
        if hasattr(t[0], "year") or np.issubdtype(np.asarray(t).dtype, np.datetime64): ax.xaxis.set_major_locator(md.AutoDateLocator(maxticks=ticks)); ax.xaxis.set_major_formatter(md.DateFormatter(date_fmt))
        ax.tick_params(labelbottom=True)
    fig.legend([a, b], ["實際觀測", "模型預測"], loc="upper right", ncol=2, frameon=False, fontsize=13, bbox_to_anchor=(.985, 1.0))
    fig.supxlabel(xlabel, fontsize=13, y=.08 / size[1]); fig.supylabel(ylabel, fontsize=13, x=.05 / size[0])
    fig.subplots_adjust(left=.78 / size[0], right=1 - .2 / size[0], top=1 - .68 / size[1], bottom=.62 / size[1], hspace=.62); fig.savefig(out, dpi=300, facecolor="white"); plt.close(fig); return out


# ---------- 5. 交件前自動檢查 ----------
def audit(path, min_pt=11):
    """回傳問題清單：超出邊界、文字可能溢出、字太小、缺口稿、缺替代文字。估算偏保守，還是要逐頁看圖。"""
    prs, bad = Presentation(path), []
    em = lambda q: sum(1 if ord(c) > 0x2E7F else .56 for c in q)
    for n, s in enumerate(prs.slides, 1):
        if not (s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip()): bad.append(f"第 {n} 頁：沒有口稿")
        for sh in s.shapes:
            x, y, w, h = (v / 914400 for v in (sh.left, sh.top, sh.width, sh.height))
            if x < -.01 or y < -.01 or x + w > 13.35 or y + h > 7.51: bad.append(f"第 {n} 頁：{sh.name} 超出邊界")
            if sh.shape_type == 13 and not sh._element.nvPicPr.cNvPr.get("descr"): bad.append(f"第 {n} 頁：{sh.name} 沒有替代文字")
            cells = [(c.text_frame, sh.table.columns[j].width / 914400, r.height / 914400) for r in sh.table.rows for j, c in enumerate(r.cells) if not c.is_spanned and not c.is_merge_origin] if sh.has_table else [(sh.text_frame, w, h)] if sh.has_text_frame else []
            for tf, cw, chh in cells:
                need, cw = 0, cw - (tf.margin_left + tf.margin_right) / 914400
                if sh.shape_type == 1 and sh.auto_shape_type == MSO_SHAPE.DIAMOND: cw *= .62
                for p in tf.paragraphs:
                    pt = max([r.font.size.pt for r in p.runs if r.font.size] or [0])
                    if p.text and pt and pt < min_pt: bad.append(f"第 {n} 頁：字太小 {pt:g} pt「{p.text[:12]}」")
                    need += math.ceil(em(p.text) * pt / 72 / max(cw, .1) - .02) * pt * 1.25 / 72
                if need > chh + .08: bad.append(f"第 {n} 頁：可能溢出「{tf.text[:14]}」需要 {need:.2f} 吋，只有 {chh:.2f} 吋")
    return bad
```