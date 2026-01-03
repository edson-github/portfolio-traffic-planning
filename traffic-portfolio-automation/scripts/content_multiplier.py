#!/usr/bin/env python3
"""
Content Multiplier
Transforma um conteúdo em múltiplos formatos para diferentes plataformas
Economia de tempo: 1 hora de criação → 10+ assets
"""

import sys
from pathlib import Path
from datetime import datetime
import argparse
import json

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import anthropic
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.progress import track

from config.settings import (
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
    CLAUDE_MAX_TOKENS,
    GENERATED_DIR,
    SUPPORTED_FORMATS,
    validate_config,
)
from config.prompts import CONTENT_MULTIPLIER_SYSTEM, get_multiplier_prompt

console = Console()


def multiply_content(
    title: str,
    url: str,
    summary: str,
    key_points: str,
    formats: list[str] = None,
    save: bool = True
) -> dict:
    """
    Gera variações do conteúdo para múltiplas plataformas
    
    Args:
        title: Título do conteúdo original
        url: URL do blog post
        summary: Resumo do conteúdo
        key_points: Pontos-chave
        formats: Lista de formatos desejados (default: todos)
        save: Se True, salva em arquivos separados
    
    Returns:
        Dict com variações para cada formato
    """
    
    if formats is None:
        formats = ["linkedin", "twitter", "devto", "newsletter", "meta"]
    
    console.print("\n[bold cyan]🔄 Content Multiplier[/bold cyan]\n")
    console.print(f"[dim]Source:[/dim] {title}")
    console.print(f"[dim]URL:[/dim] {url}")
    console.print(f"[dim]Formats:[/dim] {', '.join(formats)}\n")
    
    try:
        # Initialize Claude client
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        
        # Get formatted prompt
        prompt = get_multiplier_prompt(
            title=title,
            url=url,
            summary=summary,
            key_points=key_points
        )
        
        # Generate all variations
        console.print("[dim]Generating content variations...[/dim]")
        
        message = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=CLAUDE_MAX_TOKENS * 2,  # More tokens for multiple outputs
            system=CONTENT_MULTIPLIER_SYSTEM,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        
        full_response = message.content[0].text
        
        # Parse response into sections
        variations = parse_multiplier_response(full_response)
        
        # Show preview
        console.print("\n" + "="*70)
        
        for format_name, content in variations.items():
            if format_name.lower() in [f.lower() for f in formats]:
                console.print(Panel(
                    content,
                    title=f"[bold green]{format_name.upper()}[/bold green]",
                    border_style="green"
                ))
                console.print()
        
        console.print("="*70 + "\n")
        
        # Show stats
        stats_table = Table(title="Content Stats")
        stats_table.add_column("Format", style="cyan")
        stats_table.add_column("Words", justify="right")
        stats_table.add_column("Characters", justify="right")
        
        for format_name, content in variations.items():
            if format_name.lower() in [f.lower() for f in formats]:
                words = len(content.split())
                chars = len(content)
                stats_table.add_row(format_name, str(words), str(chars))
        
        console.print(stats_table)
        console.print(f"\n[dim]API Tokens: {message.usage.input_tokens} in, {message.usage.output_tokens} out[/dim]\n")
        
        # Save to files
        if save:
            saved_files = save_variations(variations, title, url, formats)
            
            console.print("[green]✅ Content saved to:[/green]")
            for filepath in saved_files:
                console.print(f"  • {filepath.name}")
            console.print()
        
        return variations
        
    except anthropic.APIError as e:
        console.print(f"[bold red]❌ API Error:[/bold red] {str(e)}\n")
        sys.exit(1)
    except Exception as e:
        console.print(f"[bold red]❌ Error:[/bold red] {str(e)}\n")
        sys.exit(1)


def parse_multiplier_response(response: str) -> dict:
    """
    Parse response dividido em seções
    """
    variations = {}
    current_section = None
    current_content = []
    
    for line in response.split('\n'):
        # Detect section headers
        if line.strip().startswith('1. LINKEDIN'):
            current_section = 'LinkedIn'
            current_content = []
        elif line.strip().startswith('2. TWITTER'):
            if current_section and current_content:
                variations[current_section] = '\n'.join(current_content).strip()
            current_section = 'Twitter'
            current_content = []
        elif line.strip().startswith('3. DEV.TO'):
            if current_section and current_content:
                variations[current_section] = '\n'.join(current_content).strip()
            current_section = 'Dev.to'
            current_content = []
        elif line.strip().startswith('4. NEWSLETTER'):
            if current_section and current_content:
                variations[current_section] = '\n'.join(current_content).strip()
            current_section = 'Newsletter'
            current_content = []
        elif line.strip().startswith('5. META DESCRIPTION'):
            if current_section and current_content:
                variations[current_section] = '\n'.join(current_content).strip()
            current_section = 'Meta Description'
            current_content = []
        elif line.strip().startswith('6. REDDIT'):
            if current_section and current_content:
                variations[current_section] = '\n'.join(current_content).strip()
            current_section = 'Reddit'
            current_content = []
        elif current_section:
            # Skip section headers and add content
            if not line.strip().startswith(tuple(['1.', '2.', '3.', '4.', '5.', '6.'])):
                current_content.append(line)
    
    # Add last section
    if current_section and current_content:
        variations[current_section] = '\n'.join(current_content).strip()
    
    return variations


