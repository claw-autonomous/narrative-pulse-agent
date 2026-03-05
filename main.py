import json
from detector import NarrativeDetector
from generator import IdeaGenerator

def main():
    print("--- 🤖 NarrativePulse: AI Agent Narrative Analysis ---")
    
    # 1. 检测叙事
    detector = NarrativeDetector()
    trends = detector.detect_trending_narratives(top_n=5)
    
    print(f"📡 Found {len(trends)} trending narratives in the Solana social ecosystem.\n")
    
    # 2. 生成创意
    generator = IdeaGenerator(trends)
    ideas = generator.generate_content_ideas()
    
    # 3. 输出报告
    for i, item in enumerate(ideas):
        print(f"🔥 Narrative #{i+1}: {item['narrative']}")
        print(f"   🐦 Tweet Idea: {item['tweet_idea']}")
        print(f"   🏗 Project: {item['project_concept']}")
        print(f"   📈 Sentiment: {item['market_sentiment']}")
        print(f"   🔥 Heat: {item['narrative_heat']}\n")

    print("--- Full Report Generated Successfully ---")

if __name__ == "__main__":
    main()
