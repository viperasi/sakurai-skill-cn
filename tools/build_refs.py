# 把 notes/*.md 的要点按【分类】重排，写出到技能的 references/。
# 相同编号的重复保留先出现的；只有“干货较少”的视频（闲聊等）归到 misc。
import re, sys, pathlib

root = pathlib.Path(__file__).parent
out = pathlib.Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)

CATS = {
    "ゲーム性": ("gameplay", "游戏性（风险与回报·博弈·难度·奖励）"),
    "企画・ゲーム設計": ("planning", "企划·游戏设计（开场·教程·奖励·时间·独创性）"),
    "企画コンセプト": ("concepts", "企划概念（樱井各作品的课题与解决）"),
    "仕様": ("specs", "规格（命中停顿·跳跃·相机·崖边·切换·随机）"),
    "モーション": ("motion", "动作（待机·起手·攻击姿势·收招·夸张）"),
    "エフェクト": ("effects", "特效（命中标记·爆炸·画面震动·闪白）"),
    "グラフィック": ("graphics", "美术（光·尺度·判定的强调·把关）"),
    "UI": ("ui", "UI（菜单·文字·HUD·按键配置·跳过）"),
    "サウンド": ("sound", "声音（音效的优先级·起音·BGM·改编）"),
    "プログラム・テクニカル": ("tech", "程序·技术（参数·调试模式·管理）"),
    "チーム運営": ("team", "团队运营（决断·信息共享·调试体制·职位）"),
    "仕事の姿勢": ("mindset", "工作姿态（企划书·演示·贯彻概念）"),
    "広報": ("pr", "宣传（给看游戏画面·产品形象·试玩版·发布）"),
}
# 中文笔记也能直接分类（与上面的日文键并存）
CATS.update({
    "游戏性": CATS["ゲーム性"],
    "企划·游戏设计": CATS["企画・ゲーム設計"],
    "企划概念": CATS["企画コンセプト"],
    "规格": CATS["仕様"],
    "动作": CATS["モーション"],
    "特效": CATS["エフェクト"],
    "美术": CATS["グラフィック"],
    "程序·技术": CATS["プログラム・テクニカル"],
    "团队运营": CATS["チーム運営"],
    "工作姿态": CATS["仕事の姿勢"],
    "宣传": CATS["広報"],
})
MISC = ("misc", "闲聊·其他（含干货较少的内容）")

text = "\n".join(p.read_text(encoding="utf-8") for p in sorted((root / "notes").glob("*.md")))
blocks = re.split(r"(?m)^(?=## \d{3} )", text)
seen, groups = set(), {}
for b in blocks:
    m = re.match(r"## (\d{3}) (.*)", b)
    if not m:
        continue
    num, title = m.groups()
    if num in seen:
        continue
    seen.add(num)
    body = b.strip()
    body = re.sub(r"\n# .*$", "", body, flags=re.S)  # 下一个文件的话标题混进来时去掉
    cm = re.search(r"【(.+?)】", title)
    key = CATS.get(cm.group(1)) if cm else None
    first_line = body.split("\n", 1)[-1][:12]
    if key is None or "（干货较少）" in first_line or "（知見少なめ）" in first_line:
        key = MISC
    groups.setdefault(key, []).append((num, body))

for (slug, name), items in groups.items():
    items.sort()
    s = f"# {name}\n\n从「樱井政博的游戏制作」字幕整理出的要点。编号是视频的通号（从旧到新）。\n\n"
    s += "\n\n".join(b for _, b in items) + "\n"
    (out / f"{slug}.md").write_text(s, encoding="utf-8")
    print(slug, len(items))
print("合计", len(seen))
