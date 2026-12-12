# 把字幕（srv1）变成不带时间、不带换行的正文。为节省 token，一期视频＝一段。
import html, re, sys, pathlib

root = pathlib.Path(__file__).parent
titles = {}
for line in (root / "list.tsv").read_text(encoding="utf-8").splitlines():
    vid, title, dur = line.split("\t")
    titles[vid] = (title, dur)

out_dir = root / "text"
out_dir.mkdir(exist_ok=True)
order = [l.split("\t")[0] for l in (root / "list.tsv").read_text(encoding="utf-8").splitlines()]
order.reverse()  # 从旧到新

n = 0
for i, vid in enumerate(order):
    if "まとめ" in titles[vid][0] or "总结" in titles[vid][0]:
        continue
    n += 1  # 不管有没有字幕都固定编号（以后补上也不会错位）
    f = None
    for lang in ("ja-orig", "ja"):
        p = root / "raw" / f"{vid}.{lang}.srv1"
        if p.exists():
            f = p
            break
    if not f:
        print("无字幕", vid, titles[vid][0], file=sys.stderr)
        continue
    xml = f.read_text(encoding="utf-8")
    parts = [html.unescape(html.unescape(t)) for t in re.findall(r"<text[^>]*>(.*?)</text>", xml, re.S)]
    body = "".join(p.replace("\n", "").strip() for p in parts)
    body = re.sub(r"\[[^\]]*\]", "", body)  # [音乐] [掌声] 等
    body = re.sub(r"\s+", " ", body)
    (out_dir / f"{n:03d}_{vid}.txt").write_text(f"# {titles[vid][0]}\n{body}\n", encoding="utf-8")
print(n, "期")
