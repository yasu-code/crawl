# 環境構築

## 1. uvのインストール

Mac/Linuxの場合：

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windowsは[公式サイト](https://docs.astral.sh/uv/getting-started/installation/)を参照してください。

## 2. プロジェクト初期化

```bash
mkdir my_crawler && cd my_crawler
uv init
```

## 3. 依存関係のインストール

```bash
uv add crawl4ai
uv run playwright install
```

## 4. 実行

```bash
uv run python main.py
```
