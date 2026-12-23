#!/usr/bin/env python3
"""Vultr 东京、大阪、新加坡机房到中国大陆的延迟汇总。

用法：
  python3 summarize.py          三个机房、三家运营商、三个时段的平均延迟，和每家运营商最快的机房
  python3 summarize.py 广东     某个省份到三个机房的延迟（早上、晚上两轮分省数据），按运营商列出最快的机房

数据在 data/ 文件夹：*-summary.csv 是全国汇总，*-provinces.csv 是分省平均。只用 Python 自带的库。
"""
import csv, glob, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOMS = ['东京', '大阪', '新加坡']
CARRIERS = ['电信', '联通', '移动']
SLOTS = ['早上', '上午', '晚上']


def read(pattern):
    rows = []
    for path in sorted(glob.glob(os.path.join(HERE, 'data', pattern))):
        with open(path, encoding='utf-8') as f:
            for r in csv.DictReader(f):
                r['_file'] = os.path.basename(path)
                rows.append(r)
    return rows


def width(s):
    return sum(2 if ord(c) > 0x2e80 else 1 for c in s)


def pad(s, n):
    return s + ' ' * max(0, n - width(s))


def summary():
    rows = read('*-summary.csv')
    if not rows:
        sys.exit('data/ 里没有 *-summary.csv')
    avg = {}
    print('平均延迟（毫秒），每格依次是 早上 / 上午 / 晚上；括号里是回应的测试点比例\n')
    print(pad('机房', 8) + ''.join(pad(c, 30) for c in CARRIERS))
    for room in ROOMS:
        cells = []
        for car in CARRIERS:
            got = {r['时段']: r for r in rows if r['机房'] == room and r['运营商'] == car}
            ms = [int(got[s]['平均ms']) for s in SLOTS if s in got]
            avg[(room, car)] = sum(ms) / len(ms)
            ok = sum(int(got[s]['回应测试点']) for s in got)
            n = sum(int(got[s]['测试点']) for s in got)
            cells.append(pad(' / '.join(got[s]['平均ms'] if s in got else '-' for s in SLOTS) + f'（{ok * 100 // n}%）', 30))
        print(pad(room, 8) + ''.join(cells))
    print('\n三轮平均，每家运营商最快的机房：')
    for car in CARRIERS:
        best = sorted(ROOMS, key=lambda r: avg[(r, car)])
        print(f'  {car}：' + '，'.join(f'{r} {avg[(r, car)]:.0f}' for r in best))


def province(name):
    rows = [r for r in read('*-provinces.csv') if r['省份'] == name]
    if not rows:
        names = sorted({r['省份'] for r in read('*-provinces.csv')})
        sys.exit(f'没有“{name}”的数据。可以查：' + '、'.join(names))
    slot = lambda r: '早上' if 'morning' in r['_file'] else '晚上'
    print(f'{name}到三个机房的平均延迟（毫秒），早上 / 晚上；- 表示那一轮没测这个机房或全部超时\n')
    print(pad('运营商', 8) + ''.join(pad(r, 16) for r in ROOMS) + '晚上最快')
    for car in CARRIERS:
        cells, night = [], {}
        for room in ROOMS:
            got = {slot(r): r['平均ms'] for r in rows if r['机房'] == room and r['运营商'] == car}
            if got.get('晚上'):
                night[room] = int(got['晚上'])
            cells.append(pad(' / '.join(got.get(s) or '-' for s in ('早上', '晚上')), 16))
        best = min(night, key=night.get) if night else '-'
        print(pad(car, 8) + ''.join(cells) + best)
    print('\n每个省份通常只有 2–5 个测试点，单个省份的数字波动比全国汇总大，选机房时和全国汇总一起看。')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] in ('-h', '--help'):
        print(__doc__)
    elif len(sys.argv) > 1:
        province(sys.argv[1])
    else:
        summary()
