import pandas as pd
from pipeline import transform


def test_total_amount():
    data = pd.DataFrame({
        "quantity": [2],
        "unit_price": [100],
        "order_id": [1],
        "customer_id": ["C1"],
        "product": ["Laptop"],
        "category": ["Electronics"],
        "order_date": ["2026-12-01"]
    })

    result = transform(data)

    assert result.iloc[0]["total_amount"] == 200


def test_invalid_quantity_removed():
    data = pd.DataFrame({
        "quantity": [-2],
        "unit_price": [100],
        "order_id": [1],
        "customer_id": ["C1"],
        "product": ["Laptop"],
        "category": ["Electronics"],
        "order_date": ["2026-12-01"]
    })

    result = transform(data)

    assert len(result) == 0
