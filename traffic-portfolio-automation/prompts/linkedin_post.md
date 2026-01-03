# LinkedIn Post Template

Este é um template de prompt para geração de posts LinkedIn.
Customize conforme sua necessidade.

## System Prompt

```
You are a LinkedIn content expert specializing in Data Engineering and technical content.
Generate engaging LinkedIn posts that:
- Drive traffic to the portfolio
- Demonstrate technical expertise
- Generate engagement (comments, shares)
- Are authentic and professional
```

## User Prompt Template

```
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
```

## Variables

- `{topic}`: Main topic/title
- `{key_points}`: Bullet points or comma-separated points
- `{link}`: URL to blog post or resource

## Example Input

```
Topic: PostgreSQL Query Optimization
Key Points: 
- Use EXPLAIN ANALYZE for diagnostics
- Create appropriate indexes
- Update statistics with ANALYZE
- Real example: 10s to 100ms

Link: https://edson-andrade.com.br/blog/postgres-optimization
```

## Example Output

```
Your PostgreSQL queries taking 10+ seconds? Here's how I cut them to 100ms.

I recently optimized a production database handling 50M+ transactions daily.
The culprit? Missing indexes and outdated statistics.

The fix was straightforward:

• Run EXPLAIN ANALYZE to identify sequential scans
• Create targeted indexes on high-traffic columns
• Update statistics with ANALYZE command

Result: Query time dropped from 10 seconds to 80ms. 
Users noticed the difference immediately.

What's your biggest database performance challenge?

Full optimization guide: https://edson-andrade.com.br/blog/postgres-optimization

#PostgreSQL #DatabaseOptimization #DataEngineering #Performance
```

## Customization Tips

### Make it More Technical
- Add code snippets
- Include specific SQL commands
- Reference PostgreSQL internals

### Make it More Business-Focused
- Emphasize ROI and cost savings
- Include revenue/cost impact
- Focus on business outcomes

### Make it More Story-Driven
- Start with a problem scenario
- Build suspense
- Reveal solution dramatically

### Adjust Tone
- **Casual**: Use more emojis, shorter sentences
- **Academic**: Cite research, use precise terminology  
- **Executive**: Focus on strategy, less technical detail

## A/B Testing

Generate 2-3 variations with different:
- Hooks (question vs statement vs number)
- Bullet order (most impressive first vs last)
- CTAs (question vs suggestion vs call to action)

Track which performs better in analytics.

## Performance Metrics

Good LinkedIn post should have:
- Engagement rate: 3-8%
- Comments: 10+
- Shares: 5+
- Click-through rate: 1-3%

Adjust template based on performance data.
