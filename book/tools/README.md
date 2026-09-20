# 电子书构建与检查

在仓库根目录执行。建议使用独立 Python 虚拟环境，以免与机器人训练环境混用：

```text
python -m pip install -r book/tools/requirements.txt
python book/tools/build_book.py
python book/tools/check_book.py
python book/examples/intent_lab.py
```

`build_book.py` 从 `edition.json` 的顺序读取 `manuscript/`，将图片打包进 EPUB、内嵌进 HTML，并把社区原始 LICENSE／NOTICE 放入素材声明。不会联网、调用机器人或运行书中代码。输出到 `book/dist/`，固定文件名与 ZIP 时间戳支持重复构建比较。修改正文后必须重新构建，不直接编辑产物。

图片已在仓库中。只有重新绘制原创图时才运行：

```text
python book/tools/draw_figures.py --font C:/Windows/Fonts/msyh.ttc
```

也可指定另一份本地中文字体；不同字体可能改变排版，需要重新目视检查。程序不分发字体文件。

## 检查范围

`check_book.py` 独立检查母稿清单、章节顺序、正文 URL、ZIP 首项、XML、OPF 清单、阅读顺序、导航、图片替代文字、资源存在、正文段落保留、完整素材声明、HTML 锚点及产物哈希。它还核对附录中完整示例与实际程序一致。

EPUB 标准校验另使用 W3C EPUBCheck。本轮使用 5.4.0；从官方 `w3c/epubcheck` 发布页取得，解压在临时工具目录，未提交二进制工具。命令形式：

```text
java -jar epubcheck.jar book/dist/microduck-first-steps-v0.1.1.epub
```

还需在浏览器检查 HTML 中的目录跳转、图片加载、正文和窄屏溢出。EPUBCheck 通过不等于所有阅读器已测试，也不等于机器人实验已通过。

构建规范参考：[W3C EPUB 规范](https://www.w3.org/TR/epub-33/)；校验工具：[W3C EPUBCheck](https://github.com/w3c/epubcheck)。这些是编辑工具资料，不进入元件清单。
