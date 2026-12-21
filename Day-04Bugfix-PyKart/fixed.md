Day-04 Fixing PyKart Bugs

Ticket- 1: The names list was inside the loop, so it kept getting reset,I removed it  outside the loop so all product names could be stored.

Ticket- 2: The cart total was getting replaced each time instead of adding up. I changed it so the cost of each product gets added to the total.

Ticket- 3: The range() function was missing the last quantity. I added +1 so the maximum quantity is also included.

Ticket- 4: The countdown was not working because the loop was counting upwards. I changed it to count backwards using -1

Ticket- 5: The phone number was hiding the wrong digits. I changed the code to hide all digits except the last four.

Ticket- 6: The budget calculator was allowing purchases beyond the budget. I changed the condition to check whether the next purchase would fit within the remaining budget

Ticket- 7: The loop was stopping completely when it found an out-of-stock product. I used continue so it skips that product and checks the next one.

Ticket- 8: The search was stopping after checking the first product.I fixed the indentation sothat it  stops only when the required product is found.

Ticket- 9: I was assigning the result of set.add()back to the set, which caused an issue, I removed that assignment becauseadd() updates the set directly.

Ticket- 10: The category condition was incorrect,I fixed it so the code checks whether a category already exists before increasing its count.
