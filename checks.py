def count_unreturned(rentals):
    return sum(1 for r in rentals if not r["rental_date"])