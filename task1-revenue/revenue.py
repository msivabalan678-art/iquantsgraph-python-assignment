import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from pathlib import Path


# 1. Revenue Data
DATA = {
    'cash': 942.498,
    'todayCash': 9053.299,
    'Rev00016': 348.8300000005,
    'Rev00013': 31.99993,
    'Rev00015': 92.36,
    'Rev00017': 287.34,
    'Rev00020': 296.1,
    'Rev00018': 47.54,
    'Rev00045': 77.00
}


# 2. Revenue Type Mapping
REV_TYPES = {
    'Rev00016': {'name': 'Petty cash', 'connectedTo': 'Physical'},
    'Rev00013': {'name': 'Debit card', 'connectedTo': 'HDFC'},
    'Rev00015': {'name': 'PhonePe', 'connectedTo': 'ICICI'},
    'Rev00017': {'name': 'Google pay', 'connectedTo': 'SBI'},
    'Rev00020': {'name': 'UPI', 'connectedTo': 'ICICI'},
    'Rev00018': {'name': 'Credit card', 'connectedTo': 'SBI'}
}



def get_rev_name(revId: str) -> str:

    return REV_TYPES.get(revId, {}).get('name', 'Unknown')

# 4. Main Function
def main():

    # Filter revenue entries
    revenue_items = {
        key: value
        for key, value in DATA.items()
        if key.startswith('Rev')
    }

    # Calculate total revenue
    total_revenue = sum(revenue_items.values())

    print(f"Total revenue: {total_revenue:.3f}")

    # Get names and values
    names = [
        get_rev_name(rev_id)
        for rev_id in revenue_items
    ]

    values = list(revenue_items.values())

    # Create bar chart
    fig, ax = plt.subplots(figsize=(10, 6))

    bars = ax.bar(names, values)

    ax.set_title("Revenue by Payment Type")
    ax.set_xlabel("Revenue Type")
    ax.set_ylabel("Revenue Value")

    ax.yaxis.set_major_formatter(
        FormatStrFormatter("%.3f")
    )

    # Display values above bars
    for bar, value in zip(bars, values):

        ax.annotate(
            f"{value:.3f}",
            (bar.get_x() + bar.get_width() / 2,
             bar.get_height()),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center"
        )

    fig.tight_layout()

    # Save graph in current folder
    output_path = Path(__file__).resolve().parent / "revenue_plot.png"

    fig.savefig(output_path, dpi=150)

    plt.close(fig)

    print("Plot saved to: revenue_plot.png")


# 5. Execute Program
if __name__ == "__main__":
    main()