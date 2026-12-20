#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Film Stock Encyclopedia — offline query CLI for AI assistants (stdlib only).

Examples:
  python3 scripts/filmstock.py search "富士 100 彩色负片"
  python3 scripts/filmstock.py show "Portra 400" --format 135
  python3 scripts/filmstock.py show --id 135-91 --view full
  python3 scripts/filmstock.py compare "Portra 400" "Ultramax 400" --format 135
  python3 scripts/filmstock.py recommend --for "阴天人像" --format 135 --type 彩色负片 --limit 5
  python3 scripts/filmstock.py guide "倒易律"
  python3 scripts/filmstock.py refs R03 R44
  python3 scripts/filmstock.py stats
"""
import argparse, gzip, json, random, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass

FILMS = None
GUIDES = None
REFS = None


def load_films():
    global FILMS
    if FILMS is None:
        films = []
        with gzip.open(DATA / "films.jsonl.gz", "rt", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    films.append(json.loads(line))
        FILMS = films
    return FILMS


def load_guides():
    global GUIDES
    if GUIDES is None:
        GUIDES = json.loads((DATA / "guides.json").read_text(encoding="utf-8"))
    return GUIDES


def load_refs():
    global REFS
    if REFS is None:
        REFS = json.loads((DATA / "refs.json").read_text(encoding="utf-8"))
    return REFS


def norm(s):
    s = unicodedata.normalize("NFKC", str(s or "")).lower()
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", s)


SYN_RULES = [
    (r"柯达", " kodak "),
    (r"富士", " fujifilm "),
    (r"伊尔福|依尔福|艾尔福", " ilford "),
    (r"乐凯", " lucky "),
    (r"爱克发", " agfa "),
    (r"福马", " foma "),
    (r"柯尼卡", " konica "),
    (r"彩负", " 彩色负片 "),
    (r"正片", " 反转片 "),
    (r"业务用", " 业务卷 "),
    (r"\bfuji\b(?!film)", " fujifilm "),
    (r"\btrix\b", " tri-x "),
    (r"\btmax\b", " t-max "),
    (r"\bpro400h\b", " pro 400h "),
    # English natural-language scene / type words → Chinese data vocabulary.
    (r"\bblack[\s-]+and[\s-]+white\b|\bb\s*&\s*w\b|\bmonochrome\b", " 黑白 "),
    (r"\bcolou?r[\s-]+negative\b", " 彩色负片 "),
    (r"\bslide\s+film\b|\btransparency\b|\breversal\s+film\b|\bslide\b", " 反转片 "),
    (r"\bportrait(?:s)?\b", " 人像 "),
    (r"\bovercast\b|\bcloudy\b", " 阴天 "),
    (r"\bnight(?:time)?\b|\blow[\s-]+light\b", " 夜景 "),
    (r"\blandscape(?:s)?\b|\bscenery\b", " 风光 "),
    (r"\bstreet(?:\s+photography)?\b", " 扫街 "),
    (r"\bindoor(?:s)?\b", " 室内 "),
    (r"\bsunset\b|\bdusk\b", " 日落 "),
    (r"\bcheap\b|\bbudget\b|\baffordable\b", " 便宜 "),
    (r"\bstudent(?:s)?\b", " 学生 "),
    (r"\btravel\b|\btrip\b", " 旅行 "),
    (r"黄昏|傍晚", " 日落 "),
]
SYN_RE = [(re.compile(p, re.I), r) for p, r in SYN_RULES]

STOP = set("""推荐 选择 哪款 哪个 什么 怎么 怎么样 如何 适合 用于 拍摄 拍 胶卷 胶片 的 和 与 还是 对比 比较 区别 我想 想买 买 用 哪 有 吗 呢 啊 款 一个 一些 可以 能 请 帮我 查 一下 介绍 讲 讲讲 说说 一点 关于 这款 那款 这个 那个 我 你 他 它 是 不 在 里 中 推荐一下
the a an for of to film stock recommend best vs compare which is what how and or with in on about please tell me show photography photo photos picture pictures shoot shooting cheap budget""".split())


def syn_text(s):
    s = unicodedata.normalize("NFKC", str(s or "")).lower()
    for rx, repl in SYN_RE:
        s = rx.sub(repl, s)
    return s


CJK_TERMS = sorted([
    "彩色反转片", "黑白反转片", "彩色负片", "黑白负片", "电影卷", "反转片", "负片",
    "阴天", "人像", "夜景", "弱光", "低光", "风光", "扫街", "街拍", "旅行", "日常",
    "晴天", "室内", "日落", "逆光", "商业", "学生", "便宜", "性价比", "纪实", "婚礼",
    "写真", "建筑", "食物", "微距", "闪光灯", "户外", "雨天", "雪景", "高反差", "低反差",
    "黑白", "自冲", "显影", "定影", "冲洗", "扫描", "推拉", "迫冲", "测光", "曝光",
    "倒易律", "长曝光", "装卷", "皮腔", "补偿", "安检", "术语", "指南", "入门",
    "专业", "颗粒", "宽容度", "反差", "色调", "肤色", "锐度", "业务卷", "颜色",
], key=len, reverse=True)


def split_cjk_terms(t):
    """Longest-match split of a concatenated Chinese query into known terms.

    Chinese has no spaces; queries such as "阴天人像" or "拍人像用什么" need to
    yield "阴天" + "人像" rather than arbitrary bigrams (which would create
    accidental matches like "天人" across "晴天" + "人像").
    """
    found = []
    i = 0
    while i < len(t):
        hit = None
        for w in CJK_TERMS:
            if t.startswith(w, i):
                hit = w
                break
        if hit:
            if hit not in STOP:
                found.append(hit)
            i += len(hit)
        else:
            i += 1
    return found


def tokenize(s):
    s = syn_text(s)
    toks = re.findall(r"[a-z0-9]+|[\u4e00-\u9fff]+", s)
    out = []
    for t in toks:
        if t in STOP:
            continue
        if len(t) == 1 and re.match(r"[\u4e00-\u9fff]", t) and t not in ("卷",):
            # keep single-char technical words barely useful; drop pure particles
            if t in "的了吗呢啊和与是我你他它在有为用拍":
                continue
        if re.fullmatch(r"[\u4e00-\u9fff]{3,}", t):
            terms = split_cjk_terms(t)
            out.extend(terms if terms else [t])
        else:
            out.append(t)
    # unique preserving order
    seen = set(); res = []
    for t in out:
        if t not in seen:
            seen.add(t); res.append(t)
    return res


def film_blob(f, keys):
    return norm(" ".join(str(f.get(k) or "") for k in keys))


NAME_KEYS = ("name_zh", "name_en", "short_name", "aliases")
for_ = None


def prepare(f):
    if "_search" in f:
        return f["_search"]
    names = [norm(f.get("name_zh")), norm(f.get("name_en")), norm(f.get("short_name"))]
    names += [norm(a) for a in f.get("aliases", [])]
    names = [x for x in names if x]
    s = {
        "names": names,
        "name_all": " ".join(names),
        "brand": norm(f.get("brand")),
        "type": norm(f.get("type")),
        "process": norm(f.get("process") + " " + f.get("process_bucket", "")),
        "scene": norm(" ".join(str(f.get(k) or "") for k in ("tagline", "best_for"))),
        "avoid": norm(f.get("avoid")),
        "tag": norm(" ".join(str(f.get(k) or "") for k in ("tagline", "best_for", "tone", "skin_tone", "grain", "contrast", "latitude", "sharpness", "reciprocity"))),
        "summary": norm(" ".join(str(f.get(k) or "") for k in ("summary", "characteristics", "background", "exposure", "metering", "push_pull", "alternatives", "related", "faq"))),
        "all": film_blob(f, ("brand", "name_zh", "name_en", "aliases", "type", "process", "iso", "ei", "year", "launch", "status", "origin", "formats", "formats_original", "format_spec", "tagline", "summary", "best_for", "avoid", "tone", "skin_tone", "grain", "contrast", "latitude", "sharpness", "reciprocity", "push_pull", "alternatives", "related", "official_positioning", "format_notes")),
    }
    f["_search"] = s
    return s


BRAND_KEYS = None


def known_brands():
    global BRAND_KEYS
    if BRAND_KEYS is None:
        BRAND_KEYS = sorted({prepare(f)["brand"] for f in load_films() if prepare(f)["brand"]}, key=len, reverse=True)
    return BRAND_KEYS


def query_constraints(query):
    """Soft constraints implied by a natural-language query (format / type)."""
    raw = unicodedata.normalize("NFKC", str(query or "")).lower()
    fmt = None
    if re.search(r"(?<![0-9])120(?![0-9])", raw) or "中画幅" in raw or "medium format" in raw:
        fmt = "120"
    elif re.search(r"(?<![0-9])135(?![0-9])", raw) or "35mm" in raw or "全画幅" in raw:
        fmt = "135"
    elif "大画幅" in raw or "页片" in raw or re.search(r"(?<![0-9a-z])(4x5|4×5|5x7|5×7|8x10|8×10)(?![0-9a-z])", raw) or "large format" in raw or "sheet film" in raw:
        fmt = "LF"
    typ = None
    if "黑白" in raw or "black and white" in raw or re.search(r"\bb\s*&\s*w\b", raw):
        typ = "黑白"
        if "反转" in raw:
            typ = "黑白反转"
    elif "彩色负片" in raw or "彩负" in raw or "color negative" in raw:
        typ = "彩色负片"
    elif "彩色反转片" in raw or "彩色反转" in raw or "chrome" in raw or "e-6" in raw or "e6" in raw:
        typ = "彩色反转片"
    elif "反转片" in raw or "反转" in raw or "正片" in raw:
        typ = "反转片"
    elif "电影卷" in raw or "cinema" in raw or "motion picture" in raw:
        typ = "电影卷"
    return fmt, typ


def score_film(f, query):
    if not query or not query.strip():
        return 1.0
    s = prepare(f)
    syn = syn_text(query)
    qfull = norm(syn)
    imp_fmt, imp_type = query_constraints(query)
    if imp_fmt and f.get("volume") != imp_fmt:
        return 0.0
    if imp_type and imp_type not in (f.get("type") or ""):
        return 0.0
    # If the query names a brand, constrain to that brand (prevents alias noise).
    mentioned = [b for b in known_brands() if len(b) >= 4 and b in qfull]
    if mentioned and not any((b in s["brand"] or s["brand"] in b) for b in mentioned):
        return 0.0
    toks = tokenize(query)
    score = 0.0
    if qfull:
        for n in s["names"]:
            if n == qfull:
                score += 140
            elif len(qfull) >= 2 and qfull in n:
                score += 86
            elif len(n) >= 3 and not n.isdigit() and n in qfull:
                score += 45
        if qfull in s["brand"]:
            score += 20
        if qfull in s["type"] or qfull in s["process"]:
            score += 14
    matched = 0
    for t in toks:
        tn = norm(t)
        if not tn:
            continue
        hit = 0.0
        if tn in s["name_all"]:
            hit = max(hit, 22 if len(tn) >= 3 else 12)
        if tn in s["brand"]:
            hit = max(hit, 14)
        if tn in s["type"] or tn in s["process"]:
            hit = max(hit, 10)
        if tn in s["scene"]:
            hit = max(hit, 14)
        if tn in s["tag"]:
            hit = max(hit, 8)
        if tn in s["summary"]:
            hit = max(hit, 4)
        if hit:
            matched += 1
            score += hit
        elif tn in s["avoid"]:
            # A film that warns "avoid overcast days" must not rank higher for
            # an overcast-scene query merely because the warning contains "阴天".
            score -= 10
        elif tn in s["all"]:
            matched += 1
            score += 1
    # Brand + ISO shorthand (e.g. “富士100”, “Fuji 100 彩色”) should surface the namesake color-negative stocks first.
    if imp_type is None and mentioned:
        nums = [t for t in toks if t.isdigit()]
        raw_q = unicodedata.normalize("NFKC", str(query or "")).lower()
        is_bw = any(x in raw_q for x in ("黑白", "black and white", "b&w"))
        if nums and not is_bw and "彩色负片" in (f.get("type") or ""):
            short_n = norm(f.get("short_name"))
            name_n = norm(f.get("name_en"))
            if any(num in short_n or num in name_n for num in nums):
                score += 28
    if toks and matched == len(toks):
        score += 18
    elif toks and matched == 0:
        return 0.0
    return score


def parse_format(fmt):
    if not fmt:
        return None
    x = unicodedata.normalize("NFKC", str(fmt)).lower().strip()
    if x in ("135", "35mm", "35", "135mm", "全画幅", "135全画幅"):
        return "135"
    if x in ("120", "中画幅", "120中画幅", "medium format", "medium"):
        return "120"
    if x in ("lf", "large", "large format", "large-format", "大画幅", "大画幅页片", "页片", "sheet", "sheet film",
             "4x5", "4×5", "5x7", "5×7", "8x10", "8×10"):
        return "LF"
    return "TOKEN:" + x


def match_format(f, fmt):
    m = parse_format(fmt)
    if not m:
        return True
    if m.startswith("TOKEN:"):
        tok = m[6:]
        blob = " ".join(str(f.get(k) or "") for k in ("formats", "formats_original", "format_spec")).lower()
        return tok in blob
    return f.get("volume") == m


def parse_iso_num(v):
    try:
        return float(v)
    except Exception:
        m = re.search(r"\d+", str(v))
        return float(m.group(0)) if m else None


def pass_filters(f, a):
    if not match_format(f, getattr(a, "fmt", None)):
        return False
    brand = getattr(a, "brand", None)
    if brand:
        b = syn_text(brand).strip()
        cb = norm(f.get("brand"))
        if norm(b) not in cb and cb not in norm(b):
            return False
    typ = getattr(a, "type", None)
    if typ:
        tq = norm(syn_text(typ))
        if tq not in norm(f.get("type")):
            return False
    proc = getattr(a, "process", None)
    if proc:
        pq = norm(syn_text(proc))
        pblob = norm(f.get("process") + " " + f.get("process_bucket", ""))
        if pq not in pblob:
            return False
    st = getattr(a, "status", None)
    if st:
        if norm(st) not in norm(f.get("status")):
            return False
    if getattr(a, "in_production", False) and not f.get("in_production"):
        return False
    iso = getattr(a, "iso", None)
    if iso is not None:
        v = parse_iso_num(iso)
        if v is not None:
            lo, hi = f.get("iso_min"), f.get("iso_max")
            if lo is None and hi is None:
                if norm(iso) not in norm(f.get("iso")):
                    return False
            else:
                lo = lo if lo is not None else hi
                hi = hi if hi is not None else lo
                if not (float(lo) <= v <= float(hi)):
                    return False
    imin = getattr(a, "iso_min", None)
    imax = getattr(a, "iso_max", None)
    if imin is not None or imax is not None:
        lo, hi = f.get("iso_min"), f.get("iso_max")
        if lo is None and hi is None:
            return False
        lo = float(lo if lo is not None else hi)
        hi = float(hi if hi is not None else lo)
        if imin is not None and hi < float(imin):
            return False
        if imax is not None and lo > float(imax):
            return False
    ms = getattr(a, "min_score", None)
    if ms is not None:
        sc = f.get("score")
        if not isinstance(sc, (int, float)) or float(sc) < float(ms):
            return False
    return True


def search_films(query, a=None, limit=None):
    films = load_films()
    res = []
    for f in films:
        if a is not None and not pass_filters(f, a):
            continue
        sc = score_film(f, query or "")
        if query and query.strip() and sc <= 0:
            continue
        res.append((sc, f))
    if query and query.strip():
        res.sort(key=lambda x: (-x[0], -(float(x[1].get("score") or 0)), x[1]["volume"], x[1]["no"]))
    else:
        res.sort(key=lambda x: (-(float(x[1].get("score") or 0)), x[1]["volume"], x[1]["no"]))
    if limit:
        res = res[:limit]
    return res


def fmt_score(f):
    s = f.get("score")
    return f"{float(s):.2f}" if isinstance(s, (int, float)) else "—"


def fmt_ev(f):
    lo, hi = f.get("latitude_ev_min"), f.get("latitude_ev_max")
    if lo is None and hi is None:
        return "—"
    return f"{lo if lo is not None else '—'} ~ +{hi if hi is not None else '—'} EV".replace("~ +-", "~ ")


def fmt_scores(f):
    vals = [f.get("score_grain"), f.get("score_sharpness"), f.get("score_latitude"), f.get("score_contrast"), f.get("score_color"), f.get("score_push")]
    labels = ["颗粒", "锐度", "宽容度", "反差", "色彩", "推拉"]
    return " / ".join(f"{l} {v if v is not None else '—'}" for l, v in zip(labels, vals))


def resolve_by_id(uid):
    uid = str(uid).strip().upper()
    m = re.match(r"^(135|120|LF)[-_:# ]?(\d+)$", uid)
    if not m:
        return None
    vol, no = m.group(1), int(m.group(2))
    for f in load_films():
        if f["volume"] == vol and int(f["no"]) == no:
            return f
    return None


def resolve_film(query=None, fmt=None, uid=None):
    """Return (film, alternatives). Raises LookupError if nothing matches."""
    if uid:
        f = resolve_by_id(uid)
        if f:
            return f, []
        raise LookupError(f"找不到 ID：{uid}")
    if not query:
        raise LookupError("缺少胶卷名或 ID")
    q = str(query).strip()
    m = re.match(r"^(135|120|LF)[-_:# ]?(\d+)$", q, re.I)
    if m:
        f = resolve_by_id(q)
        if f:
            return f, []
    class A: pass
    a = A(); a.fmt = fmt; a.brand = None; a.type = None; a.process = None; a.status = None
    a.in_production = False; a.iso = None; a.iso_min = None; a.iso_max = None; a.min_score = None
    res = search_films(q, a, limit=None)
    if not res:
        raise LookupError(f"没有找到与「{query}」匹配的胶卷")
    top_sc, top = res[0]
    alts = []
    for sc, f in res[1:6]:
        if sc >= max(1.0, top_sc * 0.72):
            alts.append(f)
    return top, alts


def cmd_search(a):
    q = " ".join(a.query or "").strip()
    capped = a.limit or 8
    all_res = search_films(q, a, limit=None)
    total = len(all_res)
    res = all_res[:capped]
    if a.json:
        print(json.dumps([{"score": round(sc, 2), "film": strip_private(f)} for sc, f in res], ensure_ascii=False, indent=2))
        return
    if not res:
        print("没有找到匹配的胶卷。可以放宽品牌/ISO/类型筛选，或先运行 `stats` 查看收录规模。")
        return
    shown = f"，显示前 {len(res)} 款" if total > len(res) else ""
    print(f"共 {total} 个匹配" + shown + (f"（查询：{q}）" if q else "") + "：\n")
    for i, (sc, f) in enumerate(res, 1):
        print(f"{i}. **{f.get('name_zh')}**（{f.get('name_en')}） · `{f['uid']}`")
        print(f"   {f.get('brand')}｜{f.get('type')}｜{f.get('process')}｜ISO {f.get('iso')}｜{f.get('status')}｜综合分 {fmt_score(f)}/5")
        print(f"   {f.get('tagline')}")
    print("\n用 `show --id <ID>` 查看详情，或 `compare <名1> <名2>` 对比。")


def strip_private(f):
    return {k: v for k, v in f.items() if not k.startswith("_")}


def print_kv(label, val):
    val = str(val or "").strip()
    if val:
        print(f"- **{label}：** {val}")


def cmd_show(a):
    try:
        f, alts = resolve_film(a.query, a.fmt, a.id)
    except LookupError as e:
        print("错误：" + str(e)); return 2
    if a.json:
        print(json.dumps(strip_private(f), ensure_ascii=False, indent=2)); return 0
    print(f"# {f.get('name_zh')}（{f.get('name_en')}）")
    print(f"\n**ID:** `{f['uid']}` · {f.get('volume_name')} No.{f.get('no')} · [在线词条]({f.get('url')})\n")
    if alts:
        print("> 相近词条：" + "；".join(f"{x.get('name_zh')}（`{x['uid']}`）" for x in alts) + "。若用户指的不是这一款，可继续查询相近词条。\n")
    if a.view == "full":
        core = [
            ("品牌", f.get("brand")), ("类型", f.get("type")), ("冲洗工艺", f.get("process")),
            ("标称 ISO", f.get("iso")), ("推荐 EI", f.get("ei")), ("推出年份", f.get("year")),
            ("上市年月", f.get("launch")), ("状态", f.get("status")), ("产地", f.get("origin")),
            ("画幅（原表）", f.get("formats")), ("本册规格", f.get("format_spec")),
            ("颗粒", f.get("grain")), ("反差", f.get("contrast")), ("宽容度", f.get("latitude")),
            ("EV 范围", fmt_ev(f)), ("色调", f.get("tone")), ("肤色", f.get("skin_tone")),
            ("锐度", f.get("sharpness")), ("倒易律", f.get("reciprocity")),
            ("综合分", f"{fmt_score(f)}/5"), ("六维评分", fmt_scores(f)),
            ("置信度", f.get("confidence")), ("来源备注", f.get("source_note")),
        ]
        print("## 核心参数\n")
        for k, v in core:
            if v not in (None, "", "—"):
                print(f"- **{k}：** {v}")
        print()
        order = [
            ("tagline", "一句话定位"), ("summary", "简介"), ("background", "背景来历"),
            ("characteristics", "底片特性"), ("best_for", "适用场景"), ("avoid", "慎用场景"),
            ("exposure", "曝光"), ("metering", "测光"), ("scene_recipes", "实拍场景配方"),
            ("push_pull", "推拉"), ("filters", "滤镜与补光"), ("flash", "闪光灯与人工光"),
            ("lens_body", "镜头与机身搭配"), ("workflow", "拍摄流程清单"), ("processing", "冲洗与扫描"),
            ("post", "后期与胶片模拟"), ("troubleshooting", "常见故障与补救"), ("pitfalls", "避坑"),
            ("faq", "FAQ"), ("alternatives", "平替与对比"), ("buying", "版本与购买"),
            ("timeline", "上市与版本沿革"), ("market", "销量与市场表现"), ("reviews", "口碑与测评摘录"),
            ("field_notes", "实拍笔记原文摘录"), ("community_qa", "社区问答实录"),
            ("reciprocity_detail", "长曝光与倒易律"), ("lifecycle", "胶卷生命全流程"),
            ("official_positioning", "官方定位"), ("official_statement", "官方自述"),
            ("brand_positioning", "品牌级官方定位"), ("product_line_position", "官方产品线中的位置"),
            ("official_url", "官方页面"), ("format_notes", "画幅专属实操"), ("related", "相关胶卷"),
        ]
        for key, label in order:
            val = str(f.get(key) or "").strip()
            if not val:
                continue
            if key == "tagline":
                print(f"> **{val}**\n")
            else:
                print(f"## {label}\n\n{val}\n")
        if f.get("refs"):
            print(f"## 参考文献编号\n\n{f.get('refs')}\n")
        return 0

    # brief / voice default
    print(f"**一句话定位：** {f.get('tagline') or '—'}\n")
    print(f"- **核心参数：** {f.get('brand')}｜{f.get('type')}｜{f.get('process')}｜ISO {f.get('iso')}｜推荐 EI {f.get('ei') or '—'}｜{f.get('status')}｜推出 {f.get('year') or '—'}｜产地 {f.get('origin') or '—'}")
    print(f"- **画幅/规格：** {f.get('format_spec') or f.get('formats') or '—'}")
    print(f"- **综合分：** {fmt_score(f)}/5（{fmt_scores(f)}；宽容度 {fmt_ev(f)}）")
    print(f"- **特点：** 颗粒：{f.get('grain') or '—'}；反差：{f.get('contrast') or '—'}；色调：{f.get('tone') or '—'}；肤色：{f.get('skin_tone') or '—'}；锐度：{f.get('sharpness') or '—'}；倒易律：{f.get('reciprocity') or '—'}")
    print(f"- **简介：** {f.get('summary') or '—'}")
    print_kv("适合场景", f.get("best_for"))
    print_kv("慎用场景", f.get("avoid"))
    print_kv("曝光", f.get("exposure"))
    print_kv("测光", f.get("metering"))
    print_kv("推拉", f.get("push_pull"))
    print_kv("滤镜与补光", f.get("filters"))
    print_kv("冲洗与扫描", f.get("processing"))
    print_kv("避坑", f.get("pitfalls"))
    print_kv("平替与对比", f.get("alternatives"))
    print_kv("官方定位", f.get("official_positioning"))
    print(f"- **置信度：** {f.get('confidence') or '—'}（A=官方可核对；B=多来源交叉；C=社区/百科信息）")
    print(f"- **在线词条：** {f.get('url')}")
    return 0


def cmd_compare(a):
    if a.json:
        out = []
        for q in a.queries:
            try:
                f, alts = resolve_film(q, a.fmt, None)
                out.append({"query": q, "film": strip_private(f), "alternatives": [x["uid"] for x in alts]})
            except LookupError as e:
                out.append({"query": q, "error": str(e)})
        print(json.dumps(out, ensure_ascii=False, indent=2)); return 0
    films = []
    for q in a.queries:
        try:
            f, alts = resolve_film(q, a.fmt, None)
            films.append((q, f, alts))
        except LookupError as e:
            print(f"错误：{e}"); return 2
    print("# 胶卷对比\n")
    print("| 项目 | " + " | ".join(f.get("name_zh") for _, f, _ in films) + " |")
    print("| --- | " + " | ".join("---" for _ in films) + " |")
    def row(label, fn):
        vals = [fn(f) for _, f, _ in films]
        print(f"| **{label}** | " + " | ".join(str(v if v not in (None, "") else "—").replace("|", "\\|").replace("\n", " ") for v in vals) + " |")
    row("ID", lambda f: f"`{f['uid']}`")
    row("品牌 / 类型 / 工艺", lambda f: f"{f.get('brand')} / {f.get('type')} / {f.get('process')}")
    row("ISO / 推荐 EI", lambda f: f"{f.get('iso')} / {f.get('ei') or '—'}")
    row("状态 / 推出", lambda f: f"{f.get('status')} / {f.get('year') or '—'}")
    row("综合分", lambda f: f"{fmt_score(f)}/5")
    row("六维评分", lambda f: fmt_scores(f))
    row("宽容度 EV", lambda f: fmt_ev(f))
    row("颗粒 / 反差 / 锐度", lambda f: f"{f.get('grain')} / {f.get('contrast')} / {f.get('sharpness')}")
    row("色调 / 肤色", lambda f: f"{f.get('tone')} / {f.get('skin_tone')}")
    row("一句话定位", lambda f: f.get("tagline"))
    row("适合场景", lambda f: f.get("best_for"))
    row("慎用场景", lambda f: f.get("avoid"))
    row("推拉", lambda f: f.get("push_pull"))
    row("冲洗与扫描", lambda f: f.get("processing"))
    row("平替与对比", lambda f: f.get("alternatives"))
    row("官方定位", lambda f: f.get("official_positioning"))
    row("在线词条", lambda f: f.get("url"))
    for q, f, alts in films:
        if alts:
            print(f"\n> 「{q}」也可能指：" + "；".join(f"{x.get('name_zh')}（{x['uid']}）" for x in alts) + "。")
    return 0


def cmd_recommend(a):
    q = a.scene or ""
    res = search_films(q, a, limit=a.limit or 5)
    if a.json:
        print(json.dumps([{"score": round(sc, 2), "film": strip_private(f)} for sc, f in res], ensure_ascii=False, indent=2)); return 0
    if not res:
        print("没有符合条件的胶卷，请放宽筛选条件（如 --format / --type / --iso）。"); return 1
    print(f"# 推荐结果（{len(res)} 款）\n")
    for i, (sc, f) in enumerate(res, 1):
        print(f"**{i}. {f.get('name_zh')}**（{f.get('name_en')}） · `{f['uid']}` · {fmt_score(f)}/5")
        print(f"- {f.get('brand')}｜{f.get('type')}｜{f.get('process')}｜ISO {f.get('iso')}｜{f.get('status')}")
        print(f"- 一句话：{f.get('tagline')}")
        print(f"- 适合：{f.get('best_for') or '—'}")
        print(f"- 慎用：{f.get('avoid') or '—'}")
        print(f"- 色调：{f.get('tone') or '—'}｜颗粒：{f.get('grain') or '—'}｜宽容度：{f.get('latitude') or '—'}")
        print()
    print("如需某款的完整说明：`show --id <ID> --view full`；两款对比：`compare <名1> <名2>`。")
    return 0


def cmd_guide(a):
    q = " ".join(a.query or "").strip()
    chunks = load_guides()
    if not q:
        seen = set()
        items = []
        for c in chunks:
            key = (c["source"], c["title"])
            if key not in seen:
                seen.add(key)
                items.append({"source": c["source"], "title": c["title"]})
        if a.json:
            print(json.dumps(items, ensure_ascii=False, indent=2)); return 0
        print("# 通用指南章节\n")
        for it in items:
            print(f"- [{it['source']}] {it['title']}")
        return 0
    toks = tokenize(q)
    qf = norm(syn_text(q))
    scored = []
    for c in chunks:
        title_n = norm(c["title"])
        body_n = norm(c["text"])
        sc = 0.0
        if qf and qf in title_n:
            sc += 30
        if qf and qf in body_n:
            sc += 10
        for t in toks:
            tn = norm(t)
            if not tn:
                continue
            if tn in title_n:
                sc += 9
            if tn in body_n:
                sc += min(6, body_n.count(tn)) * 2
        if sc > 0:
            scored.append((sc, c))
    scored.sort(key=lambda x: -x[0])
    if not scored:
        print("没有检索到相关指南章节。可尝试更具体的关键词，如「测光」「倒易律」「C-41」「120 装卷」「皮腔补偿」。")
        return 0
    top = scored[: a.limit or 3]
    if a.json:
        print(json.dumps([dict(c, score=sc) for sc, c in top], ensure_ascii=False, indent=2)); return 0
    for i, (sc, c) in enumerate(top, 1):
        text = c["text"].strip()
        maxlen = a.chars or 1400
        if len(text) > maxlen:
            text = text[:maxlen].rstrip() + "…"
        print(f"## {i}. {c['title']}")
        print(f"*来源文件：`references/guides/{c['source']}`*\n")
        print(text)
        print()
    return 0


def cmd_refs(a):
    refs = load_refs()
    for rid in a.ids:
        rid = rid.strip().upper()
        if not rid.startswith("R"):
            rid = "R" + rid.zfill(2)
        item = refs.get(rid)
        if item:
            print(f"- [{rid}] {item['text']}")
        else:
            print(f"- [{rid}] 未找到")
    return 0


def cmd_stats(a):
    meta = json.loads((DATA / "meta.json").read_text(encoding="utf-8"))
    if a.json:
        print(json.dumps(meta, ensure_ascii=False, indent=2)); return 0
    print(f"# 胶卷百科技能数据 v{meta['version']}（更新 {meta['updated']}）\n")
    print(f"- 总收录：{meta['total']} 款｜参考文献 {meta['reference_count']} 条｜指南片段 {meta['guide_chunks']} 段")
    names = {"135": "135 / 35 mm", "120": "120 / medium format", "LF": "大画幅 / sheet film"}
    for k in ("135", "120", "LF"):
        v = meta["volumes"][k]
        print(f"- {names[k]}：{v['count']} 款，{v['brands']} 个品牌，在产 {v['in_production']} 款")
    print(f"- 在线百科：{meta['site']}")
    return 0


def cmd_random(a):
    films = [f for f in load_films() if pass_filters(f, a)]
    if not films:
        print("没有符合条件的胶卷。"); return 1
    f = random.choice(films)
    if a.json:
        print(json.dumps(strip_private(f), ensure_ascii=False, indent=2)); return 0
    print(f"随机一款：{f.get('name_zh')}（`{f['uid']}`）— {f.get('tagline')}")
    print(f"用 `show --id {f['uid']}` 查看详情。")
    return 0


def add_filters(p, include_limit=True):
    p.add_argument("--format", "--volume", dest="fmt", help="135 / 120 / LF（大画幅）")
    p.add_argument("--brand", help="品牌，如 Kodak / Fujifilm / Ilford（可用中文：柯达/富士/伊尔福）")
    p.add_argument("--type", help="类型，如 黑白负片 / 彩色负片 / 彩色反转片 / 电影卷")
    p.add_argument("--process", help="工艺，如 C-41 / E-6 / ECN-2 / B&W")
    p.add_argument("--status", help="状态，如 在产 / 停产/限量")
    p.add_argument("--in-production", action="store_true", help="只看在产")
    p.add_argument("--iso", help="标称 ISO（支持区间，如 400）")
    p.add_argument("--iso-min", type=float)
    p.add_argument("--iso-max", type=float)
    p.add_argument("--min-score", type=float, help="综合分下限，如 4.0")
    if include_limit:
        p.add_argument("--limit", type=int, default=8)
    p.add_argument("--json", action="store_true", help="输出 JSON")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Film Stock Encyclopedia offline query CLI")
    sub = ap.add_subparsers(dest="cmd")

    p = sub.add_parser("search", help="按关键词/条件检索胶卷")
    p.add_argument("query", nargs="*")
    add_filters(p); p.set_defaults(func=cmd_search)

    p = sub.add_parser("show", help="查看单款胶卷详情")
    p.add_argument("query", nargs="?")
    p.add_argument("--id", help="词条 ID，如 135-136")
    p.add_argument("--format", "--volume", dest="fmt")
    p.add_argument("--view", choices=["brief", "full"], default="brief")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_show)

    p = sub.add_parser("compare", help="对比 2–4 款胶卷")
    p.add_argument("queries", nargs="+")
    p.add_argument("--format", "--volume", dest="fmt")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_compare)

    p = sub.add_parser("recommend", help="按场景与条件推荐胶卷")
    p.add_argument("--for", dest="scene", default="", help="使用场景/需求关键词，如 人像 阴天 夜景 风光")
    add_filters(p)
    p.set_defaults(func=cmd_recommend)

    p = sub.add_parser("guide", help="检索通用摄影/冲洗/测光/画幅指南")
    p.add_argument("query", nargs="*")
    p.add_argument("--limit", type=int, default=3)
    p.add_argument("--chars", type=int, default=1400)
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_guide)

    p = sub.add_parser("refs", help="按编号查参考文献")
    p.add_argument("ids", nargs="+")
    p.set_defaults(func=cmd_refs)

    p = sub.add_parser("stats", help="查看技能数据版本与收录统计")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_stats)

    p = sub.add_parser("random", help="随机抽一款胶卷")
    add_filters(p, include_limit=False)
    p.set_defaults(func=cmd_random)

    a = ap.parse_args(argv)
    if not getattr(a, "func", None):
        ap.print_help(); return 0
    return a.func(a) or 0


if __name__ == "__main__":
    sys.exit(main())