import asyncio
import re
from pathlib import Path
from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
from crawl4ai.deep_crawling import BFSDeepCrawlStrategy
from crawl4ai.deep_crawling.filters import FilterChain, URLPatternFilter

def sanitize_filename(url: str) -> str:
    """URLをファイル名として安全な形式に変換する"""
    # http(s):// を消して、記号をアンダースコアに置換
    name = re.sub(r'^https?://', '', url)
    name = re.sub(r'[^\w\-.]', '_', name)
    return name[:100]  # 長すぎるとOSに怒られるからカット

async def main():
    # 1. 保存先のディレクトリを作成
    output_dir = Path("output")
    output_dir.mkdir(exist_ok=True)

    url_filter = FilterChain([
        URLPatternFilter(patterns=["*filter_string*"])
    ])

    strategy = BFSDeepCrawlStrategy(
        max_depth=5,
        max_pages=100,
        filter_chain=url_filter
    )

    config = CrawlerRunConfig(
        deep_crawl_strategy=strategy,
        cache_mode="BYPASS"
    )

    async with AsyncWebCrawler() as crawler:
        print("🚀 クロールと保存を開始...")
        results = await crawler.arun(url="https://www.test/index.html", config=config)
        
        for i, result in enumerate(results):
            if result.success:
                # 安全なファイル名を生成
                filename = f"{i:03d}_{sanitize_filename(result.url)}.md"
                file_path = output_dir / filename
                
                # マークダウンを書き込み
                file_path.write_text(result.markdown, encoding="utf-8")
                print(f"✅ Saved: {file_path}")
            else:
                print(f"❌ Failed: {result.url} - {result.error_message}")

    print(f"\n完了だ！ '{output_dir}' フォルダを確認して")

if __name__ == "__main__":
    asyncio.run(main())
