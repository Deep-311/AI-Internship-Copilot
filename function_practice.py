def check_year(year, allowed_years):
    if year is None:
        return('unclear')
    elif year in allowed_years :
        return('met')
    else :
        return('not_met')

print(check_year(4,[3,4,5]))
print(check_year(3,[3,4,5]))
print(check_year(2,[3,4,5]))
print(check_year(None,[3,4,5]))


