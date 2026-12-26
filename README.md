# Taktcore ERP

Taktcore 的 ERPNext 自定义应用，挂在官方 ERPNext v16 上面跑，不改核心代码。
在 ERPNext 全套功能之上，增加床垫厂专用的品质检验单（Mattress Quality Check）。

## 本地 Docker 里安装（配合 pwd.yml）

ERPNext 本地装好并能打开 localhost:8080 后，在 pwd.yml 所在文件夹开 PowerShell：

```
docker compose -f pwd.yml exec backend bench get-app https://github.com/mnw01/taktcore-erp --branch main
docker compose -f pwd.yml exec backend bench --site frontend install-app taktcore_erp
docker compose -f pwd.yml restart backend queue-short queue-long scheduler websocket
```

刷新浏览器，左边模块列表里会出现 Taktcore ERP，点进去就能新建床垫品质检验单。

## 改代码后更新

改完 push 到 GitHub 后，在本地执行：

```
docker compose -f pwd.yml exec backend bench update --apps taktcore_erp
```

## 说明

- 核心 ERPNext 用官方镜像，升级跟官方走；自己的功能全在这个仓库里。
- 给客户交付时，这个应用打包进自定义 Docker 镜像，服务器拉新镜像即更新。
