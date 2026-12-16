# -*- coding: utf-8 -*-
"""用 Supercell 官方 API 拉取玩家数据 → official_<标签>.json

生成的文件可以直接拖进「部落冲突_TH9-TH19_全数据.html」的「我的进度」里导入。

准备（一次性）：
  1. 打开 https://developer.clashofclans.com 注册并登录
  2. 创建 API Key：IP 白名单填你当前公网 IP（https://api.ipify.org 可以查）
     如果不想绑自己的 IP，可以加 --royale-proxy，把白名单填成 RoyaleAPI 的 IP：45.79.218.79
  3. 复制生成的 JWT 字符串作为 --token

用法：
  python tracker/fetch_official.py #R8RUGRQ08 --token "eyJ..."
  python tracker/fetch_official.py #R8RUGRQ08                 # 交互输入 token（不回显）
  set COC_API_TOKEN=... && python tracker/fetch_official.py #R8RUGRQ08
  python tracker/fetch_official.py #R8RUGRQ08 --royale-proxy --out official_me.json

说明：
  - 官方 API 只返回 大本营等级、英雄、兵种（含宠物、攻城器械）、法术、英雄装备 的等级；
    建筑、陷阱、城墙等级和工人数它永远不提供，这部分仍需在游戏内「导出数据」。
  - 生成的 JSON 包含玩家标签/昵称/部落，属个人数据，已加入 .gitignore，不要提交。
"""
import argparse
import getpass
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

API_HOST = 'https://api.clashofclans.com'
ROYALE_PROXY = 'https://cocproxy.royaleapi.dev'
ROYALE_IP = '45.79.218.79'


def norm_tag(tag):
    t = (tag or '').strip().upper().replace(' ', '').lstrip('#')
    # 玩家标签的字符集里没有字母 O，统一按数字 0 处理
    t = t.replace('O', '0')
    if not t:
        raise ValueError('缺少玩家标签')
    return t


def public_ip():
    try:
        req = urllib.request.Request('https://api.ipify.org', headers={'User-Agent': 'curl/8'})
        with urllib.request.urlopen(req, timeout=5) as r:
            return r.read().decode('utf-8', 'replace').strip()
    except Exception:
        return None


def die(msg, code=1):
    print(msg, file=sys.stderr)
    sys.exit(code)


def fetch_player(base, tag, token, using_proxy=False):
    url = base.rstrip('/') + '/v1/players/' + urllib.parse.quote('#' + tag, safe='')
    req = urllib.request.Request(url, headers={
        'Authorization': 'Bearer ' + token,
        'Accept': 'application/json',
        'User-Agent': 'coc-data-page/1.0',
    })
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        body = e.read().decode('utf-8', 'replace')
        detail = ''
        try:
            j = json.loads(body)
            detail = j.get('message') or j.get('reason') or ''
        except Exception:
            detail = body[:200].strip()
        if e.code == 403:
            ip = None if using_proxy else public_ip()
            if using_proxy:
                tip = [
                    '\nHTTP 403：token 无效，或 key 的白名单里没有 RoyaleAPI 的 IP。',
                    '  · 检查 --token 是否复制完整（developer.clashofclans.com → 我的 key）',
                    '  · 走 --royale-proxy 时，白名单里要填 %s（不是自己的 IP）' % ROYALE_IP,
                    '  · 游戏维护期间也会返回 403，可稍后再试',
                ]
            else:
                tip = [
                    '\nHTTP 403：token 无效，或当前公网 IP 不在 key 的白名单里。',
                    '  · 检查 --token 是否复制完整（developer.clashofclans.com → 我的 key）',
                    '  · 白名单里要填你此刻的公网 IP' + ('（检测到当前是 %s）' % ip if ip else '') + '；重启路由器/切网络后 IP 会变，需要回来改',
                    '  · 不想绑自己的 IP：加 --royale-proxy，并把白名单填 %s 后再试' % ROYALE_IP,
                    '  · 游戏维护期间也会返回 403，可稍后再试',
                ]
            die('\n'.join(tip) + ('\n  原始信息：' + detail if detail else ''))
        if e.code == 404:
            die('HTTP 404：查不到玩家 #%s（标签写错，或该玩家不存在；注意 0 和 O）。%s' % (tag, ('\n  ' + detail) if detail else ''))
        if e.code == 429:
            die('HTTP 429：请求太频繁，官方限制约 30 次/分钟，等一会儿再试。')
        if e.code in (400, 401):
            die('HTTP %d：标签或 token 格式不对。%s' % (e.code, ('\n  ' + detail) if detail else ''))
        if e.code in (500, 502, 503, 504):
            die('HTTP %d：Supercell 服务器暂时不可用/维护中，稍后再试。%s' % (e.code, ('\n  ' + detail) if detail else ''))
        die('HTTP %d：%s' % (e.code, detail or '请求失败'))
    except urllib.error.URLError as e:
        die('网络连接失败：%s\n  可以检查系统代理/网络后重试。' % getattr(e, 'reason', e))
    except Exception as e:
        die('请求失败：%s: %s\n  多半是网络不稳或中转断开了，稍后重试一次。' % (type(e).__name__, e))


def main():
    ap = argparse.ArgumentParser(description='用官方 API 拉取部落冲突玩家数据（供数据页导入）')
    ap.add_argument('tag', help='玩家标签，例如 #R8RUGRQ08')
    ap.add_argument('--token', default=os.environ.get('COC_API_TOKEN'), help='开发者 API Key（JWT），默认读环境变量 COC_API_TOKEN')
    ap.add_argument('--royale-proxy', action='store_true', help='走 RoyaleAPI 中转（key 白名单填 %s）' % ROYALE_IP)
    ap.add_argument('--out', help='输出文件路径，默认 official_<标签>.json')
    args = ap.parse_args()

    try:
        tag = norm_tag(args.tag)
    except ValueError as e:
        die('标签不能为空。用法：python tracker/fetch_official.py #XXXXXXXX --token "..."')
    base = ROYALE_PROXY if args.royale_proxy else API_HOST

    token = (args.token or '').strip()
    if not token:
        try:
            token = getpass.getpass('粘贴 API Key（输入时不显示，回车确认）：').strip()
        except Exception:
            token = ''
    if not token:
        die('缺少 API Key。到 https://developer.clashofclans.com 创建（记得把当前公网 IP 加进白名单）。\n'
            '也可以先 set COC_API_TOKEN=... 再运行。')
    if token.lower().startswith('bearer '):
        token = token[7:].strip()

    p = fetch_player(base, tag, token, using_proxy=args.royale_proxy)
    if not isinstance(p, dict) or 'townHallLevel' not in p:
        die('接口返回的内容不像玩家档案：%r' % (p,))

    out = {
        'format': 'coc-official-player',
        'version': 1,
        'fetchedAt': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'source': base,
        'player': p,
    }
    path = args.out or ('official_%s.json' % tag)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    cnt = lambda k: len(p.get(k) or [])
    print('已保存：%s' % os.path.abspath(path))
    print('玩家：%s (#%s) · TH%d · 夜世界 %s 本' % (
        p.get('name', '?'), p.get('tag', '#' + tag), p.get('townHallLevel', 0), p.get('builderHallLevel', '?')))
    print('英雄 %d · 兵种/宠物/攻城器械 %d · 法术 %d · 英雄装备 %d' % (
        cnt('heroes'), cnt('troops'), cnt('spells'), cnt('heroEquipment')))
    print('提示：官方 API 没有建筑/陷阱/城墙等级和工人数；把上面这个文件拖进数据页即可导入已有部分。')


if __name__ == '__main__':
    main()
