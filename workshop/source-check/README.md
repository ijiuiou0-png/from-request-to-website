# What happens if you leave out the biggest job board?

I would have picked photo work on volume alone. In our December 30, 2026 snapshot it had 95 listings and app migration had 57. Here’s what happens to that gap as the comparison changes.

| Which listings count? | Product images and photos | App migration |
|---|---:|---:|
| All listing URLs | 95 | 57 |
| Whole-project budgets in USD | 26 | 22 |
| The same budgets, excluding Freelancer | 8 | 8 |
| Of those eight, listings with an award, hire or contract marker | 4 | 5 |

The two eights describe this sample. A buyer may have posted the same job twice. One board might display hiring history that another omits. Neither a listed budget nor an award confirms a payment.

## Reproduce it offline

Run these commands from the repository root with Python 3.9 or newer. No account, package installation or network connection is needed.

~~~sh
python3 workshop/source-check/mix.py
python3 -m unittest discover -s workshop/source-check
~~~

The input is an [eight-row CSV](dec30.csv) copied from the [published category totals](https://lobsterdiary.com/buyer-requests/validate-saas-ideas-from-freelance-jobs/signals.csv). The 513 individual briefs are excluded. This exercise checks the arithmetic of an aggregate. It cannot reclassify the underlying posts.

## The two filters overlap

Of the 127 listings with whole-project USD budgets, 39 had a marker and 40 came from other platforms. Start each count from the same 127. Their intersection is 19.

| Source | Marker | No marker recorded | Total |
|---|---:|---:|---:|
| Freelancer | 20 | 67 | 87 |
| Other platforms | 19 | 21 | 40 |
| Total | 39 | 88 | 127 |

Try it on a shortlist. Give each listing one category. Take out the platform that supplies the most observations. Check which categories disappear, then read a near miss. For example, all six phone support budgets disappear here. I'd look for phone support on another board before dropping the idea.

To use another snapshot with the same definitions, copy the CSV outside the repo, keep the headers and supply its path as the first argument. To work from your own excerpts and omit a source by name, see [the original exercise](../GUIDE.md).

---

## 暂时去掉最大的来源，结果还一样吗？

2026 年 12 月 30 日这份样本里有 513 个委托网址。按网址数选，照片类 95 条，应用迁移 57 条。把预算限定为整个项目的美元报价，分别剩 26 条和 22 条。再去掉提供这类预算最多的 Freelancer，两边都剩 8 条。

继续读这两组委托，照片类 4 条、迁移类 5 条能看到授标、雇用或签约标记。两边只差一条。平台展示的字段不同，同一件事也可能发布两次。这张表没法告诉我们谁真的付过钱。

算总数时我会在纸上画一个田字格。127 条里，有标记的 39 条，来自其他平台的 40 条，两个条件都满足的 19 条。把 19 填在左下格，上面就剩 20，右边就剩 21，最后一格用 127 减去前三格，得到 67。

你也可以试试电话接听与拨测。这个类别 6 条整包美元预算，全在同一个平台上。拿掉它以后变成零，我会换个地方再搜一次。

下载后从项目根目录执行上面的命令即可。输入只含 8 行分类汇总，不含委托原文。要用自己的样本，请先确认每个网址只归一类，所有行采用同一截止日和平台口径。脚本会拒绝重复分类、混用日期和无法同时成立的交集数字。
