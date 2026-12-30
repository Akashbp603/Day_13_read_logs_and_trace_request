Day 13 Read Logs and trace a request..
REQUEST FLOW.
in main.py - add_request_id * which created the request id
main.py - create_order (validation = input)
services.py-it createds the order(total= quantity*500)
repository.py - to get the orders
 for all these response is 201

 LOGS
  route create_order quantity=3
calculated total quantity=3 total=1500
insert order quantity=3 total=1500
order saved order_id=1
read order order_id=1 quantity=1500 total=3
request finished status=201

Debugging notes--
1 quantity 3 was returned as returned quantity 1500 cause for this is Insert values were passed as(email,total,quantity)instead of (email,quantity,total)
insert it correctly finally test passed after the failure..

I have understand that Values were correct before the insert and wrong on read-back,which points to the database layer. Logs alone could not showwhether the write or the read was wrong; checking the code showed it was the INSERT.