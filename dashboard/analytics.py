# ============================================================
#  AI Library Management System
#  File   : dashboard/analytics.py — Stats + Charts
# ============================================================

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from database.db import run_query
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def get_summary_stats():
    """Return key library statistics."""
    total_books    = run_query("SELECT SUM(total_copies) as n FROM books",           fetch="one")["n"]
    total_titles   = run_query("SELECT COUNT(*) as n FROM books",                    fetch="one")["n"]
    total_members  = run_query("SELECT COUNT(*) as n FROM members WHERE is_active=1",fetch="one")["n"]
    borrowed       = run_query("SELECT COUNT(*) as n FROM borrow_records WHERE status IN ('borrowed','overdue')", fetch="one")["n"]
    overdue        = run_query("SELECT COUNT(*) as n FROM borrow_records WHERE status='overdue'", fetch="one")["n"]
    available      = run_query("SELECT SUM(available) as n FROM books",              fetch="one")["n"]

    return {
        "total_books"   : total_books,
        "total_titles"  : total_titles,
        "total_members" : total_members,
        "borrowed"      : borrowed,
        "overdue"       : overdue,
        "available"     : available,
    }


def print_dashboard():
    """Print a text-based statistics dashboard."""
    s = get_summary_stats()
    print(f"\n{'='*60}")
    print("  📚 LIBRARY DASHBOARD")
    print(f"{'='*60}")
    print(f"  Total Book Copies   : {s['total_books']}")
    print(f"  Unique Titles       : {s['total_titles']}")
    print(f"  Active Members      : {s['total_members']}")
    print(f"  Currently Borrowed  : {s['borrowed']}")
    print(f"  Overdue Books       : {s['overdue']}")
    print(f"  Available Copies    : {s['available']}")
    print(f"{'='*60}")

    # Popular books
    print("\n  🏆 Top 5 Most Borrowed Books:")
    popular = run_query(
        """SELECT b.title, COUNT(*) as borrows
           FROM borrow_records br JOIN books b ON br.book_id=b.book_id
           GROUP BY br.book_id ORDER BY borrows DESC LIMIT 5"""
    )
    for i, p in enumerate(popular, 1):
        print(f"     {i}. {p['title'][:40]} — {p['borrows']} borrow(s)")

    # Popular categories
    print("\n  📂 Books by Category:")
    cats = run_query(
        """SELECT c.name, COUNT(*) as cnt
           FROM books b JOIN categories c ON b.category_id=c.category_id
           GROUP BY c.category_id ORDER BY cnt DESC"""
    )
    for c in cats:
        bar = "█" * c["cnt"]
        print(f"     {c['name']:<15} : {c['cnt']:>2}  {bar}")
    print()


def generate_charts():
    """Generate and save 2 analytics charts."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle("Library Analytics Dashboard", fontsize=16, fontweight="bold")
    plt.subplots_adjust(wspace=0.4)

    # ── Chart 1: Books by Category (horizontal bar) ──────────
    cats = run_query(
        """SELECT c.name, COUNT(*) as cnt
           FROM books b JOIN categories c ON b.category_id=c.category_id
           GROUP BY c.category_id ORDER BY cnt"""
    )
    cat_names = [c["name"] for c in cats]
    cat_counts = [c["cnt"] for c in cats]
    colors = ["#028090", "#02C39A", "#1C7293", "#065A82", "#0D3349", "#F96167", "#F9C74F"]

    axes[0].barh(cat_names, cat_counts, color=colors[:len(cat_names)], height=0.6)
    axes[0].set_xlabel("Number of Books")
    axes[0].set_title("Books by Category")
    axes[0].grid(axis="x", linestyle="--", alpha=0.4)
    for i, v in enumerate(cat_counts):
        axes[0].text(v + 0.05, i, str(v), va="center", fontsize=10, fontweight="bold")

    # ── Chart 2: Borrowing status pie chart ──────────────────
    s = get_summary_stats()
    sizes  = [s["available"], s["borrowed"] - s["overdue"], s["overdue"]]
    labels = ["Available", "Borrowed", "Overdue"]
    colors2 = ["#02C39A", "#028090", "#F96167"]
    explode = (0, 0, 0.08)

    wedges, texts, autotexts = axes[1].pie(
        sizes, labels=labels, colors=colors2,
        autopct="%1.1f%%", startangle=140,
        explode=explode, pctdistance=0.82
    )
    for at in autotexts:
        at.set_fontsize(11)
        at.set_fontweight("bold")
    axes[1].set_title("Book Availability Status")

    plt.tight_layout()
    chart_path = os.path.join(os.path.dirname(__file__), "library_charts.png")
    plt.savefig(chart_path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"  ✔ Charts saved to '{chart_path}'")
    return chart_path
