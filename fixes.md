Day 5 – PyKart Functions Bug Fixes

Ticket 1 (main.py, welcome): The greeting fuction was called without the argument-name so i passed the name to the function then the coreect welcome message was genearted

Ticket 2 (main.py, get_product):the cleaned product_id was not being stored, whcih caused the lowercase to fail i upadted product_id with the cleaned value

Ticket 3 (store.py, calculate_gst): the funation was printing tge gst amount instead of returining it , i change the print function to return 

Ticket 4 (main.py, checkout):the argument was passed in wrong order , i just coreect the argument order

Ticket 5 (store.py, cart_subtotal): the return statement was inside the loop , so the function stopped the processing after the first product , i moved it outside the loop 