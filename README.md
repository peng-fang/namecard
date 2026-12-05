# Peng Fang · 个人电子名片

<p align="center"><strong>学生 / 程序员 / 连续创业者 / 技术爱好者与极客</strong></p>

<p align="center">
  <a href="https://peng-fang.github.io/namecard/">
    <img src="public/og-cover.png" alt="点击打开 Peng Fang 的在线名片" width="100%" />
  </a>
</p>

<p align="center">
  <a href="https://peng-fang.github.io/namecard/"><strong>🌐 点击打开在线名片 →</strong></a>
</p>

<p align="center"><code>https://peng-fang.github.io/namecard/</code></p>

---

## 这张名片能做什么

- **一键保存**：页面顶部或名片卡上的「保存名片 / 保存到通讯录」会下载 `.vcf`，iPhone、Android 和电脑通讯录都能直接导入。
- **扫码打开**：联系区内置二维码，面对面交换联系方式时扫一下即可。
- **一键分享**：移动端调用系统分享面板，桌面端自动复制名片链接。
- **三种主题**：苹果白、深空黑、极光蓝，自动记住访问者的偏好。
- **完整履历**：四种身份轮播、成长时间线、技术项目与技能栈。
- **分享有封面**：配置了 Open Graph / Twitter Card，发到微信、Telegram、X 等平台会显示定制名片封面。
- **轻量**：插画全部转为 WebP，首屏资源约 400 KB，不依赖 Google Fonts 等境外字体服务。

## 在线地址

| 入口 | 地址 |
| --- | --- |
| 电子名片 | <https://peng-fang.github.io/namecard/> |
| GitHub 仓库 | <https://github.com/peng-fang/namecard> |

如果页面暂时无法打开，请到仓库 **Settings → Pages → Build and deployment**，把 **Source** 设为 **GitHub Actions**，然后重新运行 `Deploy to GitHub Pages` workflow。

## 名片预览

![名片联系区与二维码](docs/contact-card.png)

## 本地运行

```bash
npm install
npm run dev
```

## 构建

```bash
npm run build
```

构建产物在 `dist/`。推送到 `main` 后，GitHub Actions 会自动构建并发布到 GitHub Pages。

## 更新名片素材

插画源文件放在 `design/illustrations/`（不会部署）。修改后重新生成 WebP、二维码、分享封面、图标和 vCard：

```bash
python tools/build_assets.py
```

## 目录

```text
index.html                 线上名片入口（静态页面）
src/styles.css             全部样式与三套主题
src/App.tsx                早期 React 版本源码（当前构建不打包）
public/                    部署到站点根目录的资源
  images/*.webp            压缩后的身份插画
  namecard-qr.svg          名片二维码
  og-cover.png             社交分享封面
  peng-fang.vcf            可下载的电子名片
design/illustrations/      插画源文件
tools/build_assets.py      素材生成脚本
.github/workflows/deploy.yml  GitHub Pages 自动部署
```

> 当前线上入口是根目录的 `index.html`，Vite 会把它构建为零运行时框架的静态页面；`src/` 中保留了一套早期 React 版本源码，便于后续迁移复用。
