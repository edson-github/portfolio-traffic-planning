#!/usr/bin/env python3
"""
LinkedIn Post Generator
Gera posts otimizados para LinkedIn usando Claude API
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
from rich.prompt import Confirm

from config.settings import (
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
    CLAUDE_MAX_TOKENS,
    DEFAULT_HASHTAGS,
    LINKEDIN_DIR,
    validate_config,
)
from config.prompts import LINKEDIN_POST_SYSTEM, get_linkedin_prompt

console = Console()


def generate_linkedin_post(
    topic: str,
    key_points: str,
    link: str,
    save: bool = True,
    show_preview: bool = True
) -> str:
    """
    Gera um post otimizado para LinkedIn
    
    Args:
        topic: Tópico principal do post
        key_points: Pontos-chave a incluir (separados por vírgula ou newline)
        link: URL para incluir no post
        save: Se True, salva o post em arquivo
        show_preview: Se True, mostra preview antes de salvar
    
    Returns:
        Post gerado como string
    """
    
    console.print("\n[bold cyan]🚀 Generating LinkedIn Post...[/bold cyan]\n")
    console.print(f"[dim]Topic:[/dim] {topic}")
    console.print(f"[dim]Link:[/dim] {link}\n")
    
    try:
        # Initialize Claude client
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        
        # Get formatted prompt
        prompt = get_linkedin_prompt(
            topic=topic,
            key_points=key_points,
            link=link
        )
        
        # Generate content
        console.print("[dim]Calling Claude API...[/dim]")
        
        message = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=CLAUDE_MAX_TOKENS,
            system=LINKEDIN_POST_SYSTEM,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        post_content = message.content[0].text
        
        # Show preview
        if show_preview:
            console.print("\n" + "="*60)
            console.print(Panel(
                post_content,
                title="[bold green]Generated LinkedIn Post[/bold green]",
                border_style="green",
                padding=(1, 2)
            ))
            console.print("="*60 + "\n")
            
            # Show stats
            word_count = len(post_content.split())
            char_count = len(post_content)
            console.print(f"[dim]📊 Stats:[/dim]")
            console.print(f"  Words: {word_count}")
            console.print(f"  Characters: {char_count}")
            console.print(f"  API Tokens: {message.usage.input_tokens} in, {message.usage.output_tokens} out\n")
        
        # Save to file
        if save:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            topic_slug = topic.lower().replace(" ", "-")[:30]
            filename = f"linkedin_{topic_slug}_{timestamp}.txt"
            filepath = LINKEDIN_DIR / filename
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"# LinkedIn Post - {topic}\n")
                f.write(f"# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"# Link: {link}\n")
                f.write("#" + "="*58 + "\n\n")
                f.write(post_content)
                f.write("\n\n" + "#" + "="*58 + "\n")
                f.write(f"# Saved to: {filepath.name}\n")
            
            console.print(f"[green]✅ Post saved to:[/green] {filepath}")
            console.print(f"[dim]Full path: {filepath.absolute()}[/dim]\n")
        
        return post_content
        
    except anthropic.APIError as e:
        console.print(f"[bold red]❌ API Error:[/bold red] {str(e)}\n")
        sys.exit(1)
    except Exception as e:
        console.print(f"[bold red]❌ Error:[/bold red] {str(e)}\n")
        sys.exit(1)


def generate_variations(topic: str, key_points: str, link: str, num_variations: int = 3):
    """
    Gera múltiplas variações do mesmo post para A/B testing
    """
    console.print(f"\n[bold cyan]🔄 Generating {num_variations} variations...[/bold cyan]\n")
    
    variations = []
    for i in range(num_variations):
        console.print(f"[dim]Variation {i+1}/{num_variations}...[/dim]")
        post = generate_linkedin_post(
            topic=topic,
            key_points=key_points,
            link=link,
            save=False,
            show_preview=False
        )
        variations.append(post)
    
    # Show all variations for comparison
    console.print("\n" + "="*60)
    for i, variation in enumerate(variations, 1):
        console.print(Panel(
            variation,
            title=f"[bold]Variation {i}[/bold]",
            border_style="cyan"
        ))
        console.print()
    
    # Ask which to save
    console.print("[yellow]Which variation do you prefer?[/yellow]")
    choice = int(input(f"Enter number (1-{num_variations}): "))
    
    if 1 <= choice <= num_variations:
        selected = variations[choice - 1]
        
        # Save selected
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        topic_slug = topic.lower().replace(" ", "-")[:30]
        filename = f"linkedin_{topic_slug}_v{choice}_{timestamp}.txt"
        filepath = LINKEDIN_DIR / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(selected)
        
        console.print(f"\n[green]✅ Variation {choice} saved to:[/green] {filepath.name}\n")
    else:
        console.print("[red]Invalid choice![/red]\n")


def interactive_mode():
    """
    Modo interativo para gerar posts
    """
    console.print(Panel.fit(
        "[bold cyan]LinkedIn Post Generator[/bold cyan]\n"
        "Interactive Mode",
        border_style="cyan"
    ))
    
    # Get inputs
    topic = input("\n📌 Topic: ").strip()
    if not topic:
        console.print("[red]Topic cannot be empty![/red]")
        return
    
    console.print("\n💡 Key points (one per line, press Enter twice when done):")
    key_points_list = []
    while True:
        line = input().strip()
        if not line:
            break
        key_points_list.append(line)
    
    key_points = "\n".join(key_points_list)
    
    link = input("\n🔗 Link to include: ").strip()
    if not link:
        console.print("[yellow]Warning: No link provided[/yellow]")
    
    # Generate variations?
    if Confirm.ask("\n🔄 Generate multiple variations for A/B testing?", default=False):
        num_variations = int(input("How many? (2-5): ") or "3")
        generate_variations(topic, key_points, link, num_variations)
    else:
        generate_linkedin_post(topic, key_points, link)


def main():
    """
    Main CLI interface
    """
    parser = argparse.ArgumentParser(
        description="Generate LinkedIn posts using Claude AI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python generate_linkedin_post.py
  
  # Direct generation
  python generate_linkedin_post.py \\
    --topic "PostgreSQL Optimization" \\
    --key-points "EXPLAIN ANALYZE, Create indexes, Update statistics" \\
    --link "https://edson-andrade.com.br/blog/postgres-optimization"
  
  # Generate variations
  python generate_linkedin_post.py \\
    --topic "Cloud Migration" \\
    --key-points "AWS DMS, Zero downtime, Cost savings" \\
    --link "https://edson-andrade.com.br/blog/cloud-migration" \\
    --variations 3
        """
    )
    
    parser.add_argument(
        "--topic",
        type=str,
        help="Main topic of the post"
    )
    
    parser.add_argument(
        "--key-points",
        type=str,
        help="Key points to include (comma or newline separated)"
    )
    
    parser.add_argument(
        "--link",
        type=str,
        help="URL to include in the post"
    )
    
    parser.add_argument(
        "--variations",
        type=int,
        default=1,
        help="Number of variations to generate (default: 1)"
    )
    
    parser.add_argument(
        "--no-save",
        action="store_true",
        help="Don't save generated post to file"
    )
    
    args = parser.parse_args()
    
    # Validate config
    if not validate_config():
        sys.exit(1)
    
    # Interactive mode if no arguments
    if not args.topic:
        interactive_mode()
        return
    
    # Command-line mode
    if not args.key_points or not args.link:
        console.print("[red]Error: --topic, --key-points, and --link are required[/red]")
        parser.print_help()
        sys.exit(1)
    
    # Generate
    if args.variations > 1:
        generate_variations(
            topic=args.topic,
            key_points=args.key_points,
            link=args.link,
            num_variations=args.variations
        )
    else:
        generate_linkedin_post(
            topic=args.topic,
            key_points=args.key_points,
            link=args.link,
            save=not args.no_save
        )


if __name__ == "__main__":
    main()
