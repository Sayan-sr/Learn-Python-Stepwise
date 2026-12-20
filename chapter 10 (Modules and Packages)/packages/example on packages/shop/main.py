

# import products.items
# print(products.items.get_item())


# in another way 
# from products import items
# print(items.get_item())


# Also in another way 
from products.items import get_item
print(get_item())




# Comparison
# Style	                                Good?	                Why
# import products.items	                  ✅	                safe but long
# from products import items	          ✅	                  balanced
# from products.items import get_item	  ⭐ BEST	       clean & readable