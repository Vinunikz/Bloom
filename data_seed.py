import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def seed_data():
    np.random.seed(42)
    today = datetime.utcnow().date()
    dates = pd.date_range(end=today, periods=60).to_pydatetime().tolist()

    batch_ids = [f"BATCH-{1000+i}" for i in range(20)]
    varieties = np.random.choice(["Roses", "Lilies", "Tulips", "Sunflowers"], size=len(batch_ids))
    statuses = np.random.choice(["Planted", "Harvested", "Processing", "Packaged", "Transferred"], size=len(batch_ids))
    packaging = np.random.choice(["Carton", "Crate", "Sleeve", "Wrap"], size=len(batch_ids))

    batches = pd.DataFrame({
        'batch_id': batch_ids,
        'variety': varieties,
        'planting_date': pd.to_datetime(np.random.choice(dates, size=len(batch_ids))),
        'status': statuses,
        'packaging_material': packaging,
        'fertilizer_kg': np.round(np.random.uniform(5, 50, size=len(batch_ids)), 2)
    })

    harvests = []
    for b in batch_ids:
        n = np.random.randint(1, 4)
        for _ in range(n):
            d = np.random.choice(dates)
            harvests.append({
                'batch_id': b,
                'timestamp': pd.to_datetime(d),
                'harvest_kg': np.round(np.random.uniform(20, 200), 2)
            })
    harvests = pd.DataFrame(harvests)

    transfers = []
    parties = ["Farm", "Processor", "Distributor", "Retailer"]
    for b in batch_ids:
        tcount = np.random.randint(1, 5)
        chain = np.random.choice(parties, size=tcount, replace=True)
        for i, role in enumerate(chain):
            transfers.append({
                'batch_id': b,
                'timestamp': pd.to_datetime(np.random.choice(dates)),
                'from': parties[i-1] if i > 0 else "Farm",
                'to': role,
                'notes': "Auto transfer"
            })
    transfers = pd.DataFrame(transfers)

    env = []
    for d in dates:
        for b in np.random.choice(batch_ids, size=8, replace=False):
            env.append({
                'timestamp': pd.to_datetime(d) + timedelta(hours=int(np.random.uniform(0, 24))),
                'batch_id': b,
                'temperature_c': np.round(np.random.normal(18, 4), 2),
                'humidity_pct': np.round(np.random.normal(65, 10), 2)
            })
    env = pd.DataFrame(env)

    employers = pd.DataFrame([
        {"name": "GreenFields Ltd", "role": "Distributor", "contact": "+94 77 123 4567"},
        {"name": "FloraPack Co", "role": "Processor", "contact": "+94 71 765 4321"},
        {"name": "Sunshine Retail", "role": "Retailer", "contact": "+94 76 555 8899"},
        {"name": "Bloom Farm", "role": "Farm", "contact": "+94 70 111 2222"},
    ])

    pm_stock = pd.DataFrame({
        'material': ["Carton", "Crate", "Sleeve", "Wrap"],
        'in_stock': [420, 205, 760, 930],
        'new_orders': [65, 40, 120, 90]
    })

    return batches, harvests, transfers, env, employers, pm_stock
