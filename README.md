# 《元史》竖排全本（元·脱脱等撰）

132卷，四册，113.8万字，丢字0，零缺字。

## 册次

| 册 | 名 | 卷数 | 正文字数 | 页数 |
|---|---|---|---|---|
| 一 | 本紀 | 20 | 185,154 | 484 |
| 二 | 志一 | 46 | 417,586 | 1322 |
| 三 | 志二 | 30 | 292,502 | 830 |
| 四 | 志三 | 35 | 236,725 | 637 |

**总计：132卷，1,131,967字，约3363页**

## 工程说明

- **底本**：维基文库 wikisource.org/w/index.php?title=元史/卷N&action=raw
- **解析**：parse_yuanshi.py，繁转简（opencc t2s）
- **PUA定字**：pua_map_yuanshi.py
- **扩展区定字**：ext_map_yuanshi.py
- **排版**：XeLaTeX + zhvt-classic + flowfram，每册21列（18正文+3书口）
- **验收**：check_quanben.py 逐册核对丢字、缺字、溢出、近空页

## 书籍特点

元史服饰制度繁复（舆服志、选举志、食货志等），人名生僻多，多出多音字与异体字。

## 当前状态

- ✅ 132卷抓取完成（132/132，零失败）
- ✅ 解析完成，113.8万字
- ✅ 4册PDF全部编译完成
- ✅ 逐册丢字=0，零缺字、零溢出
- ⚠️ 目录页（TOC）待完善（需两轮编译管线）
- ⚠️ 册2/4因TeX内存限制采用half拆分编译+合并

## 使用

```bash
python fetch_yuanshi.py     # 重新抓取维基
python parse_yuanshi.py     # 重新解析
python build_quanben.py gen # 重新生成tex
python build_par.py 2       # 两轮编译
python check_quanben.py     # 验收
python make_preview.py      # 出预览图
python push_yuanshi_api.py  # 推送GitHub
```

## 五件套文档

- 复现说明 → 复现说明.md
- 交付说明 → 交付说明.md
- 校勘表 → 校勘表.md
- 诊断结论 → 诊断结论.md
- 本README → README.md