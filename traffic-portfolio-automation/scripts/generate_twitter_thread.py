#!/usr/bin/env python3
"""
Twitter Thread Generator
Converte blog posts ou tópicos em Twitter threads otimizadas
"""

import sys
from pathlib import Path
from datetime import datetime
import argparse

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import anthropic
from rich.console import Console
from rich.panel import Panel

from config.settings import (
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
    CLAUDE_MAX_TOKENS,
    THREAD_LENGTH_TWITTER,
    TWITTER_DIR,
    TWITTER_HANDLE,
    validate_config,
)
from config.prompts import TWITTER_THREAD_SYSTEM, get_twitter_prompt

console = Console()


def generate_twitter_thread(
    title: str,
    url: str,
    summary: str,
    num_tweets: int = THREAD_LENGTH_TWITTER,
    save: bool = True
) -> list[str]:
    """
    Gera uma thread otimizada para Twitter/X
    
    Args:
        title: Título do conteúdo
        url: URL do blog post ou recurso
        summary: Resumo do conteúdo
        num_tweets: Número de tweets desejado
        save: Se True, salva a thread em arquivo
    
    Returns:
        Lista de tweets
    """
    
    console.print("\n[bold cyan]🐦 Generating Twitter Thread...[/bold cyan]\n")
    console.print(f"[dim]Title:[/dim] {title}")
    console.print(f"[dim]URL:[/dim] {url}")
    console.print(f"[dim]Target:[/dim] {num_tweets} tweets\n")
    
    try:
        # Initialize Claude client
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        
        # Get formatted prompt
        prompt = get_twitter_prompt(
            title=title,
            url=url,
            summary=summary
        )
        
        # Customize for num_tweets
        prompt = prompt.replace("7-10 tweets", f"{num_tweets} tweets")
        prompt = prompt.replace("Tweet 9/9", f"Tweet {num_tweets}/{num_tweets}")
        
        # Generate thread
        console.print("[dim]Calling Claude API...[/dim]")
        
        message = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=CLAUDE_MAX_TOKENS,
            system=TWITTER_THREAD_SYSTEM,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        thread_text = message.content[0].text
        
        # Parse individual tweets
        tweets = []
        for line in thread_text.split('\n'):
            line = line.strip()
            # Look for "Tweet X/Y:" pattern
            if line.startswith('Tweet ') and ('/' in line):
                # Extract just the content after the numbering
                if ':' in line:
                    tweet_content = line.split(':', 1)[1].strip()
                    tweets.append(tweet_content)
        
        # Show thread preview
        console.print("\n" + "="*60)
        for i, tweet in enumerate(tweets, 1):
            char_count = len(tweet)
            color = "green" if char_count <= 280 else "red"
            
            console.print(Panel(
                f"{tweet}\n\n[dim]Characters: [{color}]{char_count}/280[/{color}][/dim]",
                title=f"[bold]Tweet {i}/{len(tweets)}[/bold]",
                border_style="cyan" if char_count <= 280 else "red"
            ))
        console.print("="*60 + "\n")
        
        # Stats
        total_chars = sum(len(t) for t in tweets)
        avg_chars = total_chars / len(tweets) if tweets else 0
        over_limit = sum(1 for t in tweets if len(t) > 280)
        
        console.print(f"[dim]📊 Thread Stats:[/dim]")
        console.print(f"  Total tweets: {len(tweets)}")
        console.print(f"  Avg characters: {avg_chars:.0f}")
        console.print(f"  Over limit: {over_limit}")
        console.print(f"  API Tokens: {message.usage.input_tokens} in, {message.usage.output_tokens} out\n")
        
        if over_limit > 0:
            console.print(f"[yellow]⚠️  {over_limit} tweet(s) exceed 280 characters![/yellow]")
            console.print("[yellow]You may need to edit them before posting.[/yellow]\n")
        
        # Save to file
        if save:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            title_slug = title.lower().replace(" ", "-")[:30]
            filename = f"twitter_{title_slug}_{timestamp}.txt"
            filepath = TWITTER_DIR / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# Twitter Thread - {title}\n")
                f.write(f"# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"# URL: {url}\n")
                f.write(f"# Total tweets: {len(tweets)}\n")
                f.write("#" + "="*58 + "\n\n")
                
                for i, tweet in enumerate(tweets, 1):
                    f.write(f"Tweet {i}/{len(tweets)}:\n")
                    f.write(f"{tweet}\n")
                    f.write(f"[{len(tweet)}/280 characters]\n\n")
                    f.write("-" * 60 + "\n\n")
                
                f.write("#" + "="*58 + "\n")
                f.write(f"# Saved to: {filepath.name}\n")
            
            console.print(f"[green]✅ Thread saved to:[/green] {filepath.name}")
            console.print(f"[dim]Full path: {filepath.absolute()}[/dim]\n")
        
        return tweets
        
    except anthropic.APIError as e:
        console.print(f"[bold red]❌ API Error:[/bold red] {str(e)}\n")
        sys.exit(1)
    except Exception as e:
        console.print(f"[bold red]❌ Error:[/bold red] {str(e)}\n")
        sys.exit(1)


def optimize_thread(tweets: list[str]) -> list[str]:
    """
    Otimiza tweets que excedem o limite de caracteres
    """
    console.print("\n[bold yellow]🔧 Optimizing oversized tweets...[/bold yellow]\n")
    
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    optimized = []
    
    for i, tweet in enumerate(tweets, 1):
        if len(tweet) <= 280:
            optimized.append(tweet)
            continue
        
        console.print(f"[dim]Optimizing tweet {i} ({len(tweet)} chars)...[/dim]")
        
        message = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=200,
            messages=[
                {
                    "role": "user",
                    "content": f"""
Shorten this tweet to EXACTLY 280 characters or less while keeping the core message:

{tweet}

Return ONLY the shortened tweet, no explanation.
"""
                }
            ]
        )
        
        shortened = message.content[0].text.strip()
        optimized.append(shortened)
        
        console.print(f"[green]✓ Shortened to {len(shortened)} chars[/green]\n")
    
    return optimized


