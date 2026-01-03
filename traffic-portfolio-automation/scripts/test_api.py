#!/usr/bin/env python3
"""
Test Claude API Connection
Verifica se a API key está configurada corretamente e funcionando
"""

import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import anthropic
from rich.console import Console
from rich.panel import Panel
from config.settings import ANTHROPIC_API_KEY, CLAUDE_MODEL, validate_config

console = Console()


def test_api_connection():
    """
    Testa conexão com Claude API
    """
    console.print("\n[bold cyan]🔍 Testing Claude API Connection...[/bold cyan]\n")
    
    # Validate config
    if not validate_config():
        console.print("[bold red]❌ Configuration validation failed![/bold red]")
        console.print("[yellow]Please check your .env file[/yellow]\n")
        return False
    
    try:
        # Initialize client
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        
        # Test message
        console.print("[dim]Sending test message...[/dim]")
        message = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=100,
            messages=[
                {
                    "role": "user",
                    "content": "Say 'API connection successful!' if you can read this message."
                }
            ]
        )
        
        # Get response
        response_text = message.content[0].text
        
        # Success!
        console.print(Panel(
            f"[green]✅ API Connection Successful![/green]\n\n"
            f"[dim]Model:[/dim] {CLAUDE_MODEL}\n"
            f"[dim]Response:[/dim] {response_text}\n"
            f"[dim]Usage:[/dim] {message.usage.input_tokens} input tokens, "
            f"{message.usage.output_tokens} output tokens",
            title="[bold green]Success[/bold green]",
            border_style="green"
        ))
        
        return True
        
    except anthropic.AuthenticationError:
        console.print(Panel(
            "[red]❌ Authentication Failed![/red]\n\n"
            "Your API key is invalid or expired.\n\n"
            "[yellow]Solutions:[/yellow]\n"
            "1. Check your ANTHROPIC_API_KEY in .env\n"
            "2. Generate new key at https://console.anthropic.com\n"
            "3. Ensure no extra spaces in the key",
            title="[bold red]Authentication Error[/bold red]",
            border_style="red"
        ))
        return False
        
    except anthropic.RateLimitError:
        console.print(Panel(
            "[red]❌ Rate Limit Exceeded![/red]\n\n"
            "You've hit the API rate limit.\n\n"
            "[yellow]Solutions:[/yellow]\n"
            "1. Wait a few minutes and try again\n"
            "2. Check your usage at https://console.anthropic.com\n"
            "3. Consider upgrading your plan",
            title="[bold red]Rate Limit Error[/bold red]",
            border_style="red"
        ))
        return False
        
    except anthropic.APIError as e:
        console.print(Panel(
            f"[red]❌ API Error![/red]\n\n"
            f"Error message: {str(e)}\n\n"
            "[yellow]Try again in a few moments[/yellow]",
            title="[bold red]API Error[/bold red]",
            border_style="red"
        ))
        return False
        
    except Exception as e:
        console.print(Panel(
            f"[red]❌ Unexpected Error![/red]\n\n"
            f"Error: {str(e)}\n\n"
            "[yellow]Check your configuration and try again[/yellow]",
            title="[bold red]Error[/bold red]",
            border_style="red"
        ))
        return False


def test_prompt_generation():
    """
    Testa geração de um post simples
    """
    console.print("\n[bold cyan]🔍 Testing Content Generation...[/bold cyan]\n")
    
    try:
        client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        
        console.print("[dim]Generating sample LinkedIn post...[/dim]")
        
        message = client.messages.create(
            model=CLAUDE_MODEL,
            max_tokens=500,
            messages=[
                {
                    "role": "user",
                    "content": """
Generate a short LinkedIn post about PostgreSQL optimization.

Format:
[Hook - 1 line]
[3 bullet points with tips]
[CTA question]

Keep it under 100 words.
"""
                }
            ]
        )
        
        post_content = message.content[0].text
        
        console.print(Panel(
            post_content,
            title="[bold green]Generated Post Sample[/bold green]",
            border_style="green"
        ))
        
        console.print(f"\n[green]✅ Content generation working![/green]")
        console.print(f"[dim]Tokens used: {message.usage.input_tokens + message.usage.output_tokens}[/dim]\n")
        
        return True
        
    except Exception as e:
        console.print(f"[red]❌ Content generation failed: {str(e)}[/red]\n")
        return False


def main():
    """
    Main test function
    """
    console.print(Panel.fit(
        "[bold]Claude API Test Suite[/bold]\n"
        "Testing automation setup...",
        border_style="cyan"
    ))
    
    # Test 1: Connection
    connection_ok = test_api_connection()
    
    if not connection_ok:
        console.print("[bold red]Fix the connection issue before proceeding.[/bold red]\n")
        sys.exit(1)
    
    # Test 2: Generation
    generation_ok = test_prompt_generation()
    
    if connection_ok and generation_ok:
        console.print(Panel(
            "[bold green]🎉 All Tests Passed![/bold green]\n\n"
            "Your automation setup is ready to use.\n\n"
            "[cyan]Next steps:[/cyan]\n"
            "1. Run: python scripts/generate_linkedin_post.py\n"
            "2. Or: python scripts/content_multiplier.py\n"
            "3. Check generated/ folder for output",
            title="[bold green]Success[/bold green]",
            border_style="green"
        ))
    else:
        console.print("[bold yellow]⚠️  Some tests failed. Check errors above.[/bold yellow]\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
