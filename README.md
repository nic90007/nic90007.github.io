# 读书与游戏小站 (nic90007.github.io)

个人「读书图解 × 独立 H5 小游戏」统一总主页，由 **GitHub Pages** 托管，采用 **`catalog.json` 数据驱动架构**——后续每次在 GitHub 发布新游戏或新读书内容时，只需更新 `catalog.json` 并推送，主页统计数字、卡片网格、详细介绍与跳转链接即会自动同步更新！

## 当前收录

- **图书解说（4 部 / 194 页图解）**：《炼金时代》《隐秘的生物》《土豆姐和她的提示词》《幽默哲学手册》
- **小游戏（5 款）**：
  - [大航海纪元：蔚蓝星海](https://nic90007.github.io/age-of-sail-h5/)（NASA 卫星海图・航海 RPG）
  - [雷神战机：苍穹觉醒](https://nic90007.github.io/thunder-striker-h5/)（5 大主题关卡・飞行射击）
  - [经典俄罗斯方块 · 怀旧升级版](https://nic90007.github.io/classic-tetris-h5/)（经典高对比・升级祝福）
  - 三国塔防 · 烽火守城（原站精选）
  - 叠叠消（原站精选）

## 后续新增游戏或读书

```bash
python3 scripts/add_entry.py game --id xxx --title "游戏名" --description "简介" --intro "详细介绍" --play-url "https://nic90007.github.io/xxx/" --repo-url "https://github.com/nic90007/xxx"
git add catalog.json && git commit -m "feat: add xxx to hub" && git push
```
