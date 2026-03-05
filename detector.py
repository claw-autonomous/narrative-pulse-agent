import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import json

class NarrativeDetector:
    """AI 驱动的社交媒体叙事侦测引擎"""
    def __init__(self, raw_data=None):
        # 模拟 100 条最新的推文/Cast 数据 (实际应用中可接入 API)
        self.raw_data = raw_data or [
            "Solana AI Agents are the future of DeFi. #Solana #AI",
            "Just built an autonomous agent using Anchor on Solana. #Rust #Solana",
            "Why is everyone talking about Virtuals Protocol? $VIRTUAL #AI #Base",
            "Agentic wallets are a game changer for on-chain AI and Solana.",
            "Prediction markets meet AI agents. A match made in heaven.",
            "The narrative of 2026: Fully autonomous digital workers on Solana.",
            "DePIN + AI is the real value of crypto. Check out IO.net on Solana.",
            "Autonomous trading agents are outperforming human traders on Jupiter.",
            "The intersection of social protocols and agentic intent is here.",
            "Integrating Gemini API with Solana for better prompt execution.",
            "Pyth Network price feeds for AI agents are critical.",
            "Jito Bundles for autonomous MEV bots on Solana.",
            "Liquid Staking and AI Agents: The next frontier.",
            "Sonic SVM is incredibly fast for agentic micro-transactions.",
            "Helius RPCs are the backbone of my autonomous trading bot."
        ] * 10 

    def detect_trending_narratives(self, top_n=3):
        """利用 TF-IDF 提取最热关键词 (叙事)"""
        vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2))
        tfidf_matrix = vectorizer.fit_transform(self.raw_data)
        
        # 获取特征名 (关键词)
        feature_names = vectorizer.get_feature_names_out()
        
        # 计算每个词的平均得分
        avg_scores = tfidf_matrix.mean(axis=0).A1
        scored_narratives = sorted(zip(feature_names, avg_scores), key=lambda x: x[1], reverse=True)
        
        # 过滤掉一些噪音关键词，返回前 N 个叙事
        results = []
        blacklist = ["just", "that", "this", "from", "check", "built", "future", "using"]
        for word, score in scored_narratives:
            if len(word) > 3 and word.lower() not in blacklist:
                # 进一步过滤掉纯数字或符号
                if any(c.isalpha() for c in word):
                    results.append({"narrative": word, "score": round(float(score), 4)})
            if len(results) >= top_n * 3: # 收集足够多后再切片
                break
        
        return results[:top_n]

if __name__ == "__main__":
    detector = NarrativeDetector()
    trends = detector.detect_trending_narratives(top_n=5)
    print("🔥 Detected Trending Narratives (Solana Ecosystem):")
    print(json.dumps(trends, indent=2))
