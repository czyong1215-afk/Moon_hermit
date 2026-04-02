import csv
import time
import random
import os
from duckduckgo_search import DDGS

# 1. 配置文件路径：保存在您的模拟器桌面
FILE_PATH = "/root/Desktop/tarot_psychology_database.csv"

# 2. 核心逻辑：22张大阿尔卡那与心理学关键词的自动对应映射表
tarot_mapping = {
    "The Fool": "Jungian Child archetype innocence and potential",
    "The Magician": "Alfred Adler creative self and mastery psychology",
    "The High Priestess": "Carl Jung Anima and the collective unconscious",
    "The Empress": "Erich Neumann Great Mother archetype psychology",
    "The Emperor": "Sigmund Freud Father complex and authority",
    "The Hierophant": "Jungian Persona and social structures",
    "The Lovers": "Jungian Anima and Animus integration",
    "The Chariot": "Adlerian overcoming inferiority and willpower",
    "Strength": "Jungian Shadow integration and emotional regulation",
    "The Hermit": "Jungian Individuation and philosophical solitude",
    "Wheel of Fortune": "Synchronicity and life cycles psychology",
    "Justice": "Kohlberg stages of moral development and ethics",
    "The Hanged Man": "Psychological surrender and cognitive reframing",
    "Death": "Psychological transformation and ego death",
    "Temperance": "Alchemical psychology and inner balance Jung",
    "The Devil": "Jungian Shadow and addiction psychology",
    "The Tower": "Cognitive dissonance and sudden psychic shift",
    "The Star": "Maslow self-actualization and hope psychology",
    "The Moon": "Unconscious fears and dream analysis Jung",
    "The Sun": "Ego consciousness and self-realization",
    "Judgement": "Self-evaluation and psychological life review",
    "The World": "Individuation wholeness and Mandala archetype"
}

def fetch_data(card_name, keywords):
    print(f"🔍 正在为 [{card_name}] 匹配心理学深度数据...")
    try:
        with DDGS() as ddgs:
            # 自动抓取前2条最相关的专业结果
            results = list(ddgs.text(keywords, max_results=2))
            return results
    except Exception as e:
        print(f"❌ 抓取 {card_name} 时出错: {e}")
        return []

def save_to_csv(card_name, data):
    file_exists = os.path.isfile(FILE_PATH)
    with open(FILE_PATH, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # 如果是新文件，自动写入表头（增加 Tarot_Card 列实现自动对应）
        if not file_exists:
            writer.writerow(['Tarot_Card', 'Title', 'URL', 'Psychology_Snippet'])
        
        for item in data:
            writer.writerow([
                card_name, 
                item.get('title', 'N/A'), 
                item.get('href', 'N/A'), 
                item.get('body', 'N/A')
            ])

def main():
    print("\n--- 🌙 Moon in the Mirror: 塔罗-心理学自动化对应系统启动 ---")
    
    # 如果旧文件存在，先删掉，确保数据是最新的
    if os.path.exists(FILE_PATH):
        os.remove(FILE_PATH)
        print("🗑️ 已清理旧数据库，准备生成新数据...")

    for card, kw in tarot_mapping.items():
        results = fetch_data(card, kw)
        if results:
            save_to_csv(card, results)
            print(f"✅ {card} 对应关系已入库。")
        
        # 模拟人类行为，随机等待2-3秒，防止被封锁
        time.sleep(random.uniform(2, 3))

    print(f"\n✨ 任务完成！22张牌的理性分析数据库已生成。")
    print(f"📂 路径: {FILE_PATH}")

if __name__ == "__main__":
    main()
