def summarize(rows):
    sales = {}
    voided_sales = set()
    for row in rows:
        kind = row["kind"]
        if kind == "sale":
            sales[row["store"], row["id"]] = row["cents"]
        elif kind == "void":
            voided_sales.add((row["store"], row["original_id"]))

    totals = {}
    for (store, sale_id), cents in sales.items():
        if (store, sale_id) in voided_sales:
            continue
        totals[store] = totals.get(store, 0) + cents
    return totals
