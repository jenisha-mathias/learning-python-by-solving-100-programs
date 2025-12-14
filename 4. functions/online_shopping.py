def shippinh_price(no_of_items):
    
    cost_1st_item = 3.10
    
    if no_of_items == 1:
        return cost_1st_item
    
    
    items_priced_at_0_9 = no_of_items - 1
    
    cost_of_other_items = items_priced_at_0_9 * 0.95
    
    total_cost = cost_1st_item + cost_of_other_items
    
    return total_cost
    

print(shippinh_price(2))
print(shippinh_price(3))

         