from pyscript import display

print("Jade Louisse C. Cabatingan")

store_name = 'Kobbong Lights' # store_name instead of restaurant_name, String
owner_name = 'Jade Cabatingan' # String
year_established = 'Since 2025' # String
popular_item_price = 6000 # Integer
has_delivery = 'False' # Boolean`
product_names = ['SEVENTEEN Lightstick', 'ENHYPEN lightstick', 'BOYNEXTDOOR Lightstick', 'IVE Lightstick', 'STRAY KIDS Lightstick'] #List
business_hours = '9:00 a.m. - 5:00 p.m.' # String
menu_prices = [4400, 4000, 3900, 3300, 3400] # List
# common allergens can't be fit into this store
tax_rate = 0.08 # Float

display(f'{store_name}', target = 'h1')
display(f'{owner_name}', target = 'p1')
display(f'{year_established}', target='p2')
display(f'open from {business_hours}', target = 'opening')

display(f'Buy a Bundle! Get 2 for only...', target = 'bundlels')
display(f'{popular_item_price} Pesos!', target = 'bundleprice')

display(f'{product_names[0]}', target = 'svtls')
display(f'Php {menu_prices[0]}', target = 'svtprice')
display(f'{product_names[1]}', target = 'enls')
display(f'Php {menu_prices[1]}', target = 'enprice')
display(f'{product_names[2]}', target = 'bndls')
display(f'Php {menu_prices[2]}', target = 'bndprice')
display(f'{product_names[3]}', target = 'ivels')
display(f'Php {menu_prices[3]}', target = 'iveprice')
display(f'{product_names[4]}', target = 'skzls')
display(f'Php {menu_prices[4]}', target = 'skzprice')

display(f'Are we delivering? {has_delivery}. Sorry for the inconvenience.', target = 'deliv')
