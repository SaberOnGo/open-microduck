"""Create original conceptual illustrations, not mechanical drawings.

Run with a local CJK TrueType/OpenType font. No font file is redistributed.
"""
from pathlib import Path
import argparse
import math
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
INK = '#183434'
ACCENT = '#ae512b'
PAPER = '#fffdf7'
PALE = '#e6ece5'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--font', default='C:/Windows/Fonts/msyh.ttc')
    args = parser.parse_args()
    font_path = Path(args.font)
    if not font_path.is_file():
        raise SystemExit('Supply --font pointing to a CJK font on your machine.')
    out = ROOT / 'assets' / 'original'
    out.mkdir(parents=True, exist_ok=True)

    def font(size):
        return ImageFont.truetype(str(font_path), size)

    def canvas(title):
        im = Image.new('RGB', (1200, 800), PAPER)
        d = ImageDraw.Draw(im)
        d.text((60, 44), title, font=font(44), fill=INK)
        d.line((60, 118, 1140, 118), fill=ACCENT, width=5)
        return im, d

    def text(d, xy, value, size=31, color=INK):
        d.multiline_text(xy, value, font=font(size), fill=color, spacing=16)

    def box(d, xy, value, size=32):
        d.rounded_rectangle(xy, radius=18, fill=PALE, outline=INK, width=3)
        x0, y0, x1, y1 = xy
        lines = value.split('\n')
        line_h = size + 16
        for i, line in enumerate(lines):
            width = d.textlength(line, font=font(size))
            d.text(((x0+x1-width)/2, (y0+y1-line_h*len(lines))/2+i*line_h),
                   line, font=font(size), fill=INK)

    def arrow(d, a, b):
        d.line((a, b), fill=INK, width=4)
        angle = math.atan2(b[1]-a[1], b[0]-a[0])
        pts = [b] + [(b[0]-20*math.cos(angle+s), b[1]-20*math.sin(angle+s))
                     for s in (-0.45, 0.45)]
        d.polygon(pts, fill=INK)

    im, d = canvas('图 1-1  少一只脚，支撑条件就改变了')
    text(d, (90, 160), '双脚接触', 35)
    text(d, (700, 160), '单脚接触', 35)
    d.rectangle((125, 290, 465, 545), fill=PALE)
    for x in (125, 360):
        d.rounded_rectangle((x, 290, x+105, 545), 25, outline=INK, width=5)
    d.rounded_rectangle((850, 290, 955, 545), 25, fill=PALE, outline=INK, width=5)
    for x in (290, 780):
        d.ellipse((x-14, 408, x+14, 436), fill=ACCENT)
        d.line((x-24, 422, x+24, 422), fill=ACCENT, width=3)
    arrow(d, (525, 420), (660, 420))
    text(d, (90, 595), '阴影：简化支撑区域\n圆点：重心向地面的投影', 29)
    text(d, (660, 595), '身体位置若没有调整，\n投影可能离开支撑区域。', 29)
    text(d, (60, 732), '静态近似示意；不能仅凭此图判断动态行走是否稳定。', 26)
    im.save(out/'support.png')

    im, d = canvas('图 2-1  外壳之下，是连接关系')
    box(d, (450, 165, 750, 275), '躯干')
    for rect, value in [((70, 425, 370, 550), '左腿支链'),
                         ((450, 425, 750, 550), '头颈支链'),
                         ((830, 425, 1130, 550), '右腿支链')]:
        arrow(d, (600, 275), ((rect[0]+rect[2])/2, 420))
        box(d, rect, value)
    text(d, (100, 620), '沿每条支链继续描述：关节轴、连接位置、质量与运动范围。', 30)
    text(d, (60, 732), '概念关系图；省略具体关节，不是制造或接线图。', 26)
    im.save(out/'body-tree.png')

    im, d = canvas('图 3-1  训练与运行，是两件相连的事')
    text(d, (70, 165), '训练：评价结果，并更新策略', 34)
    for rect, label in [((60, 260, 320, 395), '策略产生动作'),
                         ((460, 260, 720, 395), '仿真产生结果'),
                         ((860, 260, 1140, 395), '算法更新策略')]:
        box(d, rect, label, 29)
    arrow(d, (325, 327), (450, 327))
    arrow(d, (725, 327), (850, 327))
    d.line((1000, 400, 1000, 440, 190, 440, 190, 402), fill=INK, width=4)
    arrow(d, (190, 440), (190, 402))
    text(d, (70, 505), '运行：使用选定策略，持续计算动作', 34)
    box(d, (60, 585, 320, 700), '当前观测')
    box(d, (460, 585, 720, 700), '选定策略')
    box(d, (860, 585, 1140, 700), '动作输出')
    arrow(d, (325, 642), (450, 642))
    arrow(d, (725, 642), (850, 642))
    text(d, (60, 745), '运行时持续读入新状态，不表示每一步都在更新网络参数。', 25)
    im.save(out/'training-runtime.png')

    im, d = canvas('图 4-1  换一颗舵机，需要回答四个问题')
    box(d, (80, 190, 550, 365), '机械\n孔位、舵盘与活动空间')
    box(d, (650, 190, 1120, 365), '电气\n电压、电源与连接针序')
    box(d, (80, 475, 550, 650), '通信\n协议、单位与反馈含义')
    box(d, (650, 475, 1120, 650), '动态\n质量、响应与策略验证')
    arrow(d, (560, 278), (635, 278))
    arrow(d, (885, 375), (885, 460))
    arrow(d, (635, 562), (565, 562))
    text(d, (60, 735), '外形相近只是一个线索，不是四层兼容的结论。', 27)
    im.save(out/'compatibility.png')

    im, d = canvas('图 5-1  三种位置含义，不要都叫零')
    for y, label, detail in [(180, '编码器基准', '设备读数从哪里开始'),
                              (355, '模型零角', '机械参考姿态如何定义'),
                              (530, '站立姿态', '站稳时各关节采用什么角度')]:
        box(d, (70, y, 400, y+125), label)
        arrow(d, (415, y+62), (545, y+62))
        text(d, (580, y+39), detail, 29)
    text(d, (60, 735), '标定建立它们的对应；站立不要求每个关节角度都为零。', 27)
    im.save(out/'three-zeros.png')

    im = Image.new('RGB', (1200, 1800), PAPER)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1200, 35), fill=ACCENT)
    text(d, (110, 150), 'MICRODUCK', 45, ACCENT)
    text(d, (100, 315), '让小鸭子\n迈出第一步', 108)
    text(d, (110, 695), '从认识 Microduck 到理解、\n制作与训练双足机器人', 39)
    for x,y,angle in [(345,1050,-1),(665,1230,1)]:
        d.rounded_rectangle((x,y,x+155,y+260), 65, fill=PALE, outline=INK, width=7)
        d.ellipse((x+55,y+80,x+95,y+120), fill=ACCENT)
    text(d, (110, 1530), '全章试读初稿  ·  v0.1.1', 32, ACCENT)
    text(d, (110, 1610), 'OpenMicroDuck 书稿项目', 35)
    text(d, (110, 1680), '非官方作品  /  2026', 26)
    im.save(out/'cover.png')
    print('Created 5 original conceptual figures and typographic cover.')


if __name__ == '__main__':
    main()
