# Currency Converter CLI

A command-line app that shows live currency exchange rates. You can convert an amount, list all rates, search by currency code, and sort the results. The same code also runs as a small web server so it can be deployed on two servers behind a load balancer.

## API Used

- EchangeRate API (free endpooint): https://open.er-api.com/v6/latest/USD 
- Cite: https://www.exchangerate-api.com/docs/free 

**Demo video**: https://drive.google.com/file/d/1Iq2SMHboPs7lw6bSiWouNRrhm-_76RG6/view?usp=sharing 
## Run Locally

Python3 and requeste library is required.

- git clone https://github.com/lkamikazi1/Exchange-Rate-Tracker.git
- cd Exchange-Rate-Tracker 
- python3 currency.py

**How to use:** type base currency (eg. EUR), then pick from the menu provided:

1. Convert an amount
2. List all rates
3. Search by code
4. Sort rates
5. Change base currency
0. Quit

It wont crash if ur input is invalid, it'll send a message to let u know.

## Deploy on Web servers

For both Web01 and Web02:

- ssh ubuntu@35.178.169.223
- git clone https://github.com/lkamikazi1/Exchange-Rate-Tracker.git
- cd Exchange-Rate-Tracker
- nohup python3 server.py > server.log 2>&1 &
- curl http://localhost:5000/health

Test URLs:
 
- `/health`
- `/convert?from=USD&to=RWF&amount=10`
- `/rates?base=USD&search=KE`

## Load Balancer 
Lb01 runs nginx as a load balancer. It doesn't run the app. It forwards each incoming request to Web01 or Web02, taking turns.

run:
for i in 1 2 3 4 5 6; do curl -s http://3.10.139.239/health; echo; done 

##Credits

- Exchange Rate Data from ExchangeRate-API
  (https://www.exchangerate-api.com/docs/free)
