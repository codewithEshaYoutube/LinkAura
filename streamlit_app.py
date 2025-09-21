import streamlit as st
import json
import time
import random
from datetime import datetime, timedelta
from dataclasses import dataclass
from typing import List, Dict, Any
import pandas as pd
from io import BytesIO
import base64

# Configure page
st.set_page_config(
    page_title="🤖 LinkAura - AI LinkedIn Growth System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .agent-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        margin-left: 2rem;
    }
    .bot-message {
        background-color: #f5f5f5;
        margin-right: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 8px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

@dataclass
class ProfileSnapshot:
    name: str
    headline: str
    niche: str
    strengths: List[str]
    gaps: List[str]
    follower_count: int
    engagement_rate: float
    content_style: str

@dataclass
class ContentStrategy:
    timeline: str
    posts_per_week: int
    themes: List[str]
    engagement_flow: str
    goal: str

@dataclass
class PostDraft:
    title: str
    content: str
    hashtags: List[str]
    call_to_action: str
    post_type: str

class ProfileAnalyzerAgent:
    def analyze_profile(self, url: str) -> ProfileSnapshot:
        # Simulate profile analysis
        time.sleep(2)
        
        sample_profiles = {
            "tech_founder": ProfileSnapshot(
                name="Alex Johnson",
                headline="AI Startup Founder | Building the Future of Work",
                niche="AI & Startup Leadership",
                strengths=["Technical expertise", "Vision", "Network"],
                gaps=["Personal stories", "Industry insights", "Thought leadership"],
                follower_count=random.randint(500, 5000),
                engagement_rate=random.uniform(2.0, 8.0),
                content_style="Professional with occasional personal touch"
            ),
            "job_seeker": ProfileSnapshot(
                name="Sarah Chen",
                headline="Software Engineer | Seeking New Opportunities",
                niche="Software Development",
                strengths=["Technical skills", "Project showcases"],
                gaps=["Personal branding", "Industry networking", "Thought leadership"],
                follower_count=random.randint(100, 1000),
                engagement_rate=random.uniform(1.0, 4.0),
                content_style="Technical and straightforward"
            )
        }
        
        # Return a random profile for demo
        return random.choice(list(sample_profiles.values()))

class ContentStrategistAgent:
    def create_strategy(self, profile: ProfileSnapshot, goal: str, timeline: str, tone: str) -> ContentStrategy:
        time.sleep(1.5)
        
        strategies = {
            "job_hunting": {
                "weekly": ContentStrategy(
                    timeline="weekly",
                    posts_per_week=4,
                    themes=["Project showcases", "Skills development", "Industry insights", "Professional journey"],
                    engagement_flow="Morning posts for visibility, engage with industry leaders",
                    goal=goal
                ),
                "monthly": ContentStrategy(
                    timeline="monthly",
                    posts_per_week=3,
                    themes=["Career milestones", "Learning journey", "Industry trends", "Network building"],
                    engagement_flow="Consistent posting schedule, active commenting on relevant posts",
                    goal=goal
                )
            },
            "thought_leadership": {
                "weekly": ContentStrategy(
                    timeline="weekly",
                    posts_per_week=5,
                    themes=["Industry insights", "Future predictions", "Case studies", "Personal philosophy", "Community building"],
                    engagement_flow="Daily engagement, lead discussions, share perspectives",
                    goal=goal
                ),
                "monthly": ContentStrategy(
                    timeline="monthly",
                    posts_per_week=4,
                    themes=["Deep industry analysis", "Trend predictions", "Leadership lessons", "Innovation spotlights"],
                    engagement_flow="Quality over quantity, meaningful interactions",
                    goal=goal
                )
            }
        }
        
        return strategies.get(goal, strategies["job_hunting"])[timeline]

class PostWriterAgent:
    def generate_posts(self, strategy: ContentStrategy, tone: str, profile: ProfileSnapshot) -> List[PostDraft]:
        time.sleep(2)
        
        post_templates = {
            "professional": [
                {
                    "title": "Industry Insight",
                    "content": f"The {profile.niche} landscape is evolving rapidly. Here are 3 key trends I'm watching:\n\n1. [Trend 1] - This will impact how we approach [specific area]\n2. [Trend 2] - Companies that adapt early will have a competitive edge\n3. [Trend 3] - The future of work is changing\n\nWhat trends are you seeing in your field?",
                    "hashtags": ["#Industry", "#Trends", "#Future", f"#{profile.niche.replace(' ', '')}"],
                    "call_to_action": "Share your thoughts in the comments 👇",
                    "post_type": "Industry Insight"
                },
                {
                    "title": "Personal Journey",
                    "content": f"Reflecting on my journey in {profile.niche}...\n\nLast year, I faced a challenge that seemed insurmountable. But here's what I learned:\n\n✅ Every setback is a setup for a comeback\n✅ Your network is your net worth\n✅ Continuous learning is non-negotiable\n\nThe path isn't always linear, but persistence pays off.",
                    "hashtags": ["#Growth", "#Journey", "#Mindset", "#Professional"],
                    "call_to_action": "What's one lesson you've learned recently?",
                    "post_type": "Personal Story"
                }
            ],
            "genz": [
                {
                    "title": "Hot Take",
                    "content": f"Hot take: {profile.niche} is about to get a major glow-up 🔥\n\nHere's the tea:\n• Traditional approaches are becoming obsolete\n• Innovation is happening at lightning speed\n• Those who adapt will thrive, period\n\nNo cap, this is the most exciting time to be in this space.",
                    "hashtags": ["#HotTake", "#Innovation", "#Future", "#NoSkip"],
                    "call_to_action": "Drop your thoughts below 👇 Am I wrong?",
                    "post_type": "Opinion"
                }
            ],
            "witty": [
                {
                    "title": "Humorous Observation",
                    "content": f"Me trying to explain {profile.niche} to my parents:\n\nMe: 'It's like... digital transformation'\nThem: 'So you fix computers?'\nMe: 'Not exactly...'\nThem: 'So you ARE the IT person!'\n\nAnyone else struggle with this? 😂",
                    "hashtags": ["#Humor", "#Relatable", "#Family", "#TechLife"],
                    "call_to_action": "Tag someone who gets it 😂",
                    "post_type": "Humor"
                }
            ]
        }
        
        posts = []
        templates = post_templates.get(tone, post_templates["professional"])
        
        for i in range(strategy.posts_per_week):
            template = random.choice(templates)
            posts.append(PostDraft(**template))
            
        return posts

class EngagementCoachAgent:
    def create_engagement_plan(self, profile: ProfileSnapshot, goal: str) -> Dict[str, Any]:
        time.sleep(1)
        
        plans = {
            "job_hunting": {
                "daily_actions": [
                    "Comment on 5 posts from industry leaders",
                    "Like and share 3 relevant posts",
                    "Connect with 2 people in your target companies",
                    "Engage with posts using target job keywords"
                ],
                "communities": ["Industry groups", "Job seeker networks", "Company pages"],
                "best_times": ["9-11 AM", "1-3 PM", "5-7 PM"],
                "weekly_goals": "50 meaningful interactions, 10 new connections"
            },
            "thought_leadership": {
                "daily_actions": [
                    "Share insights on 3 industry posts",
                    "Start meaningful discussions",
                    "Support other thought leaders' content",
                    "Share valuable resources"
                ],
                "communities": ["Industry forums", "Professional associations", "Expert networks"],
                "best_times": ["8-10 AM", "12-2 PM", "4-6 PM"],
                "weekly_goals": "Lead 3 discussions, mentor 5 professionals"
            }
        }
        
        return plans.get(goal, plans["job_hunting"])

class GrowthAnalystAgent:
    def simulate_growth(self, strategy: ContentStrategy, engagement_plan: Dict, weeks: int = 4) -> Dict[str, Any]:
        time.sleep(1.5)
        
        # Simulate weekly growth metrics
        weekly_data = []
        base_followers = random.randint(500, 2000)
        
        for week in range(1, weeks + 1):
            growth_factor = random.uniform(0.05, 0.15)  # 5-15% weekly growth
            new_followers = int(base_followers * growth_factor)
            base_followers += new_followers
            
            weekly_data.append({
                "Week": week,
                "Followers": base_followers,
                "New_Followers": new_followers,
                "Post_Views": random.randint(1000, 5000),
                "Engagement_Rate": round(random.uniform(3.0, 12.0), 1),
                "Comments": random.randint(20, 100),
                "Shares": random.randint(10, 50)
            })
        
        return {
            "weekly_data": weekly_data,
            "total_growth": base_followers - (base_followers - sum([w["New_Followers"] for w in weekly_data])),
            "avg_engagement": round(sum([w["Engagement_Rate"] for w in weekly_data]) / len(weekly_data), 1),
            "projected_6_month": base_followers * 3  # Optimistic projection
        }

class LinkAuraChatbot:
    def __init__(self):
        self.profile_analyzer = ProfileAnalyzerAgent()
        self.content_strategist = ContentStrategistAgent()
        self.post_writer = PostWriterAgent()
        self.engagement_coach = EngagementCoachAgent()
        self.growth_analyst = GrowthAnalystAgent()
        
        if 'chat_history' not in st.session_state:
            st.session_state.chat_history = []
        if 'current_analysis' not in st.session_state:
            st.session_state.current_analysis = None

    def process_user_input(self, user_input: str, linkedin_url: str = None, goal: str = None, timeline: str = None, tone: str = None):
        if linkedin_url and goal and timeline and tone:
            return self.generate_full_strategy(linkedin_url, goal, timeline, tone)
        else:
            return self.handle_chat_message(user_input)

    def generate_full_strategy(self, url: str, goal: str, timeline: str, tone: str):
        # Step 1: Profile Analysis
        st.write("🔍 **Profile Analyzer Agent** is analyzing your LinkedIn profile...")
        profile = self.profile_analyzer.analyze_profile(url)
        
        # Step 2: Content Strategy
        st.write("📋 **Content Strategist Agent** is creating your personalized strategy...")
        strategy = self.content_strategist.create_strategy(profile, goal, timeline, tone)
        
        # Step 3: Post Generation
        st.write("✍️ **Post Writer Agent** is generating your content drafts...")
        posts = self.post_writer.generate_posts(strategy, tone, profile)
        
        # Step 4: Engagement Plan
        st.write("🤝 **Engagement Coach Agent** is preparing your engagement plan...")
        engagement_plan = self.engagement_coach.create_engagement_plan(profile, goal)
        
        # Step 5: Growth Analysis
        st.write("📈 **Growth Analyst Agent** is simulating your growth potential...")
        growth_data = self.growth_analyst.simulate_growth(strategy, engagement_plan)
        
        # Store results
        st.session_state.current_analysis = {
            'profile': profile,
            'strategy': strategy,
            'posts': posts,
            'engagement': engagement_plan,
            'growth': growth_data
        }
        
        return "Analysis complete! Check out your personalized LinkedIn growth strategy below."

    def handle_chat_message(self, message: str):
        responses = [
            "That's a great question! To provide you with a personalized strategy, I'll need your LinkedIn profile URL and preferences.",
            "I understand what you're looking for. Let me help you create a comprehensive LinkedIn growth plan.",
            "Absolutely! I can help you boost your LinkedIn presence. Please provide your profile details in the sidebar.",
            "Perfect! I'm here to help you dominate LinkedIn. Let's get started with your profile analysis."
        ]
        return random.choice(responses)

def main():
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🤖 LinkAura: Multi-Agent AI System</h1>
        <p>AI-Powered LinkedIn Growth Strategy & Content Creation</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize chatbot
    chatbot = LinkAuraChatbot()
    
    # Sidebar for inputs
    with st.sidebar:
        st.header("🔧 Configuration")
        
        linkedin_url = st.text_input("LinkedIn Profile URL", placeholder="https://linkedin.com/in/yourprofile")
        
        col1, col2 = st.columns(2)
        with col1:
            timeline = st.selectbox("📅 Timeline", ["weekly", "monthly"])
            tone = st.selectbox("🎵 Tone", ["professional", "genz", "witty", "authoritative"])
        
        with col2:
            goal = st.selectbox("🎯 Goal", ["job_hunting", "thought_leadership", "founder_branding", "visibility"])
        
        if st.button("🚀 Generate Strategy", type="primary"):
            if linkedin_url:
                with st.spinner("AI Agents are working their magic..."):
                    result = chatbot.generate_full_strategy(linkedin_url, goal, timeline, tone)
                st.success(result)
            else:
                st.error("Please provide your LinkedIn profile URL")
        
        st.divider()
        st.header("💬 Chat with AI")
        
        chat_input = st.text_input("Ask me anything about LinkedIn growth:", key="chat_input")
        if st.button("Send") and chat_input:
            response = chatbot.handle_chat_message(chat_input)
            st.session_state.chat_history.append({"user": chat_input, "bot": response})
    
    # Main content area
    if st.session_state.current_analysis:
        analysis = st.session_state.current_analysis
        
        # Profile Overview
        st.header("👤 Profile Analysis")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{analysis['profile'].follower_count}</h3>
                <p>Current Followers</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{analysis['profile'].engagement_rate:.1f}%</h3>
                <p>Engagement Rate</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{analysis['strategy'].posts_per_week}</h3>
                <p>Posts/Week</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{analysis['growth']['projected_6_month']:,}</h3>
                <p>6-Month Goal</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Content Strategy
        st.header("📋 Content Strategy")
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎯 Strategy Overview")
            st.write(f"**Timeline:** {analysis['strategy'].timeline.title()}")
            st.write(f"**Posts per week:** {analysis['strategy'].posts_per_week}")
            st.write(f"**Focus:** {analysis['strategy'].goal.replace('_', ' ').title()}")
            
            st.subheader("🏷️ Content Themes")
            for theme in analysis['strategy'].themes:
                st.write(f"• {theme}")
        
        with col2:
            st.subheader("💪 Profile Strengths")
            for strength in analysis['profile'].strengths:
                st.write(f"✅ {strength}")
            
            st.subheader("🔧 Areas to Improve")
            for gap in analysis['profile'].gaps:
                st.write(f"📈 {gap}")
        
        # Generated Posts
        st.header("✍️ Ready-to-Post Content")
        
        for i, post in enumerate(analysis['posts'], 1):
            with st.expander(f"📝 Post {i}: {post.title}"):
                st.write("**Content:**")
                st.write(post.content)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write("**Hashtags:**")
                    st.write(" ".join([f"`{tag}`" for tag in post.hashtags]))
                
                with col2:
                    st.write("**Call to Action:**")
                    st.write(post.call_to_action)
                
                if st.button(f"Copy Post {i}", key=f"copy_{i}"):
                    full_post = f"{post.content}\n\n{' '.join(post.hashtags)}\n\n{post.call_to_action}"
                    st.text_area("Copy this content:", full_post, key=f"copy_area_{i}")
        
        # Engagement Plan
        st.header("🤝 Engagement Strategy")
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📅 Daily Actions")
            for action in analysis['engagement']['daily_actions']:
                st.write(f"• {action}")
            
            st.subheader("⏰ Best Posting Times")
            for time_slot in analysis['engagement']['best_times']:
                st.write(f"• {time_slot}")
        
        with col2:
            st.subheader("👥 Communities to Engage")
            for community in analysis['engagement']['communities']:
                st.write(f"• {community}")
            
            st.subheader("🎯 Weekly Goals")
            st.write(analysis['engagement']['weekly_goals'])
        
        # Growth Projections
        st.header("📈 Growth Projections")
        
        df = pd.DataFrame(analysis['growth']['weekly_data'])
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("👥 Follower Growth")
            st.line_chart(df.set_index('Week')['Followers'])
        
        with col2:
            st.subheader("📊 Engagement Rate")
            st.line_chart(df.set_index('Week')['Engagement_Rate'])
        
        # Growth metrics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total New Followers", f"+{analysis['growth']['total_growth']}")
        with col2:
            st.metric("Avg Engagement Rate", f"{analysis['growth']['avg_engagement']}%")
        with col3:
            st.metric("6-Month Projection", f"{analysis['growth']['projected_6_month']:,} followers")
        
        # Download Report
        if st.button("📄 Download Growth Report"):
            # Create a simple text report
            report = f"""
LinkAura Growth Strategy Report
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

PROFILE OVERVIEW:
- Name: {analysis['profile'].name}
- Current Followers: {analysis['profile'].follower_count}
- Engagement Rate: {analysis['profile'].engagement_rate:.1f}%
- Niche: {analysis['profile'].niche}

STRATEGY:
- Timeline: {analysis['strategy'].timeline}
- Posts per week: {analysis['strategy'].posts_per_week}
- Goal: {analysis['strategy'].goal}

CONTENT THEMES:
{chr(10).join([f"- {theme}" for theme in analysis['strategy'].themes])}

GROWTH PROJECTIONS:
- 4-week growth: +{analysis['growth']['total_growth']} followers
- Average engagement: {analysis['growth']['avg_engagement']}%
- 6-month goal: {analysis['growth']['projected_6_month']:,} followers

This report was generated by LinkAura AI System.
            """
            
            st.download_button(
                label="Download Report",
                data=report,
                file_name=f"linkaura_report_{datetime.now().strftime('%Y%m%d')}.txt",
                mime="text/plain"
            )
    
    else:
        # Welcome screen
        st.header("🚀 Welcome to LinkAura!")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="agent-card">
                <h3>🔍 Profile Analyzer</h3>
                <p>Analyzes your LinkedIn profile to identify strengths, gaps, and positioning opportunities.</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="agent-card">
                <h3>📈 Growth Analyst</h3>
                <p>Simulates growth outcomes and provides detailed performance projections.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="agent-card">
                <h3>📋 Content Strategist</h3>
                <p>Creates personalized content strategies based on your goals and timeline.</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("""
            <div class="agent-card">
                <h3>🤝 Engagement Coach</h3>
                <p>Provides targeted engagement strategies to maximize your network growth.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="agent-card">
                <h3>✍️ Post Writer</h3>
                <p>Generates ready-to-post content with hooks, hashtags, and call-to-actions.</p>
            </div>
            """, unsafe_allow_html=True)
        
        st.info("👈 Get started by entering your LinkedIn profile URL and preferences in the sidebar!")
    
    # Chat History
    if st.session_state.chat_history:
        st.header("💬 Chat History")
        for chat in st.session_state.chat_history[-5:]:  # Show last 5 messages
            st.markdown(f"""
            <div class="chat-message user-message">
                <strong>You:</strong> {chat['user']}
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"""
            <div class="chat-message bot-message">
                <strong>LinkAura:</strong> {chat['bot']}
            </div>
            """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
