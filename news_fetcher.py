#!/usr/bin/env python3
"""
优化的新闻爬虫 - 直接生成包含数据的HTML
"""

import requests
import json
import time
import random
import re
from datetime import datetime
from urllib.parse import urljoin
import html
import feedparser
import os

class NewsFetcher:
    def __init__(self):
        self.user_agents = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36',
        ]

        # 精选的稳定RSS源
        self.news_sources = {
            'BBC': 'https://feeds.bbci.co.uk/news/rss.xml',
            'CNN': 'http://rss.cnn.com/rss/edition.rss',
            'Reuters': 'https://www.reuters.com/arc/outboundfeeds/rss/?outputType=xml',
            'AP News': 'https://apnews.com/apf-topnews.rss',
            'The Guardian': 'https://www.theguardian.com/world/rss',
            'Al Jazeera': 'https://www.aljazeera.com/xml/rss/all.xml',
            'DW News': 'https://rss.dw.com/rdf/rss-en-all',
            'TechCrunch': 'https://techcrunch.com/feed/',
            'NPR': 'https://feeds.npr.org/1001/rss.xml',
            'Bloomberg': 'https://feeds.bloomberg.com/markets/news.rss',
        }

        self.session = requests.Session()

    def _get_headers(self):
        return {'User-Agent': random.choice(self.user_agents)}

    def _clean_text(self, text):
        if not text:
            return ""
        text = html.unescape(text)
        text = re.sub(r'<[^>]+>', '', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()[:300]

    def fetch_rss(self, rss_url, source_name):
        """获取RSS新闻"""
        try:
            print(f"正在获取 {source_name}...")
            response = self.session.get(rss_url, headers=self._get_headers(), timeout=10)

            if response.status_code != 200:
                return []

            feed = feedparser.parse(response.content)
            news_items = []

            for entry in feed.entries[:5]:  # 每个源只取5条
                title = self._clean_text(entry.get('title', ''))
                if not title or len(title) < 10:
                    continue

                # 获取内容
                content = ""
                if hasattr(entry, 'summary'):
                    content = self._clean_text(entry.summary)
                elif hasattr(entry, 'description'):
                    content = self._clean_text(entry.description)

                # 获取时间
                published = ""
                if hasattr(entry, 'published'):
                    published = entry.published
                elif hasattr(entry, 'updated'):
                    published = entry.updated

                # 简化时间格式
                if published:
                    try:
                        if 'T' in published:
                            pub_time = datetime.fromisoformat(published.replace('Z', '+00:00'))
                            published = pub_time.strftime('%H:%M')
                        else:
                            published = published[:25]
                    except:
                        published = published[:25]

                news_items.append({
                    'source': source_name,
                    'title': title[:120],
                    'content': content[:200],
                    'time': published or datetime.now().strftime('%H:%M'),
                    'url': entry.get('link', '#')
                })

            print(f"  ✓ 获取 {len(news_items)} 条")
            return news_items

        except Exception as e:
            print(f"  ✗ 获取失败: {str(e)[:50]}")
            return []

    def get_all_news(self):
        """获取所有新闻"""
        print("=" * 50)
        print("正在获取全球新闻...")
        print("=" * 50)

        all_news = {}
        total_items = 0

        for source_name, rss_url in self.news_sources.items():
            news_items = self.fetch_rss(rss_url, source_name)
            if news_items:
                all_news[source_name] = news_items
                total_items += len(news_items)
            time.sleep(0.5)  # 小延迟避免被封

        # 添加元数据
        all_news['meta'] = {
            'total_sources': len(all_news),
            'total_items': total_items,
            'last_updated': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

        print("=" * 50)
        print(f"获取完成！共 {len(all_news)-1} 个源，{total_items} 条新闻")

        return all_news

    def generate_html_with_data(self, data):
        """生成包含数据的HTML文件"""
        # 读取HTML模板
        with open('news_template.html', 'r', encoding='utf-8') as f:
            html_template = f.read()

        # 生成新闻卡片HTML
        news_cards_html = ""
        all_news = []

        for source_name, items in data.items():
            if source_name == 'meta':
                continue
            all_news.extend(items)

        # 随机打乱顺序显示
        random.shuffle(all_news)

        for i, news in enumerate(all_news[:50]):  # 最多显示50条
            news_cards_html += f"""
            <div class="news-card">
                <div class="card-header">
                    <span class="source-badge">{news['source']}</span>
                    <span class="news-time">{news['time']}</span>
                </div>
                <h3 class="news-title">{news['title']}</h3>
                <p class="news-content">{news['content']}</p>
                <div class="card-footer">
                    <span>#{i+1}</span>
                    <a href="{news['url']}" target="_blank" class="read-more">阅读原文 →</a>
                </div>
            </div>
            """

        # 替换模板中的占位符
        html_content = html_template.replace('<!-- NEWS_CARDS -->', news_cards_html)
        html_content = html_content.replace('<!-- LAST_UPDATED -->', data['meta']['last_updated'])
        html_content = html_content.replace('<!-- TOTAL_ITEMS -->', str(data['meta']['total_items']))
        html_content = html_content.replace('<!-- TOTAL_SOURCES -->', str(data['meta']['total_sources']))

        # 保存HTML文件
        with open('news.html', 'w', encoding='utf-8') as f:
            f.write(html_content)

        print("✓ HTML文件已生成: news.html")

    def save_json(self, data, filename="news.json"):
        """保存JSON文件"""
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"✓ JSON文件已保存: {filename}")

def main():
    """主函数"""
    print("全球新闻聚合器")
    print("=" * 30)

    fetcher = NewsFetcher()

    # 获取新闻
    news_data = fetcher.get_all_news()

    if not news_data or len(news_data) <= 1:
        print("错误: 没有获取到新闻数据")
        return

    # 保存JSON
    fetcher.save_json(news_data, "news.json")

    # 生成HTML
    fetcher.generate_html_with_data(news_data)

    print("\n完成！")
    print("打开 news.html 查看结果")

if __name__ == "__main__":
    main()