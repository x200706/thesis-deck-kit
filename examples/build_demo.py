"""示範簡報：題目、地點、數字全部虛構，用程式亂數產生。
用法：python examples/build_demo.py → examples/demo.pptx（無彩色）。想換色就加色碼，例：build_demo.py 1B3C73"""
import pathlib, re, sys
from datetime import datetime, timedelta

HERE = pathlib.Path(__file__).resolve().parent
code = re.search(r"```python\n(\"\"\"deckkit.*?)\n```", (HERE.parent / "SKILL.md").read_text(encoding="utf-8"), re.S)[1]
(HERE / "deckkit.py").write_text(code, encoding="utf-8")          # 程式只維護一份，就在 SKILL.md 裡
sys.path.insert(0, str(HERE))
import numpy as np
from deckkit import *

COLORS = sys.argv[1:] or None      # 不給＝無彩色預設；給主色或整組色碼時，第一個是主色
FIG = HERE / "fig"; FIG.mkdir(exist_ok=True)
rng = np.random.default_rng(7)

# ---------- 虛構資料：湖畔市 180 個共享單車站點 ----------
a = np.linspace(0, 2 * np.pi, 90)
r = 1 + .10 * np.sin(3 * a + .5) + .06 * np.sin(5 * a) + .03 * np.cos(9 * a)
city = np.c_[6.1 * r * np.cos(a) + 6.4, 5.0 * r * np.sin(a) + 5.4]
lake = np.c_[1.45 * (1 + .12 * np.sin(2 * a)) * np.cos(a) + 6.6, 1.0 * (1 + .1 * np.cos(3 * a)) * np.sin(a) + 5.7]
centers = np.array([[9.3, 8.0], [2.9, 7.0], [6.7, 5.7], [9.9, 3.4], [4.0, 2.7]])
spread = [(.95, .8), (.85, 1.0), None, (.95, 1.0), (1.15, .7)]
from matplotlib.path import Path as P
pts, truth = [], []
for g, n in enumerate((42, 34, 30, 38, 36)):
    k = 0
    while k < n:
        if g == 2: t = rng.uniform(0, 2 * np.pi); q = np.array([1.95 * np.cos(t) + 6.6, 1.45 * np.sin(t) + 5.7]) + rng.normal(0, .12, 2)
        else: q = centers[g] + rng.normal(0, spread[g])
        if P(city).contains_point(q, radius=-.15) and not P(lake).contains_point(q, radius=.12) and all(np.hypot(*(q - o)) > .2 for o in pts): pts.append(q); truth.append(g); k += 1
xy, truth = np.array(pts), np.array(truth)
prof = np.array([[.9, .2, .9, .2], [.5, .8, .4, .3], [.1, .5, .6, .9], [.3, .3, .5, .5], [.7, .5, .2, .8]])      # 四個虛構的借車特徵
feat = prof[truth] + rng.normal(0, .13, (len(xy), 4))


def kmedoids(X, k):
    D = np.linalg.norm(X[:, None] - X[None], axis=2); best = None
    for _ in range(30):
        m = rng.choice(len(X), k, replace=False)
        for _ in range(50):
            lab = D[:, m].argmin(1); new = np.array([np.flatnonzero(lab == g)[D[np.ix_(lab == g, lab == g)].sum(1).argmin()] for g in range(k)])
            if (new == m).all(): break
            m = new
        c = D[np.arange(len(X)), m[lab]].sum()
        if best is None or c < best[0]: best = (c, lab, m)
    return best[1:]


lab, med = kmedoids(feat, 5)
order = np.argsort([np.median(truth[lab == g]) for g in range(5)]); lab, med = np.argsort(order)[lab], med[order]
names = ["通勤區", "校園區", "湖濱區", "住宅區", "市場區"]
reps = {g: (int(med[g]), n) for g, n in enumerate(["車站東門", "大學側門", "湖濱碼頭", "向陽公園", "舊城市場"])}
count = np.bincount(lab)
fig_clusters(str(FIG / "clusters.png"), xy, lab, reps, "東西向距離（公里）", "南北向距離（公里）", COLORS, names=names, land=[city], water=[lake])

