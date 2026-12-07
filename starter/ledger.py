def summarize(rows):
    totals = {}
    for row in rows:
        if row["kind"] != "sale":
            continue
        store = row["store"]
        totals[store] = totals.get(store, 0) + row["cents"]
    return totals
