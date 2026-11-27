#!/usr/bin/env python3
"""史料置信度评分计算器。

用法: python score.py ratings.json   （或用 - 从标准输入读取）

输入 JSON（单条断言为一个对象，多条为数组）:
{
  "claim": "待评断言简述",
  "ratings": {"D1": 3, "D2": 4, "D3": 5, "D4": null, "D5": 2, "D6": 3, "D7": 1},
  "anachronism": false
}
分数 0-5（可用 0.5），null 表示未知。规则见 references/credibility-rubric.md。
"""
import json
import sys

WEIGHTS = {"D1": 15, "D2": 20, "D3": 10, "D4": 10, "D5": 15, "D6": 10, "D7": 20}
GRADES = [(85, "高度可信"), (70, "较可信"), (50, "存疑"), (30, "可疑"), (0, "不可信")]


def caps(r, anachronism):
    out = []
    if r["D7"] == 0:
        out.append((35, "无独立佐证且与可靠记载矛盾"))
    elif r["D7"] <= 1:
        out.append((60, "无独立佐证"))
    if r["D2"] <= 1:
        out.append((50, "传闻或无来源"))
    if r["D5"] <= 1 and r["D6"] <= 1:
        out.append((40, "来历不明的孤立抄本"))
    if r["D1"] == 0:
        out.append((20, "有意捏造"))
    if anachronism:
        out.append((30, "内部时代错误"))
    return out


def compute(r, anachronism):
    raw = sum(WEIGHTS[k] * r[k] / 5 for k in WEIGHTS)
    c = caps(r, anachronism)
    return round(float(min([raw] + [v for v, _ in c])), 1), c


def grade(score):
    return next(name for threshold, name in GRADES if score >= threshold)


def score_one(item):
    ratings = item["ratings"]
    missing = set(WEIGHTS) - set(ratings)
    if missing:
        raise ValueError(f"缺少维度: {', '.join(sorted(missing))}（未知请填 null）")
    an = bool(item.get("anachronism", False))
    fill = lambda x: {k: (x if v is None else float(v)) for k, v in ratings.items()}
    point, c = compute(fill(2.5), an)
    low, _ = compute(fill(0.0), an)
    high, _ = compute(fill(5.0), an)
    lines = [f"断言: {item.get('claim', '')}",
             f"  得分: {point}  区间: {low}-{high}  等级: {grade(point)}"]
    unknown = [k for k, v in ratings.items() if v is None]
    if unknown:
        lines.append(f"  未知维度: {', '.join(unknown)}")
    if c:
        lines.append(f"  触发封顶: {'；'.join(reason for _, reason in c)}")
    return "\n".join(lines)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "-":
        text = sys.stdin.buffer.read().decode("utf-8-sig")
    else:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            text = f.read()
    data = json.loads(text)
    sys.stdout.reconfigure(encoding="utf-8")
    print("\n\n".join(score_one(i) for i in (data if isinstance(data, list) else [data])))


if __name__ == "__main__":
    main()
