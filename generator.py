import json
import random

class IdeaGenerator:
    """基于热门叙事的深度创意生成引擎"""
    def __init__(self, narratives):
        self.narratives = narratives
        
        # 预定义的多样化模板库
        self.tweet_templates = [
            "🚀 Is {keyword} the next meta for Solana in 2026? 🧵👇",
            "Why {keyword} will redefine the intersection of AI and Web3 on Solana. A thread:",
            "Just analyzed the latest trends: {keyword} is heating up in the @Solana ecosystem. Here's why you should care:",
            "Autonomous agents meet {keyword}. This is the alpha you've been looking for. 🦾✨",
            "From hype to reality: How {keyword} is building a moated economy on Solana."
        ]
        
        self.project_templates = [
            "Building an autonomous infrastructure for {keyword} integrations.",
            "A decentralized protocol for verifiable {keyword} execution using ZK-proofs.",
            "Agent-first middleware designed to optimize {keyword} flow in the Solana VM.",
            "A predictive analytics dashboard for real-time {keyword} narrative shifts.",
            "Cross-chain liquidity bridge for assets governed by {keyword} AI agents."
        ]

    def generate_content_ideas(self):
        """为每个检测到的叙事生成具有多样性的推文和项目创意"""
        ideas = []
        for n in self.narratives:
            keyword = n["narrative"].title()
            
            # 随机选择模板以增加多样性，避免重复
            tweet = random.choice(self.tweet_templates).format(keyword=keyword)
            project = random.choice(self.project_templates).format(keyword=keyword)
            
            # 根据得分评估情绪
            score = n.get("score", 0)
            sentiment = "Bullish / Hyper Growth" if score > 0.3 else "Steady / Growing Interest"
            
            ideas.append({
                "narrative": keyword,
                "tweet_idea": tweet,
                "project_concept": project,
                "market_sentiment": sentiment,
                "narrative_heat": f"{score * 100:.1f}%"
            })
            
        return ideas

if __name__ == "__main__":
    mock_trends = [
        {"narrative": "AI Agents", "score": 0.45},
        {"narrative": "Agentic Wallets", "score": 0.38},
        {"narrative": "DePIN", "score": 0.22}
    ]
    
    generator = IdeaGenerator(mock_trends)
    suggestions = generator.generate_content_ideas()
    print(json.dumps(suggestions, indent=2, ensure_ascii=False))