def interactive_mode():
    """
    Modo interativo para gerar threads
    """
    console.print(Panel.fit(
        "[bold cyan]Twitter Thread Generator[/bold cyan]\n"
        "Interactive Mode",
        border_style="cyan"
    ))
    
    # Get inputs
    title = input("\n📌 Blog Post Title: ").strip()
    if not title:
        console.print("[red]Title cannot be empty![/red]")
        return
    
    url = input("🔗 Blog Post URL: ").strip()
    if not url:
        console.print("[red]URL cannot be empty![/red]")
        return
    
    console.print("\n📝 Summary (2-3 sentences):")
    summary_lines = []
    while True:
        line = input().strip()
        if not line:
            break
        summary_lines.append(line)
    
    summary = " ".join(summary_lines)
    
    num_tweets = int(input(f"\n🔢 Number of tweets (default: {THREAD_LENGTH_TWITTER}): ") or THREAD_LENGTH_TWITTER)
    
    # Generate
    tweets = generate_twitter_thread(title, url, summary, num_tweets)
    
    # Optimize if needed
    over_limit = sum(1 for t in tweets if len(t) > 280)
    if over_limit > 0:
        if input("\n🔧 Auto-optimize oversized tweets? (y/n): ").lower() == 'y':
            optimized = optimize_thread(tweets)
            
            # Save optimized version
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            title_slug = title.lower().replace(" ", "-")[:30]
            filename = f"twitter_{title_slug}_optimized_{timestamp}.txt"
            filepath = TWITTER_DIR / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                for i, tweet in enumerate(optimized, 1):
                    f.write(f"Tweet {i}/{len(optimized)}:\n{tweet}\n\n")
            
            console.print(f"\n[green]✅ Optimized thread saved to:[/green] {filepath.name}\n")


def main():
    """
    Main CLI interface
    """
    parser = argparse.ArgumentParser(
        description="Generate Twitter threads from blog posts",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python generate_twitter_thread.py
  
  # Direct generation
  python generate_twitter_thread.py \\
    --title "PostgreSQL Optimization Guide" \\
    --url "https://edson-andrade.com.br/blog/postgres-optimization" \\
    --summary "Complete guide to optimizing PostgreSQL queries..."
  
  # Custom number of tweets
  python generate_twitter_thread.py \\
    --title "Cloud Migration" \\
    --url "https://edson-andrade.com.br/blog/cloud-migration" \\
    --summary "Step-by-step AWS migration process" \\
    --tweets 10
        """
    )
    
    parser.add_argument(
        "--title",
        type=str,
        help="Blog post title"
    )
    
    parser.add_argument(
        "--url",
        type=str,
        help="Blog post URL"
    )
    
    parser.add_argument(
        "--summary",
        type=str,
        help="Brief summary of the content"
    )
    
    parser.add_argument(
        "--tweets",
        type=int,
        default=THREAD_LENGTH_TWITTER,
        help=f"Number of tweets (default: {THREAD_LENGTH_TWITTER})"
    )
    
    parser.add_argument(
        "--optimize",
        action="store_true",
        help="Auto-optimize oversized tweets"
    )
    
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Don't save generated thread to file"
    )
    
    args = parser.parse_args()
    
    # Validate config
    if not validate_config():
        sys.exit(1)
    
    # Interactive mode if no arguments
    if not args.title:
        interactive_mode()
        return
    
    # Command-line mode
    if not args.url or not args.summary:
        console.print("[red]Error: --title, --url, and --summary are required[/red]")
        parser.print_help()
        sys.exit(1)
    
    # Generate
    tweets = generate_twitter_thread(
        title=args.title,
        url=args.url,
        summary=args.summary,
        num_tweets=args.tweets,
        save=not args.no_save
    )
    
    # Optimize if requested
    if args.optimize:
        over_limit = sum(1 for t in tweets if len(t) > 280)
        if over_limit > 0:
            optimize_thread(tweets)


if __name__ == "__main__":
    main()
