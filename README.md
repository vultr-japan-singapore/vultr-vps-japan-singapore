# Vultr VPS东京、大阪、新加坡机房到中国大陆的实测延迟数据

**Vultr日本机房有东京、大阪两个，加上新加坡，三个机房到大陆的延迟我们在 2026 年 12 月早上、上午、晚上各测了一轮：电信、联通选东京（三轮平均 199、175 毫秒），移动选新加坡（三轮都在 164–169 毫秒），大阪各时段差别最小。** 三个机房价格一样，普通型 1 核 1 GB 每月 $5，[注册 Vultr](https://www.vultr.com/?ref=8985760) 后开服务器时选机房就行。全部测试点的分省数据和查询脚本就在这个仓库里，用法见[数据和查询脚本](#数据和查询脚本)。

**目录**：[**按运营商选机房**](#vultr日本和新加坡机房怎么选按运营商推荐) · [三轮实测](#三个机房三轮实测早上上午晚上) · [数据和脚本](#数据和查询脚本) · [东京](#vultr东京机房电信联通最快联通早上会慢) · [大阪](#vultr大阪机房各时段最平稳) · [新加坡](#vultr新加坡机房移动最快电信最慢) · [按省份看](#按省份看晚上哪个机房最快) · [测速地址和价格](#测速地址和价格) · [常见问题](#常见问题)

## Vultr日本和新加坡机房怎么选：按运营商推荐

**看访客主要用哪家宽带：电信、联通多选东京，移动多选新加坡，三家都有、又怕某个时段突然变慢就选大阪。** 三个机房开同一款配置，价格一样：

> [!TIP]
> **拿不准就选电信联通优先的东京：电信三轮平均 199 毫秒、联通 175 毫秒，都是三个机房里最快的。** 访客主要用移动的选新加坡；三家宽带都有、不想碰上某个时段变慢的选大阪，[领 $300 试用赠金注册](https://www.vultr.com/?ref=9644905-9J)，新账号 30 天内有效，可以东京、大阪各开一台对比几天再定。

<!-- 推荐方案三款表：由 businesses/vultr/github/cards.py 生成，改内容改 cards.json -->
<table>
<thead>
<tr><th width="400" align="center">移动优先</th><th width="400" align="center">⭐ 电信联通优先 · 推荐</th><th width="400" align="center">时段平稳优先</th></tr>
</thead>
<tbody>
<tr><td align="center">普通型 1 核 2 GB</td><td align="center"><b>普通型 1 核 2 GB</b></td><td align="center">普通型 1 核 2 GB</td></tr>
<tr><td align="center">$10&nbsp;/&nbsp;月</td><td align="center"><b>$10&nbsp;/&nbsp;月</b></td><td align="center">$10&nbsp;/&nbsp;月</td></tr>
<tr><td align="center">新加坡机房</td><td align="center"><b>东京机房</b></td><td align="center">大阪机房</td></tr>
<tr><td align="center">移动平均 166 毫秒</td><td align="center"><b>电信平均 199 毫秒</b></td><td align="center">电信联通 211–229</td></tr>
<tr><td align="center">三轮都在 164–169</td><td align="center"><b>联通平均 175 毫秒</b></td><td align="center">各时段差别最小</td></tr>
<tr><td align="center"><a href="https://www.vultr.com/?ref=8985760">注册开通</a></td><td align="center"><b><a href="https://www.vultr.com/?ref=8985760">👉 注册开通</a></b></td><td align="center"><a href="https://www.vultr.com/?ref=9644905-9J">领 $300 赠金开通</a></td></tr>
</tbody>
</table>

价格以 Vultr 购买页为准。配置按用途选：只放一个小网站、测线路，1 核 1 GB 每月 $5 够用；装宝塔、跑 WordPress 选 1 核 2 GB 每月 $10。开机以后也能在控制台里升级配置。

## 三个机房三轮实测：早上、上午、晚上

**同一个机房，不同时段的延迟能差 100 毫秒以上：东京联通早上 257 毫秒，上午、晚上只有 130、137；东京移动早上 158，上午 259。** 所以下面三个时段分开列：

<table>
<thead>
<tr><th width="280" align="center">机房 · 运营商</th><th width="245" align="center">早上 6 点</th><th width="245" align="center">上午 10 点前后</th><th width="245" align="center">晚上 8 点</th></tr>
</thead>
<tbody>
<tr><td align="center">东京 · 电信</td><td align="center">181</td><td align="center">217</td><td align="center">200</td></tr>
<tr><td align="center">大阪 · 电信</td><td align="center">229</td><td align="center">228</td><td align="center">226</td></tr>
<tr><td align="center">新加坡 · 电信</td><td align="center">350</td><td align="center">362</td><td align="center">353</td></tr>
<tr><td align="center">东京 · 联通</td><td align="center">257</td><td align="center">130</td><td align="center">137</td></tr>
<tr><td align="center">大阪 · 联通</td><td align="center">214</td><td align="center">211</td><td align="center">228</td></tr>
<tr><td align="center">新加坡 · 联通</td><td align="center">200</td><td align="center">198</td><td align="center">231</td></tr>
<tr><td align="center">东京 · 移动</td><td align="center">158</td><td align="center">259</td><td align="center">211</td></tr>
<tr><td align="center">大阪 · 移动</td><td align="center">190</td><td align="center">262</td><td align="center">237</td></tr>
<tr><td align="center">新加坡 · 移动</td><td align="center">169</td><td align="center">164</td><td align="center">166</td></tr>
</tbody>
</table>

表里是平均延迟（毫秒）。三轮平均最快的：电信、联通是东京，移动是新加坡。测法：用 ITDOG 的多地 ping，只选电信、联通、移动的测试点（全国约 280 个，多数是家庭宽带），每个测试点 ping 一次，不回应的不算进平均。

<p align="center"><img src="images/latency-three-rounds.svg" width="100%" alt="东京、大阪、新加坡到大陆电信、联通、移动的三轮平均延迟"></p>
<p align="center">图 1：三轮平均延迟，绿色是每家运营商最快的机房</p>

## 数据和查询脚本

**`data/` 里是 2026 年 12 月用 ITDOG 多地 ping 测的三个机房的结果，`summarize.py` 一条命令就能汇总，或者查某个省到三个机房的延迟。**

```bash
git clone https://github.com/vultr-japan-singapore/vultr-vps-japan-singapore.git
cd vultr-vps-japan-singapore
python3 summarize.py        # 三个机房、三家运营商、三个时段的汇总
python3 summarize.py 广东   # 广东到东京、大阪、新加坡的延迟
```

- 只用 Python 自带的库，下载下来就能跑；查不到的省份会列出能查的省份名。
- 比如查广东：晚上电信、移动到东京最快（207、95 毫秒），联通到大阪最快（229 毫秒，东京 250）。

<table>
<thead>
<tr><th width="360" align="left">文件</th><th width="656" align="left">内容</th></tr>
</thead>
<tbody>
<tr><td align="left">data/2026-12-summary.csv</td><td align="left">全国汇总：机房、运营商、时段、北京时间、回应测试点、测试点、平均、中位数、25 分位、75 分位（毫秒）</td></tr>
<tr><td align="left">data/2026-12-morning-provinces.csv</td><td align="left">早上 6 点那一轮的分省平均：东京、大阪</td></tr>
<tr><td align="left">data/2026-12-evening-provinces.csv</td><td align="left">晚上 8 点那一轮的分省平均：东京、大阪、新加坡；说明一列写了只有部分测试点回应的情况</td></tr>
<tr><td align="left">summarize.py</td><td align="left">读上面三个文件，打印汇总或某个省的数字</td></tr>
</tbody>
</table>

测法：ITDOG 多地 ping 的“单次测试”，只选电信、联通、移动的测试点（全国约 280 个，多数是家庭宽带），每个测试点 ping 一次；不回应的测试点不算进平均，回应了多少个写在汇总表里。测的是 Vultr 公开的测速地址：hnd-jp-ping.vultr.com（东京）、osk-jp-ping.vultr.com（大阪）、sgp-ping.vultr.com（新加坡）。

<details>
<summary>运行结果（2026 年 12 月的数据）</summary>

```text
$ python3 summarize.py
平均延迟（毫秒），每格依次是 早上 / 上午 / 晚上；括号里是回应的测试点比例

机房    电信                          联通                          移动
东京    181 / 217 / 200（73%）        257 / 130 / 137（92%）        158 / 259 / 211（93%）
大阪    229 / 228 / 226（91%）        214 / 211 / 228（94%）        190 / 262 / 237（92%）
新加坡  350 / 362 / 353（85%）        200 / 198 / 231（97%）        169 / 164 / 166（93%）

三轮平均，每家运营商最快的机房：
  电信：东京 199，大阪 228，新加坡 355
  联通：东京 175，新加坡 210，大阪 218
  移动：新加坡 166，东京 209，大阪 230

$ python3 summarize.py 广东
广东到三个机房的平均延迟（毫秒），早上 / 晚上；- 表示那一轮没测这个机房或全部超时

运营商  东京            大阪            新加坡          晚上最快
电信    227 / 207       197 / 225       - / 352         东京
联通    340 / 250       201 / 229       - / 256         大阪
移动    113 / 95        178 / 184       - / 148         东京

每个省份通常只有 2–5 个测试点，单个省份的数字波动比全国汇总大，选机房时和全国汇总一起看。
```

</details>

## Vultr东京机房：电信、联通最快，联通早上会慢

**Vultr东京机房电信三轮平均 199 毫秒、联通 175 毫秒，都是三个机房里最快的；但联通早上那一轮到了 257 毫秒，比上午、晚上慢了一倍。** 晚上按省份看，电信有 22 个省、联通有 28 个省到东京最快。

- **电信**：三轮 181、217、200 毫秒。晚上东京电信只有 58/96 个测试点回应，福建、江西的电信测试点全部不回应，江苏、上海偏慢（300 毫秒上下）。
- **联通**：上午、晚上 130、137 毫秒，是三个机房、三家运营商里最快的一组；广东联通是例外，晚上 250 毫秒，不如大阪。
- **移动**：早上 158、晚上 211，上午慢到 259，波动大；主要访客用移动的，新加坡更稳。

线路情况（去程、回程走哪家）不在这里展开，见 [Vultr 是什么线路](https://www.vultr-cn.com/xianlu/?f=gh-jpsg)。

## Vultr大阪机房：各时段最平稳

**Vultr大阪机房三家运营商都不是最快的，但电信三轮 229、228、226 毫秒，联通 214、211、228 毫秒，前后只差几毫秒到十几毫秒。** 适合三家宽带的访客都有、又在意稳定的网站。

- 移动是大阪的弱项：上午 262 毫秒，晚上 237。
- 晚上按省份看，大阪在电信有 7 个省最快（例如上海 194 毫秒，东京 297）。
- 东京、大阪同在日本，价格、配置都一样，可以各开一台按小时试几天，再删掉慢的那台。

## Vultr新加坡机房：移动最快，电信最慢

**Vultr新加坡机房移动三轮 169、164、166 毫秒，是三个机房里移动最快、也最稳的；电信三轮都在 350 毫秒以上，是最慢的一组。** 联通 200 毫秒上下，晚上升到 231。

- 晚上按省份看，移动有 20 个省到新加坡最快，浙江 75、云南 71、福建 85 毫秒；重庆、陕西偏慢，260 毫秒以上。
- 访客在东南亚、同时也有大陆移动用户的，新加坡最合适。
- 电信访客多的不选新加坡：没有一个省的电信晚上到新加坡最快。

## 按省份看：晚上哪个机房最快

**晚上 8 点那一轮，电信 29 个省里 22 个到东京最快，联通 29 个省里 28 个到东京最快，移动 30 个省里 20 个到新加坡最快。**

<p align="center"><img src="images/fastest-by-province.svg" width="100%" alt="晚上各省份电信、联通、移动到东京、大阪、新加坡哪个最快"></p>
<p align="center">图 2：晚上各省份到哪个机房最快，只数三个机房都有结果的省份</p>

每个省只有 2–5 个测试点，单个省的数字会跳，选机房时和全国三轮汇总一起看。想看自己所在省的数字，用仓库里的 `summarize.py` 查。

## 测速地址和价格

**三个机房都有 Vultr 公开的测速地址，开服务器之前可以自己 ping 一下；价格三个机房一样。**

<table>
<thead>
<tr><th width="200" align="center">机房</th><th width="420" align="center">测速地址</th><th width="396" align="center">1 核 1 GB / 1 核 2 GB</th></tr>
</thead>
<tbody>
<tr><td align="center">东京</td><td align="center">hnd-jp-ping.vultr.com</td><td align="center">每月 $5 / $10</td></tr>
<tr><td align="center">大阪</td><td align="center">osk-jp-ping.vultr.com</td><td align="center">每月 $5 / $10</td></tr>
<tr><td align="center">新加坡</td><td align="center">sgp-ping.vultr.com</td><td align="center">每月 $5 / $10</td></tr>
</tbody>
</table>

按小时计费，开几个小时删掉只付几个小时的钱。各地区测速地址的完整列表和测法见 [Vultr 机房测速](https://www.vultr-cn.com/cesu/?f=gh-jpsg)。

## 常见问题

**Vultr日本机房在哪？**
东京和大阪两个。离大陆更近的还有首尔，没有香港机房。

**Vultr东京和大阪选哪个？**
电信、联通访客多选东京，延迟更低；想要各时段都差不多、三家宽带都兼顾，选大阪。

**Vultr新加坡机房大陆访问快吗？**
移动快（165 毫秒上下），联通一般（200–230），电信慢（350 以上）。

**为什么有的测试点不回应？**
有的地区和宽带会屏蔽 ping，不回应不等于网站打不开。东京电信晚上回应的最少，96 个里 58 个。

**数据多久更新？**
每次重测会在仓库 `data/` 里加一份新的 CSV，文件名带年月，旧的保留。

[↑ 回到按运营商选机房](#vultr日本和新加坡机房怎么选按运营商推荐)
