# 给自己的第一张选品表

先把一条求助填进 `review.csv`。记下它出现的地方，写一句对方收到什么才算可以用。原话留短一点，别把姓名、照片和订单号一起存进公开项目。找第二条时，先搜让对方返工的原因。用自己的数据时，在下载目录之外另存一份私有表。

## 我怎么用八类资料

这是 2026 年 12 月底那次快照，数字会随补采变化。一行只算一类。先读第 5 和第 8 类，再按下面的问题查别的资料。你可以只用其中两三类。

| 资料 | 当时的行数 | 问题 |
|---|---|---|
| 收款入口 | 172 | 哪一步会请人付钱？ |
| 营收 | 292 | 收入归到这一个功能了吗？其中 197 条只参与汇总。 |
| 流量变化 | 1,261 | 前后两次测量能用同一口径比较吗？ |
| 搜索意图 | 6,642 | 求助的人会用什么词描述这件事？ |
| 用户痛点 | 965 | 上一次卡在哪一步？ |
| 功能缺口 | 1,059 | 按现成工具的说明操作，还缺什么？ |
| 产品更新 | 1,240 | 曾经的问题在新版本里还存在吗？ |
| 付费委托 | 563 | 整包预算覆盖哪些交付？最后付过钱吗？ |

合计 12,194 行，其中 11,997 行可读明细。另查融资资料时，我们按交付内容找公司，只用来找同类工具。没有把这些公司加进买家数里。

## 拿 604 条练习算一遍

2026 年 12 月 1 日到 30 日，按原帖日期取到 344 条求助与 354 条委托。6 条求助和 88 条委托没有可检索原文，先放下。剩 338 条求助、266 条委托。这里的每一条都可能只留有片段，没搜到不一定是原帖没提。

打开 `index.html`，或在此目录运行下面的命令。

```sh
python3 check.py
```

程序读取 `counts.csv` 的五个互斥组合。1 表示该条原文或片段包含对应文字，0 表示没有命中。同一行提到一个词五次仍然算一条。忽略英文大小写，允许局部匹配。只看正文，不搜中文整理稿。

| 检索词 | 条数 | 怎么读 |
|---|---|---|
| booking | 13 | 其中 1 条也有 clash。记账也会命中。 |
| clash | 2 | 舞台和家教各 1 条。 |
| 200 tutors | 2 | 其中 1 条也有 clash。疑似同一机构重发。 |

任意一个词命中共 15 条，三个都没命中的有 589 条。这里的 15 条只表示要打开读一读。我们已经知道题目后才做了这次回查，没做盲测。保留的是表格计数，读者可复算加总，无法用这些计数重建 604 条原帖。

另一个练习是去掉一个来源再看。在我们单独挑出的 12 月例子里，两处库存核对有 3 条，全来自 Upwork。去掉它以后剩 0 条。资源排期的 3 条来自三个站，去掉 Freelancer 后还剩两条求助，但一条是舞台，一条是办公室日历。下一次我会找第二家做活动租赁的人。

## 用你自己的资料

把 `template.csv` 复制到私人目录。填入唯一行号 id、来源 source、类型 kind、疑似同一件事的分组 event 和允许使用的正文 text。没有把握就把 event 留空。同一组仍然保留两份正文。只有摘要的行让 text 留空。发现同一事件的依据记进 `review.csv`。提交代码前别把私有表带进去。

```sh
python3 check.py examples.csv booking clash "200 tutors"
python3 check.py examples.csv booking clash "200 tutors" --exclude "Board B"
python3 -m unittest -v
```

`examples.csv` 是另造的 7 条演示，6 条可搜，5 条至少命中一项，合成 4 个手填事件标签。去掉 Board B 剩 3 条命中。把文件名换成自己表格的路径，把词换成自己读到的字眼。程序只输出计数。

最后挑两组确实知道结果的旧例子，一组该接，一组该拒。把结果盖住，只用当时看得到的输入试一次。分不清就记下缺的那一列。结果全对也还得观察对方下次是否愿意自己再用。

## English quick start

Open `index.html` in a browser, then select English. Use the three terms to follow a particular search, change the time allowed for a photo edit, and test a rental schedule. The page works offline and doesn’t save pasted text. To change the search terms, switch to your own excerpts.

For Python 3.9 or later, run the commands above from this folder. No packages or accounts are required. The default report uses five disjoint historical counts from `counts.csv`. Of 698 dated help requests and briefs, 94 had summaries only. Of the remaining 604, 15 matched at least one of the three terms and 589 matched none. This is a retrospective example. The original archive is private.

For a new search, copy `template.csv` outside the project. Supply a unique id, source, kind, optional event label and permitted text. Leave text empty for summaries. Label likely duplicates by hand and write down your reasons in `review.csv`. Never put personal information in files you share. Matching uses a case-insensitive substring within each row. The output counts each term separately, the union, source count and the labels you supplied. Blank event labels remain ungrouped. Exclude one source with `--exclude` and compare. The small `examples.csv` file is synthetic.

The MIT license in this folder covers this original workshop code, templates and teaching material. It grants no rights to third-party posts, sites, data, or production software. The articles and source notes outside this folder are separate from the software.
