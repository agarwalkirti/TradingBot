import click
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_inputs
from bot.logging_config import setup_logger

setup_logger()

@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--order_type", required=True)
@click.option("--quantity", type=float, required=True)
@click.option("--price", type=float, default=None)

def run(symbol, side, order_type, quantity, price):

    try:

        validate_inputs(symbol, side, order_type, quantity, price)

        client = get_client()

        print("\nOrder Request")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        print(f"Price: {price}")

        order = place_order(client, symbol, side, order_type, quantity, price)

        print("\nFull Order Response:")
        print(order)

        if order:
            print("\nOrder Response")
            print("Order ID:", order.get("orderId"))
            print("Status:", order.get("status"))
            print("Executed Qty:", order.get("executedQty"))
        else:
            print("Order not placed.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run()