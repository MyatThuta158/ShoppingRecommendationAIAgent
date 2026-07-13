"""
Review API - reads from the reviews table in store.db
and returns aggregated rating information for products.
"""

import sqlite3
import os

# Get database path
db = os.path.join(os.path.dirname(__file__), "../store.db")


def get_product_rating(product_id: int) -> dict:
    """
    Get the average rating and number of reviews for a product.

    :param product_id: The ID of the product.
    :return: A dictionary with the average rating and number of reviews.
    """
    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT AVG(rating) AS average_rating,
               COUNT(*) AS review_count
        FROM reviews
        WHERE product_id = ?
    """, (product_id,))

    result = cursor.fetchone()
    conn.close()

    avg = round(result[0], 2) if result[0] is not None else 0.0
    count = result[1] if result[1] is not None else 0

    return {
        "product_id": product_id,
        "average_rating": avg,
        "review_count": count
    }

## Get list of ratings with ids for products ####
def get_product_ratings(product_ids:list[int])-> list[dict]:
    """
    Get the average rating and number of reviews for a list of products.

    :param product_ids: A list of product IDs.
    :return: A list of dictionaries with the average rating and number of reviews for each product.
    """
    conn = sqlite3.connect(db)
    cursor = conn.cursor()

    # Create a string of placeholders for the SQL query
    placeholders = ', '.join('?' * len(product_ids))

    cursor.execute(f"""
        SELECT product_id,
               AVG(rating) AS average_rating,
               COUNT(*) AS review_count
        FROM reviews
        WHERE product_id IN ({placeholders})
        GROUP BY product_id
    """, product_ids)

    results = cursor.fetchall()
    conn.close()

    ratings_map={r[0]:{"average_rating": round(r[1],2),"review_count":r[2]} for r in results}
    return [
        {
            "product_id": pid,
            "average_rating": ratings_map.get(pid, {}).get("average_rating", 0.0),
            "review_count": ratings_map.get(pid, {}).get("review_count", 0)
        }
        for pid in product_ids
    ]


###Testing functions ####

if __name__ == "__main__":
    # Single product
    result = get_product_rating(1)
    print("Single product rating:")
    print(f"  Product {result['product_id']}: {result['average_rating']} stars ({result['review_count']} reviews)")

    # Multiple products
    print("\nBatch ratings:")
    results = get_product_ratings([1, 3, 5, 7])
    for r in results:
        print(f"  Product {r['product_id']}: {r['average_rating']} stars ({r['review_count']} reviews)")
