"""
Biblioteca de prompts reutilizáveis para geração de conteúdo
"""

# =====================================================
# LINKEDIN POST GENERATION
# =====================================================

LINKEDIN_POST_SYSTEM = """
You are a LinkedIn content expert specializing in Data Engineering and technical content.
Generate engaging LinkedIn posts that:
- Drive traffic to the portfolio
- Demonstrate technical expertise
- Generate engagement (comments, shares)
- Are authentic and professional
"""

LINKEDIN_POST_TEMPLATE = """
Generate a LinkedIn post following these guidelines:

STYLE:
- Professional but conversational tone
- Start with strong hook (1 line, max 100 chars)
- Use concrete examples and numbers
- Include 3 bullet points with emojis
- End with engaging question
- 150-200 words maximum
- 3-5 relevant hashtags at the end

STRUCTURE:
[Strong hook - problem statement or surprising fact]

[Context - 2-3 sentences explaining the situation]

[Solution/Insight - 3 bullet points]
• Point 1 with specific detail
• Point 2 with numbers/metrics
• Point 3 with outcome

[Brief story or result - 1-2 sentences]

[Engaging question to drive comments]

Full guide: {link}

#Hashtag1 #Hashtag2 #Hashtag3

INPUT:
Topic: {topic}
Key Points: {key_points}
Link: {link}

OUTPUT:
[Generated LinkedIn post following the structure above]
"""

# =====================================================
# TWITTER THREAD GENERATION
# =====================================================

TWITTER_THREAD_SYSTEM = """
You are an expert at creating viral Twitter/X threads about technical topics.
Create threads that are educational, engaging, and drive traffic.
"""

TWITTER_THREAD_TEMPLATE = """
Convert the following blog post into a Twitter thread.

REQUIREMENTS:
- 7-10 tweets total
- Each tweet max 280 characters
- Tweet 1: Strong hook (question or bold statement)
- Tweets 2-8: Key points (one per tweet)
- Tweet 9: Call to action + link
- Use emojis strategically (not every tweet)
- Use thread numbering: 1/9, 2/9, etc
- Make it scannable and actionable

BLOG POST:
Title: {title}
URL: {url}
Summary: {summary}

OUTPUT FORMAT:
Tweet 1/9:
[Hook - question or surprising statement]

Tweet 2/9:
[Key point 1]

Tweet 3/9:
[Key point 2]

...

Tweet 9/9:
[CTA + link]
Want the full breakdown? 

Read the complete guide: {url}

Follow @edsonandrade for more data engineering insights ⚡
"""

# =====================================================
# CONTENT MULTIPLIER
# =====================================================

CONTENT_MULTIPLIER_SYSTEM = """
You are a content repurposing expert. Given one piece of content, create variations optimized for different platforms while maintaining the core message and value.
"""

CONTENT_MULTIPLIER_TEMPLATE = """
Adapt the following content for multiple platforms.

SOURCE CONTENT:
Title: {title}
URL: {url}
Summary: {summary}
Key Points: {key_points}

Generate the following variations:

1. LINKEDIN POST (200 words):
[Hook + context + 3 bullets + story + question + link + hashtags]

2. TWITTER THREAD (8 tweets):
[Numbered tweets, 280 chars each, hook → points → CTA]

3. DEV.TO INTRO (150 words):
[Opening paragraph for Dev.to article that hooks readers]

4. NEWSLETTER SNIPPET (100 words):
[Email-friendly summary with CTA to read full article]

5. META DESCRIPTION (155 chars):
[SEO-optimized description for {url}]

6. REDDIT COMMENT (300 words):
[Helpful, detailed answer style for r/dataengineering]

Generate all 6 variations above, clearly labeled.
"""

# =====================================================
# ENGAGEMENT RESPONSE
# =====================================================

ENGAGEMENT_RESPONSE_SYSTEM = """
You are a professional engagement specialist. Generate authentic, helpful responses to social media comments that add value and continue the conversation.
"""

ENGAGEMENT_RESPONSE_TEMPLATE = """
Generate a professional response to this comment.

ORIGINAL POST:
{original_post}

USER COMMENT:
{user_comment}

CONTEXT:
{context}

RESPONSE GUIDELINES:
- Be genuine and helpful (not salesy)
- Answer their question if they have one
- Add value (insight, resource, or tip)
- Keep it conversational (2-4 sentences)
- Match their language (Portuguese or English)
- Optional: End with question to continue dialogue
- Do NOT over-promote your services

GENERATE RESPONSE:
"""

# =====================================================
# META DESCRIPTION / SEO
# =====================================================

META_DESCRIPTION_TEMPLATE = """
Create an SEO-optimized meta description for this blog post.

REQUIREMENTS:
- 150-160 characters (strict limit)
- Include primary keyword naturally
- Action-oriented language
- Value proposition clear
- Compelling enough to increase CTR

BLOG POST:
Title: {title}
Primary Keyword: {keyword}
Summary: {summary}

OUTPUT:
[Meta description, 150-160 characters]
"""

# =====================================================
# HASHTAG GENERATION
# =====================================================

HASHTAG_TEMPLATE = """
Generate relevant hashtags for this content.

CONTENT:
Topic: {topic}
Platform: {platform}
Target Audience: Data Engineers, CTOs, Tech Leads

REQUIREMENTS:
- {num_hashtags} hashtags
- Mix of broad and niche
- Relevant to Data Engineering
- Popular but not oversaturated
- Include technical terms

OUTPUT:
[Comma-separated hashtags]
"""

# =====================================================
# HELPER FUNCTIONS
# =====================================================

def format_prompt(template: str, **kwargs) -> str:
    """
    Formata um template de prompt com os argumentos fornecidos
    """
    return template.format(**kwargs)

def get_linkedin_prompt(topic: str, key_points: str, link: str) -> str:
    """
    Retorna prompt formatado para LinkedIn post
    """
    return format_prompt(
        LINKEDIN_POST_TEMPLATE,
        topic=topic,
        key_points=key_points,
        link=link
    )

def get_twitter_prompt(title: str, url: str, summary: str) -> str:
    """
    Retorna prompt formatado para Twitter thread
    """
    return format_prompt(
        TWITTER_THREAD_TEMPLATE,
        title=title,
        url=url,
        summary=summary
    )

def get_multiplier_prompt(title: str, url: str, summary: str, key_points: str) -> str:
    """
    Retorna prompt formatado para content multiplier
    """
    return format_prompt(
        CONTENT_MULTIPLIER_TEMPLATE,
        title=title,
        url=url,
        summary=summary,
        key_points=key_points
    )

# =====================================================
# EXPORT
# =====================================================

__all__ = [
    "LINKEDIN_POST_SYSTEM",
    "LINKEDIN_POST_TEMPLATE",
    "TWITTER_THREAD_SYSTEM",
    "TWITTER_THREAD_TEMPLATE",
    "CONTENT_MULTIPLIER_SYSTEM",
    "CONTENT_MULTIPLIER_TEMPLATE",
    "ENGAGEMENT_RESPONSE_SYSTEM",
    "ENGAGEMENT_RESPONSE_TEMPLATE",
    "get_linkedin_prompt",
    "get_twitter_prompt",
    "get_multiplier_prompt",
]
