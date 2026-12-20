# Query examples / 常用查询示例

All examples use `python skill/film-stock-encyclopedia/scripts/filmstock.py` (abbreviated as `filmstock.py` below). Add `--json` when an assistant needs structured output.

## Search / 检索

```bash
# Chinese keyword + filters
filmstock.py search "富士 400" --format 135 --type 彩色负片 --in-production

# By brand and ISO range
filmstock.py search --brand Kodak --format 135 --iso-min 100 --iso-max 200 --limit 10

# Large format black-and-white
filmstock.py search --format LF --type 黑白负片
```

## Show / 查看词条

```bash
filmstock.py show --id 135-91 --view full
filmstock.py show "Portra 400" --format 135 --view brief --json
```

## Compare / 对比

```bash
filmstock.py compare "Portra 400" "Fujicolor Superia Premium 400" --format 135
filmstock.py compare "Fujicolor 100" "Fujicolor Industrial 100" --format 135
```

## Recommend / 场景推荐

```bash
# Chinese natural-language scenes (CJK tokenization + synonym expansion)
filmstock.py recommend --for "阴天人像" --format 135 --type 彩色负片 --in-production --limit 4
filmstock.py recommend --for "夜景 扫街" --format 120 --limit 5

# English natural-language scenes
filmstock.py recommend --for "overcast portrait" --format 135 --type 彩色负片 --in-production --limit 4
filmstock.py recommend --for "portrait film" --format 135 --in-production --limit 4
```

## Guide / 通用指南

```bash
filmstock.py guide "倒易律" --limit 3
filmstock.py guide "push pull" --limit 3 --json
```

## References / 参考文献

```bash
filmstock.py refs R401 R402 R403 R404 R405
filmstock.py refs R44 R45 --json
```

## Stats and random / 统计与随机

```bash
filmstock.py stats --json
filmstock.py random --json
```