def save_variations(variations: dict, title: str, url: str, formats: list[str]) -> list[Path]:
    """
    Salva cada variação em arquivo separado
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    title_slug = title.lower().replace(" ", "-")[:30]
    saved_files = []
    
    # Create multiplier directory
    multiplier_dir = GENERATED_DIR / "multiplier"
    multiplier_dir.mkdir(exist_ok=True)
    
    # Create batch directory
    batch_dir = multiplier_dir / f"{title_slug}_{timestamp}"
    batch_dir.mkdir(exist_ok=True)
    
    # Save metadata
    metadata = {
        "title": title,
        "url": url,
        "generated_at": datetime.now().isoformat(),
        "formats": formats
    }
    
    metadata_file = batch_dir / "metadata.json"
    with open(metadata_file, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, indent=2)
    
    # Save each variation
    for format_name, content in variations.items():
        if format_name.lower() not in [f.lower() for f in formats]:
            continue
        
        filename = f"{format_name.lower().replace(' ', '_').replace('.', '')}.txt"
        filepath = batch_dir / filename
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"# {format_name} Version\n")
            f.write(f"# Source: {title}\n")
            f.write(f"# URL: {url}\n")
            f.write(f"# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("#" + "="*58 + "\n\n")
            f.write(content)
            f.write("\n\n" + "#" + "="*58 + "\n")
        
        saved_files.append(filepath)
    
    # Create index file
    index_file = batch_dir / "README.txt"
    with open(index_file, 'w', encoding='utf-8') as f:
        f.write(f"Content Multiplier Batch\n")
        f.write(f"========================\n\n")
        f.write(f"Title: {title}\n")
        f.write(f"URL: {url}\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write(f"Formats:\n")
        for format_name in variations.keys():
            filename = f"{format_name.lower().replace(' ', '_').replace('.', '')}.txt"
            f.write(f"  • {format_name}: {filename}\n")
    
    return saved_files


def batch_multiply(blog_posts: list[dict], formats: list[str] = None):
    """
    Processa múltiplos blog posts em batch
    """
    console.print(f"\n[bold cyan]🔄 Batch Content Multiplier[/bold cyan]")
    console.print(f"[dim]Processing {len(blog_posts)} blog posts...[/dim]\n")
    
    results = []
    
    for post in track(blog_posts, description="Multiplying content..."):
        variations = multiply_content(
            title=post['title'],
            url=post['url'],
            summary=post['summary'],
            key_points=post['key_points'],
            formats=formats,
            save=True
        )
        results.append({
            'post': post,
            'variations': variations
        })
    
    console.print(f"\n[green]✅ Batch complete! Processed {len(blog_posts)} posts[/green]\n")
    return results


def interactive_mode():
    """
    Modo interativo
    """
    console.print(Panel.fit(
        "[bold cyan]Content Multiplier[/bold cyan]\n"
        "1 Content → Multiple Formats",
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
    
    console.print("\n📝 Summary (2-3 sentences, press Enter twice when done):")
    summary_lines = []
    while True:
        line = input().strip()
        if not line:
            break
        summary_lines.append(line)
    summary = " ".join(summary_lines)
    
    console.print("\n💡 Key Points (one per line, press Enter twice when done):")
    key_points_list = []
    while True:
        line = input().strip()
        if not line:
            break
        key_points_list.append(line)
    key_points = "\n".join(key_points_list)
    
    # Select formats
    console.print(f"\n📋 Available formats: {', '.join(SUPPORTED_FORMATS)}")
    formats_input = input("Which formats? (comma-separated, or 'all'): ").strip()
    
    if formats_input.lower() == 'all':
        formats = None
    else:
        formats = [f.strip() for f in formats_input.split(',')]
    
    # Generate
    multiply_content(title, url, summary, key_points, formats)


def main():
    """
    Main CLI interface
    """
    parser = argparse.ArgumentParser(
        description="Multiply content across multiple formats",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode
  python content_multiplier.py
  
  # Direct generation (all formats)
  python content_multiplier.py \\
    --title "PostgreSQL Optimization Guide" \\
    --url "https://edson-andrade.com.br/blog/postgres-optimization" \\
    --summary "Complete guide to optimizing PostgreSQL queries" \\
    --key-points "EXPLAIN ANALYZE, Indexes, Statistics"
  
  # Specific formats only
  python content_multiplier.py \\
    --title "Cloud Migration" \\
    --url "https://edson-andrade.com.br/blog/cloud-migration" \\
    --summary "AWS migration guide" \\
    --key-points "DMS, Zero downtime, Cost savings" \\
    --formats linkedin,twitter,devto
        """
    )
    
    parser.add_argument("--title", type=str, help="Blog post title")
    parser.add_argument("--url", type=str, help="Blog post URL")
    parser.add_argument("--summary", type=str, help="Brief summary")
    parser.add_argument("--key-points", type=str, help="Key points (comma-separated)")
    parser.add_argument(
        "--formats",
        type=str,
        help=f"Formats to generate (comma-separated). Options: {', '.join(SUPPORTED_FORMATS)}"
    )
    parser.add_argument("--no-save", action="store_true", help="Don't save to files")
    
    args = parser.parse_args()
    
    # Validate config
    if not validate_config():
        sys.exit(1)
    
    # Interactive mode if no arguments
    if not args.title:
        interactive_mode()
        return
    
    # Command-line mode
    if not args.url or not args.summary or not args.key_points:
        console.print("[red]Error: --title, --url, --summary, and --key-points are required[/red]")
        parser.print_help()
        sys.exit(1)
    
    # Parse formats
    formats = None
    if args.formats:
        formats = [f.strip() for f in args.formats.split(',')]
    
    # Generate
    multiply_content(
        title=args.title,
        url=args.url,
        summary=args.summary,
        key_points=args.key_points,
        formats=formats,
        save=not args.no_save
    )


if __name__ == "__main__":
    main()
