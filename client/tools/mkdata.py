#!/usr/bin/env python3
"""把出题工具的输出（XQ_TOOL=gen / endgen）与开局库合成 client/src/XqData.zan。
用法：python3 mkdata.py puzzles.txt endgames.txt > ../src/XqData.zan"""
import sys

OPENINGS = [
  ("中炮对屏风马", "h2e2 h9g7 h0g2 i9h9 i0h0 b9c7 c3c4 g6g5 h0h6 h7i7 h6g6 i7i8",
   "红方架中炮直指中卒，黑方双马屏风护住中路。红车过河压马，黑方平炮兑车化解。"),
  ("中炮对反宫马", "h2e2 b9c7 h0g2 h7f7 i0h0 h9g7 b0c2 i9h9 c3c4 g6g5",
   "黑方一马在左、炮占士角，再跳右马，形成反宫马，阵形紧凑、两翼均衡。"),
  ("顺炮直车对横车", "h2e2 h7e7 h0g2 h9g7 i0h0 i9i8 b0c2 i8d8 a0b0 b9c7",
   "双方同向架中炮，针锋相对。黑方横车快速出动占肋道，红方两翼开车。"),
  ("中炮对列炮", "h2e2 b7e7 h0g2 b9c7 i0h0 a9b9 b0c2 h9g7",
   "黑方反方向架中炮，互相牵制中路。双方开车出马，对攻激烈。"),
  ("飞相局", "g0e2 g6g5 h0g2 h9g7 i0h0 i9h9 g3g4 g5g4 e2g4",
   "红方先飞相巩固中路，以守待攻，节奏稳健，后发制人。"),
  ("仙人指路对卒底炮", "c3c4 b7c7 h2e2 c9e7 h0g2 h9g7 i0h0 i9h9",
   "红方挺七兵试探，黑方把炮架在卒底瞄准兵头，红方再还架中炮。"),
  ("起马局", "b0c2 g6g5 c3c4 h9g7 h0g2 b9c7 i0h0 i9h9",
   "红方先跳正马，灵活多变，可以随时转成中炮或飞相阵形。"),
  ("过宫炮", "h2d2 h9g7 h0g2 i9h9 i0h0 g6g5",
   "红炮平到另一侧的士角，避开正面冲突，从侧翼慢慢积蓄力量。"),
  ("士角炮", "h2f2 h9g7 h0g2 i9h9 i0h0 g6g5 g3g4",
   "红炮平到同侧士角，护住己方要道，再挺兵活马，稳中求进。"),
  ("五七炮对屏风马", "h2e2 h9g7 h0g2 i9h9 i0h0 b9c7 b0a2 g6g5 b2c2 a9b9",
   "红方中炮配七路炮，从两条线路同时瞄准黑方左马，是常见的进攻阵形。"),
  ("对兵局", "c3c4 c6c5 h0g2 h9g7 b0c2 b9c7 i0h0 i9h9",
   "双方互挺七路兵卒，都为马让出通路，局面平稳，考验中盘功力。"),
  ("中炮横车", "h2e2 h9g7 h0g2 i9h9 i0i1 b9c7 i1f1 g6g5",
   "红方车走一步再横移到士角，快速占据肋道，配合中炮发动攻势。"),
]

def esc(s): return s.replace('\\', '\\\\').replace('"', '\\"')

def main():
    pz = [l.strip() for l in open(sys.argv[1]) if l.startswith('P|')]
    eg = [l.strip() for l in open(sys.argv[2]) if l.startswith('E|')]
    pz.sort(key=lambda l: int(l.split('|')[2]))
    out = []
    out.append('// 由 client/tools/mkdata.py 生成：杀法题来自 XQ_TOOL=gen（随机局面 + 连将杀求解 + 全宽引擎复核），')
    out.append('// 残局来自 XQ_TOOL=endgen（引擎自弈验证红方能赢），开局为常见公开着法。请勿手改。')
    out.append('public class XqData {')
    out.append('    // fen|步数|名称|主线（ICCS）')
    out.append('    public static string[] Puzzles = new string[] {')
    for l in pz: out.append('        "%s",' % esc(l[2:]))
    out.append('    };')
    out.append('    // fen|名称|限着|引擎验证用着（两次）')
    out.append('    public static string[] Endgames = new string[] {')
    for l in eg: out.append('        "%s",' % esc(l[2:]))
    out.append('    };')
    out.append('    // 名称|着法（ICCS）|说明')
    out.append('    public static string[] Openings = new string[] {')
    for n, mv, d in OPENINGS: out.append('        "%s|%s|%s",' % (n, mv, esc(d)))
    out.append('    };')
    out.append('}')
    print('\n'.join(out))

main()
