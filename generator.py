import json

class IdeaGenerator:
    """基于热门叙事的创意生成引擎"""
    def __init__(self, narratives):
        self.narratives = narratives

    def generate_content_ideas(self):
        """为每个检测到的叙事生成推文和项目创意"""
        ideas = []
        for n in self.narratives:
            keyword = n["narrative"].title()
            
            # 根据关键词（叙事）生成对应的创意
            ideas.append({
                "narrative": keyword,
                "tweet_template": f"🚀 Is {keyword} the next meta for Solana in 2026? 🧵👇",
                "project_concept": f"Building an autonomous infrastructure for {keyword} integrations.",
                "market_sentiment": "Bullish / Rising Interest"
            })
            
        return ideas

if __name__ == "__main__":
    # 模拟输入来自侦测器的数据
    mock_trends = [
        {"narrative": "AI Agents", "score": 0.45},
        {"narrative": "Agentic Wallets", "score": 0.38}
    ]
    
    generator = IdeaGenerator(mock_trends)
    suggestions = generator.generate_content_ideas()
    print("💡 Generated AI Ideas for your next project:")
    print(json.dumps(suggestions, indent=2, ensure_ascii=False))
