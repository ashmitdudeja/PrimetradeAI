import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from typing import Optional
import sys

from bot.orders import place_order
from bot.logging_config import logger

app = typer.Typer(help="Binance Futures Testnet Trading Bot (USDT-M)")
console = Console()

@app.command()
def order(
    symbol: str = typer.Option(..., prompt=True, help="Trading pair symbol (e.g., BTCUSDT)"),
    side: str = typer.Option(..., prompt=True, help="Order side: BUY or SELL"),
    order_type: str = typer.Option(..., prompt=True, help="Order type: MARKET or LIMIT"),
    quantity: float = typer.Option(..., prompt=True, help="Order quantity base asset"),
    price: Optional[float] = typer.Option(None, help="Order price (required if LIMIT)")
):
    """
    Place an order on the Binance Futures Testnet.
    """
    if order_type.upper() == "LIMIT" and price is None:
        price = typer.prompt("Price", type=float)

    side_styled = f"[green]{side.upper()}[/green]" if side.upper() == "BUY" else f"[red]{side.upper()}[/red]"
    summary_text = (
        f"[bold cyan]Order Request Summary[/bold cyan]\n"
        f"Symbol: [yellow]{symbol.upper()}[/yellow]\n"
        f"Side: {side_styled}\n"
        f"Type: {order_type.upper()}\n"
        f"Quantity: {quantity}\n"
        f"Price: {price if price else 'N/A'}"
    )

    console.print(Panel.fit(summary_text, title="New Order"))

    try:
        response = place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        
        # Display Success
        table = Table(title="Order Response Details", show_header=True, header_style="bold magenta")
        table.add_column("Property", style="cyan")
        table.add_column("Value", style="green")
        
        table.add_row("Order ID", str(response.get("orderId")))
        table.add_row("Status", str(response.get("status")))
        table.add_row("Symbol", str(response.get("symbol")))
        table.add_row("Side", str(response.get("side")))
        table.add_row("Executed Qty", str(response.get("executedQty")))
        table.add_row("Average Price", str(response.get("avgPrice")))
        
        console.print(table)
        console.print("[bold green]✅ Order placed successfully![/bold green]")
        
    except ValueError as ve:
        console.print(f"[bold red]❌ Input/API Error:[/bold red] {ve}")
        sys.exit(1)
    except Exception as e:
        console.print(f"[bold red]❌ System Error:[/bold red] {e}")
        sys.exit(1)

if __name__ == "__main__":
    app()