# 兩週逐時借車量，三種方法
t = [datetime(2031, 5, 5) + timedelta(hours=h) for h in range(14 * 24)]
hr, day = np.arange(len(t)) % 24, np.arange(len(t)) // 24; wk = day % 7 >= 5
base = np.where(wk, 26 * np.exp(-((hr - 15) / 4.2) ** 2), 58 * np.exp(-((hr - 8) / 1.3) ** 2) + 50 * np.exp(-((hr - 18) / 1.7) ** 2)) + 5 * np.exp(-((hr - 13) / 5) ** 2)
obs = np.clip(base * (1 + .13 * np.sin(day * 1.7)) + rng.normal(0, 1.6, len(t)), 0, None); ev = 9 * 24 + 18; obs[ev - 1:ev + 2] += (14, 31, 12)
smooth = lambda v, k: np.convolve(np.pad(v, k // 2, mode="edge"), np.ones(k) / k, "valid")
preds = {"歷史平均": np.clip(smooth(base, 5) * .72, 0, None), "單一模型": np.clip(smooth(obs, 3) * .80 + rng.normal(0, 1.5, len(t)), 0, None), "分群模型": np.clip(obs * .94 + rng.normal(0, 2.4, len(t)), 0, None)}
preds["分群模型"][ev] = obs[ev] - 6.3
fig_compare(str(FIG / "compare.png"), t, obs, preds, "日期（月/日）", "每小時借車量（輛）", COLORS, event=ev, size=(7.1, 5.35), ymax=100)
HRS = round((obs >= 40).sum() / 2); PCT = round(100 * obs[~wk & np.isin(hr, (7, 8, 17, 18))].sum() / obs[~wk].sum())
peak = obs >= 40; mae = {k: float(np.abs(v - obs)[peak].mean()) for k, v in preds.items()}

# ---------- 簡報 ----------
FAKE = "虛構示範資料，非真實研究"
d = Deck(["資料與方法", "實驗結果", "結論"], COLORS, rail_title="研究報告", rail_foot="虛構示範\n題目與數據\n皆非真實")
s = d.cover("共享單車站點怎麼分組？\n依作息分群的借車量預測", "以「湖畔市」180 個站點為例", [("報告人：", "示範者"), ("單位：", "示範大學 示範研究所"), ("地點：", "示範大樓 101 室"), ("日期：", "2031 年 6 月 1 日")],
            "各位好，今天報告的題目是共享單車站點怎麼分組，也就是依作息分群來預測借車量。這是一份虛構的示範簡報，城市、站點和數字都是程式產生的。我會先講為什麼要做，再講資料與方法，最後看結果。", tag="虛構示範｜非真實研究")
d.toc(["站點分群、模型流程", "5 群整體誤差、單站案例", "主要結論與未來方向"], "報告分成三個部分。進入第一部分之前，我先用兩頁說明動機和整體流程。")

s = d.slide("研究動機：尖峰最需要預測，卻最難學", 0, f"先看為什麼要做。第一，尖峰集中：平日早晚各兩小時，就占了一天約 {PCT}% 的借車量，調度來不及就會沒車可借。第二，尖峰樣本少，一週 168 小時裡，每小時 40 輛以上的只有大約 {HRS} 小時，模型看過的例子不夠。第三，每種站點的作息不一樣，同一組參數很難適用全部站點。所以核心問題是：站點差異大、尖峰又少，要怎麼把尖峰估準？")
cw = (W - .6) / 3
for i, (h, big, small, why) in enumerate([("尖峰很集中", f"約 {PCT}%", "平日借車量落在早晚各 2 小時", "調度需要以小時為單位的預測"), ("尖峰樣本很少", f"約 {HRS} 小時", "一週 168 小時中，借車量 ≥ 40 輛的時數", "全市共用一個模型，學不好尖峰"), ("站點作息不同", "5 種型態", "通勤、校園、湖濱、住宅、市場", "同一組參數難以適用所有站點")]):
    x = X0 + i * (cw + .3); card(s, x, 1.1, cw, 3.3, h, num=i + 1)
    text(s, x + .22, 2.0, cw - .4, .6, [big], 26, "deep", True, anchor="m"); text(s, x + .22, 2.65, cw - .4, .7, [small], 14); text(s, x + .22, 3.6, cw - .4, .6, [why], 15, "deep", True)
put(box(s, X0, 4.8, W, 1.1, "white", "brand", 1.25, round_=.1, name="核心問題"), [[("核心問題　", dict(bold=True)), ("站點差異大、尖峰很少，如何把尖峰估準？", dict(bold=True, size=20, mark=True))]], 16, "deep", anchor="m", pad=.3)
caption(s, X0, 6.05, W, FAKE)

s = d.slide("整體流程：先分群，再讓每一群有自己的模型", 0, "流程由上往下看。站點的借車紀錄先整理成作息特徵，再分成 5 群。接著檢查這一群的資料夠不夠訓練：夠的話，就用這一群自己的模型；不夠的話，先沿用全市的共用模型。最後兩邊合起來，輸出下一小時的借車量。灰底粗框是這次新加入的步驟，其他沿用原本的做法。")
flow(s, {"a": (2.3, 1.2, 3.2, .85, "站點逐時借車紀錄", "180 站、兩年", "box"), "b": (2.3, 2.6, 3.2, .85, "作息特徵分群", "K-Medoids，K = 5", "new"), "c": (2.1, 4.0, 3.6, 1.45, "資料足夠？", "每群至少 90 天", "if"),
         "d": (7.0, 4.3, 3.0, .85, "分群模型", "每群各自訓練", "new"), "e": (2.3, 6.05, 3.2, .75, "全市共用模型", "", "box"), "f": (10.75, 4.3, 2.1, .85, "下 1 小時借車量", "單位：輛", "box")},
     [("a", "b", ""), ("b", "c", ""), ("c", "d", "是"), ("c", "e", "否"), ("d", "f", ""), ("e", "f", "", [(11.8, 6.42)])])
card(s, 7.0, 1.2, 5.85, 1.9, "怎麼看這張圖", ["• 上下是資料流，左右是判斷", "• 菱形只放是非題", "• 灰底粗框是這次新增的步驟"])

d.chapter(1, "站點怎麼分群、模型怎麼訓練", "第一部分先看資料與方法。")
s = d.slide("分群：180 個站點依作息分成 5 群", 1, f"這張圖的橫軸是東西向距離，縱軸是南北向距離，單位都是公里，中間白色那塊是湖。每個點是一個站，顏色和形狀代表分到哪一群，粗框的大符號是每一群的代表站。分群只用借車作息，沒有用座標，但同一群的站點在地圖上還是聚在一起。【記得講】湖濱區假日比平日多，跟其他四群相反，所以特別標出來。（若被問到 K 為什麼是 5：這是示範資料，實際報告要放選 K 的依據。）")
hgt = picture(s, str(FIG / "clusters.png"), X0, 1.0, 6.3, "湖畔市 180 個站點的分群散布圖，5 群各有不同顏色與形狀，粗框為代表站", "湖畔市站點 K-Medoids 分群與代表站（虛構）")
rows = [["群", "代表站", "站數", "尖峰時段"]] + [[names[g], reps[g][1], str(count[g]), p] for g, p in enumerate(["平日 8、18 時", "平日 12、17 時", "假日 15 時", "平日 19 時", "每日 7 時"])]
table(s, 8.65, 1.15, 4.29, rows, [1.05, 1.25, .7, 1.75], .52, 13, mark={(3, 0), (3, 3)})
card(s, 8.65, 4.7, 4.29, 1.6, "代表站怎麼選", ["• 選作息最接近整群的那一站", "• 只代表作息型態，不代表整群都一樣"])
caption(s, X0, 6.95, W, FAKE)

s = d.slide("R1｜調度來不及補車，所以優先降低低估", 1, "第一題問的是為什麼特別在意低估。因為兩種錯的後果不一樣：低估的時候，站上沒車，使用者當下就走了，沒有補救機會；高估的時候，只是多放幾輛車，下一班調度就能移走。所以訓練時，尖峰的誤差權重比較大。（若被問到高估會不會浪費人力：會，所以另外設了上限，高估超過 15 輛的次數不能比原本多。）", kicker="Q1｜為什麼特別重視尖峰低估？")
text(s, X0, 1.05, W, .45, [[("兩種錯的後果不一樣：", {}), ("低估的當下就流失使用者，後面補不回來", dict(mark=True))]], 20, "ink", True)
table(s, X0, 1.7, W, [["", "站上的狀況", "能不能補救", "對使用者的影響"], ["低估", "車不夠", "不能，下一班調度才到", "當下借不到車"], ["高估", "車太多", "可以，下一班移走", "幾乎沒有影響"]], [1, 2, 2.6, 2.4], .62, 16, best_row=1)
card(s, X0, 4.0, 5.3, 1.8, "做法", ["• 尖峰（≥ 40 輛）的誤差加重計算", "• 平常時段維持原本的權重"], size=16)
card(s, X0 + 5.62, 4.0, 5.3, 1.8, "依據", ["• 文獻：放引用的作者、年份與一句話重點", "• 消融實驗：放頁碼，讓聽眾能翻到"], tone="accent", frame=True, size=16)
caption(s, X0, 6.0, W, FAKE)

d.chapter(2, "先看 5 群整體，再看單站案例", "第二部分看結果。先看 5 群的整體誤差和總表，再用一個站的兩週資料說明差在哪裡。")
single, ours = [13.8, 12.1, 9.6, 11.4, 10.2], [8.9, 8.4, 7.9, 8.1, 6.6]; drop = [(b - a) / a * 100 for a, b in zip(single, ours)]
s = d.slide("分群模型讓 5 群的尖峰誤差全部下降", 2, "橫軸是 5 個群，縱軸是尖峰時段的平均絕對誤差，單位是輛，越低越好。左邊是單一模型，右邊是分群模型。5 群都下降，通勤區降最多，從 13.8 降到 8.9。湖濱區降最少，因為假日受天氣影響大，兩種模型都比較難估。")
bars(s, X0, 1.05, 7.3, 5.5, names, [("單一模型", single), ("分群模型", ours)], "站點分群", "尖峰 MAE（輛）", "0.0", 16)
stat(s, 9.65, 1.25, 3.29, 1.5, f"{np.mean(single):.1f} → {np.mean(ours):.1f} 輛", "5 群平均尖峰 MAE", "accent", 24); stat(s, 9.65, 2.95, 3.29, 1.5, f"−{abs(drop[0]):.0f}%", "通勤區降幅，5 群中最多"); stat(s, 9.65, 4.65, 3.29, 1.5, f"−{abs(drop[2]):.0f}%", "湖濱區降幅，5 群中最少")
caption(s, X0, 6.75, W, "尖峰：觀測借車量 ≥ 40 輛的時段。" + FAKE)

s = d.slide("5 群總表：尖峰誤差降 18%–36%", 2, "這頁把 5 群放在一起，只看粗體的降幅這欄就好，5 群都下降。右邊的命中率是尖峰時段有報出尖峰的比例。湖濱區最低，只有 0.61，這也是後面要改進的地方。（若被問到誤報：示範資料沒有計算，實際報告要準備好數字。）")
table(s, X0, 1.15, W, [["群", "單一模型\n尖峰 MAE（輛）".replace("\n", " "), "分群模型 尖峰 MAE（輛）", "降幅", "尖峰命中率"]] + [[n, f"{a:.1f}", f"{b:.1f}", f"−{abs(c):.0f}%", h] for n, a, b, c, h in zip(names, single, ours, drop, ["0.86", "0.82", "0.61", "0.79", "0.84"])], [1.3, 2.3, 2.3, 1.2, 1.4], .62, 16, best_col=3)
card(s, X0, 5.2, W, 1.3, "怎麼看命中率", ["• 尖峰時段中，模型也報出 ≥ 40 輛的比例。湖濱區假日受天氣影響大，命中率最低"], size=15); caption(s, X0, 6.7, W, FAKE)

d.section(2, "單站案例", "車站東門兩週的預測與實際觀測", "整體看完，接著看一個站的例子。")
s = d.slide("案例｜車站東門：分群模型最接近尖峰", 2, f"三格是同一個站、同樣兩週。橫軸是日期，縱軸是每小時借車量，三格的縱軸範圍一樣。粗線是實際觀測，細線是模型預測。三角形標的是 5 月 14 日 18 時，當時附近有活動，觀測到 {obs[ev]:.0f} 輛。右邊把這個時間點拉出來比：歷史平均只估 {preds['歷史平均'][ev]:.0f} 輛，單一模型 {preds['單一模型'][ev]:.0f} 輛，分群模型 {preds['分群模型'][ev]:.0f} 輛，最接近觀測，但還是低估一點。")
picture(s, str(FIG / "compare.png"), X0, 1.05, 7.3, "車站東門兩週逐時借車量，三種方法的預測與實際觀測上下並列", "車站東門逐時借車量，2031 年 5 月 5 日至 18 日（虛構）")
text(s, 9.6, 1.2, 3.34, .7, [[("▼", dict(color="accent")), (" 5/14 18 時", {})], "每小時借車量（輛）"], 15, "ink", True)
hbars(s, 9.6, 2.1, 3.34, [("實際觀測", obs[ev])] + [(k, v[ev]) for k, v in preds.items()], label_w=1.05, colors=[d.pal["obs"]] + ["accent"] * 3, thin=(1, 2, 3), fmt="{:.0f}")
card(s, 9.6, 4.6, 3.34, 1.75, "這頁要看什麼", ["• 平常時段三種都不差", "• 差別在尖峰"])

d.chapter(3, "兩項主要結論與兩個未來方向", "最後是結論。")
s = d.slide("結論與未來方向", 3, "結論有兩點。第一，依作息分群可以把站點分成 5 種型態。第二，每群用自己的模型，尖峰誤差降低 18% 到 36%。未來有兩個方向：湖濱區要加入天氣資料；另外新設站還沒有歷史紀錄，要研究怎麼先分到合適的群。")
hw = (W - .32) / 2
text(s, X0, 1.05, hw, .4, ["主要結論"], 18, "ink", True); text(s, X0 + hw + .32, 1.05, hw, .4, ["未來方向"], 18, "ink", True)
for i, (h, b) in enumerate([("作息可以分出 5 種站點", ["• 180 站分成 5 群", "• 只用借車作息，不用座標"]), ("分群模型降低尖峰誤差", ["• 5 群尖峰 MAE 降 18%–36%", "• 每一群都用自己的模型"])]): card(s, X0, 1.6 + i * 2.05, hw, 1.75, h, b, num=i + 1, size=16)
for i, (h, b) in enumerate([("湖濱區加入天氣資料", ["• 改善假日尖峰的命中率"]), ("新設站點如何分群", ["• 沒有歷史紀錄時，先用周邊環境判斷"])]): card(s, X0 + hw + .32, 1.6 + i * 2.05, hw, 1.75, h, b, "plain", num=i + 1, size=16)
caption(s, X0, 5.6, W, FAKE)
d.end("感謝聆聽", "敬請指教（本簡報為虛構示範）", "以上是我的報告，謝謝大家，請多指教。")
out = d.save(str(HERE / "demo.pptx")); print(out, len(d.prs.slides), "頁", count, {k: round(v, 1) for k, v in mae.items()})
print("\n".join(audit(out)) or "自動檢查沒有發現問題")
