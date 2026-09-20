# 图片来源与出版状态

用户于本轮明确允许采用社区照片和装配图。已据来源项目明示的 CC BY-NC-SA 4.0 条件将下列图片加入非商业研究书稿。图片保持原样，未裁切、改字或抹去署名；添加的图题与原图分开。额外商业授权尚未取得，不能将当前含图版本标记为可直接销售的出版定稿。

## 图 2-2：模型爆炸图

- 来源项目：fanhao375/microduck-replica，作者及贡献者按原始 NOTICE 署名；模型源于 Pollen Robotics/microduck_rl。
- 原文件：[assembly-drawings/06_爆炸图_四分之三.png](https://github.com/fanhao375/microduck-replica/blob/912a685684d9765c54c8296d203caa6de546a0a7/assembly-drawings/06_爆炸图_四分之三.png)。
- 本地文件：`book/assets/community/fanhao375/exploded-view.png`。
- SHA-256：`EE0ECD7492DCFDE418C90F76593A6FA5172B730EABC99F85316AB2D6C5A016D7`。
- 用途：第二章说明结构关系；不引用图中数值作为量产规格或实测。
- 许可：来源 LICENSE 明确覆盖 assembly-drawings，CC BY-NC-SA 4.0；保留该许可，不以书稿原创文字状态覆盖。
- 纸书待办：商业用途授权须覆盖衍生图及上游模型权利；校样检查图中文字大小和灰度可读性。

## 图 4-2：社区改型装机照片

- 来源项目：fanhao375/microduck-replica；原 NOTICE 将 build-log 照片归于项目参与者拍摄并授权，未在所查说明中单列此图摄影者姓名，不擅自推定为仓库拥有者本人。
- 原文件：[build-log/photos/2026-09-13-飞特版装机-正面.jpg](https://github.com/fanhao375/microduck-replica/blob/912a685684d9765c54c8296d203caa6de546a0a7/build-log/photos/2026-09-13-飞特版装机-正面.jpg)。
- 本地文件：`book/assets/community/fanhao375/hd1910-build-front.jpg`。
- SHA-256：`8F75815C0797E651DF9CF600DFBE1BFEF87D82E45B097B4B2DC720D84499DAA6`。
- 用途：第四章说明社区制作路线已有实物形态，不认定完整能力通过。
- 许可：来源 LICENSE 和 NOTICE 明确覆盖 build-log 照片，CC BY-NC-SA 4.0。
- 纸书待办：确认摄影者最终署名及商业出版授权，检查原图印刷尺寸和清晰度。

## 随文件保存的声明

- [原始 LICENSE](../assets/community/fanhao375/LICENSE)
- [原始 NOTICE](../assets/community/fanhao375/NOTICE.md)
- [CC BY-NC-SA 4.0 许可说明](https://creativecommons.org/licenses/by-nc-sa/4.0/)

两个声明均来自同一固定提交并原样保存，因此其中关于整个来源仓库的历史描述不作为本书当前事实背书。它们的 URL 是必须保留的来源和许可信息，不是读者采购清单。电子书打包时必须随采用的图片保留适用声明，不能只打包正文而丢掉署名与许可附件。

未向作者发送授权请求。最终出版授权或替换可以在出版审校阶段处理，无需阻断当前正文写作。

## v0.1.1 原创图与电子书打包

图 1-1、2-1、3-1、4-1、5-1 及文字封面由 `tools/draw_figures.py` 自行绘制，源图保存于 `assets/original/`，不是第三方几何衍生图。生成时使用本机字体渲染，没有嵌入字体文件。

两幅社区图在 EPUB 中保留原始图片字节；HTML 仅转换为同字节的 Base64 内嵌。两个格式都包含原始 LICENSE／NOTICE 文本和固定来源地址。检查脚本比对原始声明与 EPUB 文本、原始图片与 EPUB 资源，防止打包时丢失或改写。
