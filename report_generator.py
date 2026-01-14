
import io
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm

from etl import load_all_raw, driver_efficiency, item_popularity, delivery_times


def generate_pdf_report() -> bytes:
    """
    Build a PDF with:
    - Overview KPIs
    - Top drivers (by revenue)
    - Top menu items (by times ordered)
    """
    # ---------- LOAD DATA ----------
    raw = load_all_raw()
    orders = raw["orders"]
    ratings = raw["ratings"]
    drivers = raw["drivers"]
    customers = raw["customers"]
    restaurants = raw["restaurants"]

    df_driver = driver_efficiency()
    df_items = item_popularity()
    df_times = delivery_times()

    total_orders = len(orders)
    total_revenue = float(orders["TOTALPRICE"].sum()) if not orders.empty else 0.0
    avg_rating = float(ratings["ITEMRATING"].mean()) if not ratings.empty else 0.0
    num_drivers = len(drivers)
    num_customers = len(customers)
    num_restaurants = len(restaurants)

    top_drivers = df_driver.sort_values("total_revenue", ascending=False).head(3)
    top_items = df_items.sort_values("times_ordered", ascending=False).head(5)

    # ---------- CREATE PDF ----------
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 2 * cm
    line_height = 14

    def write_line(text, bold=False):
        nonlocal y
        if y < 2 * cm:  # new page if near bottom
            c.showPage()
            y = height - 2 * cm
        font = "Helvetica-Bold" if bold else "Helvetica"
        c.setFont(font, 11)
        c.drawString(2 * cm, y, text)
        y -= line_height

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, y, "Restaurant Delivery Performance Report")
    y -= 1.5 * line_height

    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, y, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    y -= 2 * line_height

    # Overview KPIs
    write_line("Overview", bold=True)
    write_line(f"Total orders: {total_orders}")
    write_line(f"Total revenue: ${total_revenue:,.2f}")
    write_line(f"Average rating: {avg_rating:.2f}")
    write_line(f"Drivers: {num_drivers}")
    write_line(f"Customers: {num_customers}")
    write_line(f"Restaurants: {num_restaurants}")
    y -= line_height

    # Delivery time summary (optional small)
    if not df_times.empty:
        write_line("Orders by Hour (summary)", bold=True)
        for _, row in df_times.iterrows():
            write_line(
                f"Hour {int(row['ORDTIME'])}: "
                f"{int(row['orders_count'])} orders, "
                f"${row['revenue']:.2f} revenue"
            )
        y -= line_height

    # Top drivers
    write_line("Top Drivers (by revenue)", bold=True)
    if top_drivers.empty:
        write_line("No driver data.")
    else:
        for _, row in top_drivers.iterrows():
            name = f"{row.get('DRVFRNAME', '')} {row.get('DRVLSNAME', '')}".strip()
            write_line(
                f"Driver {int(row['DRVID'])} - {name} | "
                f"Orders: {int(row['orders_count'])}, "
                f"Revenue: ${row['total_revenue']:.2f}, "
                f"Avg rating: {row['avg_rating']:.2f}"
            )
    y -= line_height

    # Top items
    write_line("Top Menu Items (by times ordered)", bold=True)
    if top_items.empty:
        write_line("No menu item data.")
    else:
        for _, row in top_items.iterrows():
            write_line(
                f"{row['ITEMNAME']} | Times ordered: {int(row['times_ordered'])}, "
                f"Revenue: ${row['total_revenue']:.2f}"
            )

    c.showPage()
    c.save()

    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
