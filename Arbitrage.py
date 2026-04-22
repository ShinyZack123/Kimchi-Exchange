import requests
import sys
import platform
import time
import base64
import hashlib
import hmac
import json
from bs4 import BeautifulSoup
import time
import urllib.request as urllib2
import os
import urllib.parse
import jwt
import uuid
from urllib.parse import urlencode, unquote, urljoin
import http.client
import numpy as np
import httplib2

prices_ask = {}
prices_bid = {}
current_price = {}

kraken_maker = (0.0016)
kraken_taker = (0.0026)
kraken_margin = (0.01)
coinbase_maker = (0.004)
coinbase_taker = (0.006)
binance_maker = (0.001)
binance_taker = (0.001)
crypto_maker = (0.00075)
crypto_taker = (0.00075)
upbit_maker = (0) 
upbit_taker = (0.0051)
finex_maker = (0.001)
finex_taker = (0.002)
cex_maker = (0.0015)
cex_taker = (0.0025)
wazir_maker = (0.002)
wazir_taker = (0.002)
exen_taker = 0.0025
exen_maker = 0.0015
one_taker = (0.002)
one_maker = (0.002)

money_invested = 1000

# st = time.time()
# ######### Bitexen API Price ##############
# def Bitexenprice():
# 	bitexen = requests.get('https://www.bitexen.com/api/v1/order_book/BTCTRY/')
# 	tryurl = 'https://finance.yahoo.com/quote/TRY=X/'
# 	trypage = requests.get(tryurl, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"})
# 	trysoup = BeautifulSoup(trypage.text, 'html.parser')
# 	tryprice = "34.74" #trysoup.find('fin-streamer', {'class': 'Fw(b) Fz(36px) Mb(-4px) D(ib)'}).text
# 	tryfloat = float(tryprice.replace('' , ''))
# 	prices_bid["Bitexen_bid"] = round((float(bitexen.json()["data"]["ticker"]["bid"]) / tryfloat),2)
# 	prices_ask["Bitexen_ask"] = round((float(bitexen.json()["data"]["ticker"]["ask"]) / tryfloat),2)
# 	current_price["Bitexen_price"] = round((float(bitexen.json()["data"]["ticker"]["last_price"]) / tryfloat),2)

# ########## Coineone API Price ###############
# def coinoneprice():
# 	coinoneurl = ("https://api.coinone.co.kr/public/v2/orderbook/KRW/BTC")
# 	coinone_headers = {"accept": "application/json"}
# 	coinone_resp = requests.get(coinoneurl, headers=coinone_headers)
# 	coinonebid = coinone_resp.json()["bids"][0]["price"]
# 	coinoneask = coinone_resp.json()["asks"][0]["price"]
# 	krwurl = 'https://uk.finance.yahoo.com/quote/KRW=X?p=KRW=X&.tsrc=fin-srch'
# 	krwpage = requests.get(krwurl, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"})
# 	krwsoup = BeautifulSoup(krwpage.text, 'html.parser')
# 	krwprice = "1,419.79"# krwsoup.find('fin-streamer', {'class': 'Fw(b) Fz(36px) Mb(-4px) D(ib)'}).text
# 	krwfloat = float(krwprice.replace(',' , ''))
# 	prices_bid["Coinone_bid"] = round(float(coinonebid) / float(krwfloat),2)
# 	prices_ask["Coinone_ask"] = round(float(coinoneask) / float(krwfloat),2)
# 	coinoneprice = ("https://api.coinone.co.kr/public/v2/ticker_new/KRW/BTC")
# 	coinoneprice_headers = {"accept": "application/json"}
# 	coinone_resp1 = requests.get(coinoneprice, headers=coinoneprice_headers)
# 	current_price["Coinone_price"] = round(float((coinone_resp1.json()["tickers"][0]["last"])) / float(krwfloat))

# ######### Wazir api price ##############
# def wazirprice():
# 	headers = {'accept': 'application/json'}
# 	wazirr = requests.get('https://api.wazirx.com/sapi/v1/ticker/24hr?symbol=btcinr', headers = headers)
# 	wazirprice = (wazirr.json()["lastPrice"])
# 	wazirask = (wazirr.json()["askPrice"])
# 	wazirbid = (wazirr.json()["bidPrice"])
# 	wazurl = 'https://uk.finance.yahoo.com/quote/INRUSD=X?p=INRUSD=X&.tsrc=fin-srch'
# 	wazpage = requests.get(wazurl, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"})
# 	wazsoup = BeautifulSoup(wazpage.text, 'html.parser')
# 	wazcurency = "84.71" #wazsoup.find('fin-streamer', {'class': 'Fw(b) Fz(36px) Mb(-4px) D(ib)'}).text
# 	current_price['Wazir_price'] = round(float(float(wazirprice) * float(wazcurency)),2)
# 	prices_ask['Wazir_ask'] = round(float(float(wazirask) * float(wazcurency)),2)
# 	prices_bid['Wazir_bid'] = round(float(float(wazirbid) * float(wazcurency)),2)
	
# ########### Cex api price ############
# def cexprice():
# 	headers = {'accept': 'application/json'}
# 	cexr = requests.get('https://cex.io/api/ticker/BTC/USD', headers = headers)
# 	cexprice = (cexr.json()["last"])
# 	cexbid = (cexr.json()["bid"])
# 	cexask = (cexr.json()["ask"])
# 	current_price['CEX_price'] = float(cexprice)
# 	prices_ask['CEX_ask'] = float(cexask)
# 	prices_bid['CEX_bid'] = float(cexbid)

# ########## Coinbase api price ###########
# def Coinbaseprice():
# 	url = "https://api.exchange.coinbase.com/products/btc-usd/ticker"
# 	headers = {"accept": "application/json"}
# 	response = json.loads(requests.get(url, headers=headers).text)
# 	price = response['price']
# 	ask = response['ask']
# 	bid = response['bid']
# 	current_price['Coinbase_price'] = float(price)
# 	prices_ask['Coinbase_ask'] = float(ask)
# 	prices_bid['Coinbase_bid'] = float(bid)

# ######## Kraken api price #########
# def Krakenprice():
# 	kraken_requests = urllib.request.Request("https://api.kraken.com/0/public/Ticker?pair=btcusd")
# 	kraken_api_response = urllib.request.urlopen(kraken_requests).read()
# 	kraken_api_json = json.loads(kraken_api_response)
# 	kraken_ask = round(float(kraken_api_json['result']['XXBTZUSD']['a'][0]),2)
# 	kraken_bid = round(float(kraken_api_json['result']['XXBTZUSD']['b'][0]),2)
# 	kraken_price = round(float(kraken_api_json['result']['XXBTZUSD']['c'][0]),2)
# 	current_price['Kraken_price'] = kraken_price
# 	prices_ask['Kraken_ask'] = kraken_ask
# 	prices_bid['Kraken_bid'] = kraken_bid

# ######### Crypto.com api price ########
# def Cryptoprice():
# 	crypto_request = urllib.request.Request("https://api.crypto.com/v2/public/get-ticker?instrument_name=BTC_USDT")
# 	crypto_api_response = urllib.request.urlopen(crypto_request).read()
# 	crypto_api_json = json.loads(crypto_api_response)
# 	crypto_ask = crypto_api_json['result']['data'][0]['k']
# 	crypto_bid = crypto_api_json['result']['data'][0]['b']
# 	crypto_price = crypto_api_json['result']['data'][0]['a']
# 	current_price['Crypto_price'] = float(crypto_price)
# 	prices_ask['Crypto_ask'] = float(crypto_ask)
# 	prices_bid['Crypto_bid'] = float(crypto_bid)

# ######## Binance api price ########
# def Binanceprice():
# 	binance_request = urllib.request.Request('https://api.binance.com/api/v3/ticker/bookTicker?symbol=BTCUSDT')
# 	binance_api_response = urllib.request.urlopen(binance_request).read()
# 	binance_api_json = json.loads(binance_api_response)
# 	binance_ask = round(float(binance_api_json['askPrice']),2)
# 	binance_bid = round(float(binance_api_json['bidPrice']),2)
# 	prices_ask['Binance_ask'] = binance_ask
# 	prices_bid['Binance_bid'] = binance_bid
# 	price_req = requests.get("https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT")
# 	price_bin_loads = json.loads((price_req).text)
# 	binance_price = price_bin_loads['price']
# 	current_price['Binance_price'] = binance_price

# ######### BitFinex api price ##########
# def Finexprice():
# 	bitfinexurl = ("https://api-pub.bitfinex.com/v2/tickers?symbols=tBTCUSD")
# 	bitfinex_headers = {"accept": "application/json"}
# 	bitfinex_response = requests.get(bitfinexurl, headers=bitfinex_headers)
# 	bitfinex_load = (json.loads(bitfinex_response.text))
# 	bitfinask = (bitfinex_load[0][1])
# 	bitfinbid = (bitfinex_load[0][3])
# 	bitfinprice = (bitfinex_load[0][7])
# 	prices_ask['BitFinex_ask'] = bitfinask
# 	prices_bid['BitFinex_bid'] = bitfinbid
# 	current_price['BitFinex_price'] = bitfinprice

# ########## Upbit USD api price ##########
# def Upbitusdprice():
# 	up_url = "https://api.upbit.com/v1/orderbook?markets=USDT-BTC&depth=1" 
# 	up_headers = {"accept": "application/json"}
# 	up_response = requests.get(up_url, headers=up_headers)
# 	up_j = (json.loads(up_response.text))[0]
# 	up_ask = round(float(up_j['orderbook_units'][0]['ask_price']),2)
# 	up_bid = round(float(up_j['orderbook_units'][0]['bid_price']),2)
# 	prices_ask['Upbit_ask'] = up_ask
# 	prices_bid['Upbit_bid'] = up_bid
# 	########### current price###############
# 	priceurl = "https://api.upbit.com/v1/ticker?markets=USDT-BTC"
# 	priceheaders = {"accept": "application/json"}
# 	priceresponse = requests.get(priceurl, headers=priceheaders)
# 	upbitprice = json.loads(priceresponse.text)
# 	current_price['Upbit_price'] = upbitprice[0]['trade_price']

# ########## Upbit KRW api price ##########
# def Upbitkrwprice():
#     try:
#         krwup_url = "https://api.upbit.com/v1/orderbook?markets=KRW-BTC" 
#         krwup_headers = {"accept": "application/json"}
#         krwup_response = requests.get(krwup_url, headers=krwup_headers)
#         krwup_j = (json.loads(krwup_response.text))[0]
#         krw_ask_krw= float(krwup_j['orderbook_units'][0]['ask_price'])
#         krw_bid_krw = float(krwup_j['orderbook_units'][0]['bid_price'])
#         ########## KRW to USD ############
#         exurl = 'https://uk.finance.yahoo.com/quote/KRW=X?p=KRW=X&.tsrc=fin-srch'
#         expage = requests.get(exurl, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"})
#         exsoup = BeautifulSoup(expage.text, 'html.parser')
#         exprice = "1,419.79" #exsoup.find('fin-streamer', {'class': 'Fw(b) Fz(36px) Mb(-4px) D(ib)'}).text
#         exfloat = float(exprice.replace(',' , ''))


#         krw_ask = round(krw_ask_krw / exfloat,2)
#         krw_bid = round(krw_bid_krw / exfloat,2)
#         prices_ask['KRW_ask'] = krw_ask
#         prices_bid['KRW_bid'] = krw_bid

#         pricekrwurl = "https://api.upbit.com/v1/ticker?markets=KRW-BTC"
#         pricekrwheaders = {"accept": "application/json"}
#         pricekrwresponse = requests.get(pricekrwurl, headers=pricekrwheaders)
#         upbitpricekrw = json.loads(pricekrwresponse.text)
#         krwcurrentprice = int(upbitpricekrw[0]['trade_price'])
#         current_price["Upbitkrw_price"] = krwcurrentprice / exfloat
#     except:
#         ()

# ############ Indonesian upbit price ########
# def idrupbitprice():
#     try:
#         IDRup_url = 'https://id-api.upbit.com/v1/orderbook?markets=IDR-BTC' 
#         IDRup_headers = {"accept": "application/json"}
#         IDRup_response = requests.get(IDRup_url, headers=IDRup_headers)
#         IDRask = (json.loads(IDRup_response.text))[0]["orderbook_units"][0]["ask_price"]
#         IDRbid = (json.loads(IDRup_response.text))[0]["orderbook_units"][0]["bid_price"]
#         exurl = 'https://uk.finance.yahoo.com/quote/IDR=X?p=IDR=X&.tsrc=fin-srch'
#         expage = requests.get(exurl, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"})
#         exsoup = BeautifulSoup(expage.text, 'html.parser')
#         exprice = "15,945.76" # exsoup.find('fin-streamer', {'class': 'Fw(b) Fz(36px) Mb(-4px) D(ib)'}).text
#         exprice = exprice.replace(",", "")
#         prices_ask["idrupbit_ask"] = round((float(IDRask) / float(exprice)),2)
#         prices_bid["idrupbit_bid"] = round((float(IDRbid) / float(exprice)),2)
#         IDRcurrpriceurl = 'https://id-api.upbit.com/v1/ticker?markets=IDR-BTC'
#         IDRcurrpricer = requests.get(IDRcurrpriceurl, headers=IDRup_headers)
#         current_price["Idrupbit_price"] = round((float(IDRcurrpricer.json()[0]["trade_price"]) / float(exprice)),2)
#     except:
#           ()





# ############# Coinone buy api #############
# def coinonebuy():

#     ACCESS_TOKEN = os.environ['COINONE_ACCESS_TOKEN'] # api key
#     SECRET_KEY = bytes(os.environ['COINONE_SECRET_KEY'], 'utf-8') # secret key


#     def get_encoded_payload(payload):
#         payload['nonce'] = str(uuid.uuid4())

#         dumped_json = json.dumps(payload)
#         encoded_json = base64.b64encode(bytes(dumped_json, 'utf-8'))
#         return encoded_json


#     def get_signature(encoded_payload):
#         signature = hmac.new(SECRET_KEY, encoded_payload, hashlib.sha512)
#         return signature.hexdigest()


#     def get_response(action, payload):
#         url = '{}{}'.format('https://api.coinone.co.kr', action)

#         encoded_payload = get_encoded_payload(payload)

#         headers = {
#             'Content-type': 'application/json',
#             'X-COINONE-PAYLOAD': encoded_payload,
#             'X-COINONE-SIGNATURE': get_signature(encoded_payload),
#         }

#         http = httplib2.Http()
#         response, content = http.request(url, 'POST', headers=headers)

#         return content


#     print(get_response(action='/v2.1/order/limit', payload={
#         'access_token': ACCESS_TOKEN,
#         'quote_currency': 'KRW',
#         'target_currency': 'BTC',
#         'side': 'BUY',
#         'price': '4241000.0', # this would be the ask / bid price
#         'qty': '0.1', #$1000 worth of the coin
#         'limit_order_type': 'POST_ONLY'
#     }))

# ######### Bitexen buy api######### 
# def bitexenbuy():
#     timestamp = str(time.time())

#     def sign_request(apikey, secretkey, username, pass_phrase, timestamp, body):
#         if body:
#             data = body.decode('utf-8')
#             message = apikey + username + pass_phrase + timestamp + data
#         else:
#             message = apikey + username + pass_phrase + timestamp + "{}"

#         signature = hmac.new(str.encode(secretkey),
#                             msg=str.encode(message),
#                             digestmod=hashlib.sha256).hexdigest().upper()
#         return signature

#     url = "https://www.bitexen.com/api/v1/orders/"

#     headers = {
#         'ACCESS-USER': os.environ['BITEXEN_ACCESS_USER'],
#         'ACCESS-PASSPHRASE': os.environ['BITEXEN_ACCESS_PASSPHRASE'],
#         'ACCESS-TIMESTAMP': timestamp,
#         'ACCESS-SIGN': sign_request(os.environ['BITEXEN_ACCESS_KEY'], os.environ['BITEXEN_SECRET_KEY'], os.environ['BITEXEN_ACCESS_USER'], os.environ['BITEXEN_ACCESS_PASSPHRASE'], timestamp, None),
#         'ACCESS-KEY': os.environ['BITEXEN_ACCESS_KEY'],
#         'content-type': "application/json"
#         }

#     payload = {
#         'order_type': "market",
#         'market_code': "BTCTRY",
#         'volume': "10000",
#         'buy_sell': "B",
#         'price': "9300",
#         'client_id': 0,
#         'post_only': False,
#         'account_name': "Main"
#         }

#     response = requests.request("POST", url, data=payload, headers=headers)

#     print(response.text)
    
# ########### Coinbase buy api##########
# def coinbasebuy():
#     print("Coinbase")
#     conn = http.client.HTTPSConnection("api.coinbase.com")
#     order_id = np.random.randint(2**31)
#     payload = "{\"side\":\"BUY\",\"client_order_id\":" + "\"" + str(order_id) + "\"" + ",\"product_id\":\"BTC-USDT\",\"order_configuration\": {\"market_market_ioc\": {\"quote_size\": \"1000\"}}}"
#     timestamp = str(int(time.time())) 
#     secretKey = os.environ['COINBASE_API_SECRET']
#     message = timestamp + "POST" + "/api/v3/brokerage/orders" + payload
#     signature = hmac.new(secretKey.encode('utf-8'), message.encode('utf-8'), digestmod=hashlib.sha256).digest()
#     signature = signature.hex()
#     headers = {
#         'accept': 'application/json',
#         'CB-ACCESS-KEY': os.environ['COINBASE_API_KEY'],
#         'CB-ACCESS-SIGN': signature,
#         'CB-ACCESS-TIMESTAMP': timestamp,
#         "content-type": "application/json"
#     }
#     conn.request("POST", "/api/v3/brokerage/orders", payload, headers)
#     print(payload)
#     res = conn.getresponse()
#     data = res.read()
#     print(data.decode("utf-8"))
#     print("")
#     print("")
#     print("")

# ########### Kraken buy api##########
# def krakenbuy():
#     print("Kraken")
#     api_key = os.environ['KRAKEN_API_KEY']
#     api_secret = base64.b64decode(os.environ['KRAKEN_API_SECRET'])

#     api_domain = "https://api.kraken.com"
#     api_path = "/0/private/"

#     #TODO: UPDATE WITH YOUR ENDPOINT & PARAMETERS :)

#     api_endpoint = "AddOrder" 
#     api_parameters = "pair=xbteur&type=buy&ordertype=limit&price=5.00&volume=1" 


#     #EXAMPLES

#     #api_endpoint = "AddOrder" 
#     #api_parameters = "pair=xbteur&type=buy&ordertype=limit&price=5.00&volume=1" 

#     #api_endpoint = "AddOrder"
#     #api_parameters = "pair=xdgeur&type=sell&ordertype=limit&volume=3000&price=%2b10.0%" 

#     #api_endpoint = "AddOrder"
#     #api_parameters = "pair=xdgeur&type=buy&ordertype=market&volume=3000&userref=789" 

#     #api_endpoint = "Balance" #{"error":[]} IS SUCCESS-EMPTY BALANCE
#     #api_parameters = "" 

#     #api_endpoint = "QueryOrders" 
#     #api_parameters = "txid=OFUSL6-GXIIT-KZ2JDJ" 

#     #api_endpoint = "AddOrder"
#     #api_parameters = "pair=xdgusd&type=buy&ordertype=market&volume=5000"

#     #api_endpoint = "DepositAddresses"
#     #api_parameters = "asset=xbt&method=Bitcoin" 

#     #api_endpoint = "DepositMethods"
#     #api_parameters = "asset=eth" 

#     #api_endpoint = "WalletTransfer" 
#     #api_parameters = "asset=xbt&to=Futures Wallet&from=Spot Wallet&amount=0.0045" 

#     #api_endpoint = "TradesHistory"
#     #api_parameters = "start=1577836800&end=1609459200" 

#     #api_endpoint = "GetWebSocketsToken" 
#     #api_parameters = "" 

#     api_nonce = str(int(time.time()*1000))

#     api_postdata = api_parameters + "&nonce=" + api_nonce
#     api_postdata = api_postdata.encode('utf-8')

#     api_sha256Data = api_nonce.encode('utf-8') + api_postdata
#     api_sha256 = hashlib.sha256(api_sha256Data).digest()

#     api_hmacSha512Data = api_path.encode('utf-8') + api_endpoint.encode('utf-8') + api_sha256
#     api_hmacsha512 = hmac.new(api_secret, api_hmacSha512Data, hashlib.sha512)

#     api_sig = base64.b64encode(api_hmacsha512.digest())

#     api_url = api_domain + api_path + api_endpoint
#     api_request = urllib2.Request(api_url, api_postdata)
#     api_request.add_header("API-Key", api_key)
#     api_request.add_header("API-Sign", api_sig)
#     api_request.add_header("User-Agent", "Kraken REST API")

#     print("DEBUG DATA     : ")
#     print("api_url        : " + api_url)
#     print("api_endpoint   : " + api_endpoint)
#     #print("api_parameters : " + api_parameters)
#     print("api_postdata   : " + api_parameters + "&nonce=" + api_nonce)
#     #print("api_domain    : " + api_domain)
#     #print("api_path      : " + api_path)
#     #print("api_nonce     : " + api_nonce)
#     #print("api_sig       : " + str(api_sig))

#     api_reply = urllib2.urlopen(api_request).read()
#     api_reply = api_reply.decode()

#     print("API JSON DATA:")
#     print(api_reply)
#     print("")
#     print("")
#     print("")

# ########### Crypto buy api##########
# def cryptobuy():
#     print("Crypto.com")
#     BASE_URL = "https://api.crypto.com/v2/"
#     METHOD = "private/create-order"
#     API_KEY = os.environ['CRYPTO_COM_API_KEY']
#     SECRET_KEY = os.environ['CRYPTO_COM_SECRET_KEY']
#     req = {
#     "id": 11,
#     "method": METHOD,
#     "api_key": API_KEY,
#     "params": {
#         "instrument_name": "BTC_USDT",
#         "side": "BUY",
#         "type": "MARKET",
#         "quantity": 1.2},
#     "nonce": int(time.time() * 1000)
#     }

#     param_str = ""

#     MAX_LEVEL = 3


#     def params_to_str(obj, level):
#         if level >= MAX_LEVEL:
#             return str(obj)

#         return_str = ""
#         for key in sorted(obj):
#             return_str += key
#             if obj[key] is None:
#                 return_str += 'null'
#             elif isinstance(obj[key], list):
#                 for subObj in obj[key]:
#                     return_str += params_to_str(subObj, ++level)
#             else:
#                 return_str += str(obj[key])
#         return return_str


#     if "params" in req:
#         param_str = params_to_str(req['params'], 0)

#     payload_str = req['method'] + str(req['id']) + req['api_key'] + param_str + str(req['nonce'])

#     req['sig'] = hmac.new(bytes(str(SECRET_KEY), 'utf-8'),msg=bytes(payload_str, 'utf-8'),digestmod=hashlib.sha256).hexdigest()

#     def create_order():
#         create_order = requests.post(BASE_URL+METHOD,json=req,headers={"Content-Type":"application/json"})
#         return create_order
#     create_order_order = json.loads(create_order().text)
#     print(create_order_order)
#     print("")
#     print("")
#     print("")

# ########### Binance buy api##########
# def binancebuy():
#     print("Binance")
#     API_KEY = os.environ['BINANCE_API_KEY']
#     SECRET_KEY = os.environ['BINANCE_SECRET_KEY']

#     base_url = 'https://api.binance.com'

#     headers = {
#         'X-MBX-APIKEY' : API_KEY
#     }

#     PATH = 'api/v3/order'
#     timestamp = int(time.time() * 1000)
#     params = {
#         'symbol': 'BTCUSDT',
#         'side': 'BUY',
#         'type': 'MARKET',
#         'quantity': '10',
#         'timestamp': timestamp
#     }

#     query_string = urlencode(params)
#     params['signature'] = hmac.new(SECRET_KEY.encode('utf-8'), query_string.encode('utf-8'), hashlib.sha256).hexdigest()
#     url = urljoin(base_url, PATH)
#     r = requests.post(url, headers=headers, params=params)

#     print(r.json())
#     print("")
#     print("")
#     print("")

# ########### Bitfinex buy api##########
# def bitfinexbuy():
#     print("BitFinex")
#     BASE_URL = "https://api.bitfinex.com/" 
#     path = "v2/auth/w/order/submit" # Example endpoint can be changed to submit orders
#     ApiKey = os.environ['BITFINEX_API_KEY']
#     ApiSecret = os.environ['BITFINEX_API_SECRET']

#     nonce = str(int(time.time()) * 1000)

#     body = {"type": 'MARKET', "symbol": 'tBTCUSD', "amount": '0.1'} #"type": 'MARKET', "symbol": 'tBTCUSD', "price": '15', "amount": '0.1' ＜- You will need to specify the order details here in the body

#     sig = "/api/" + path + nonce + json.dumps(body)
#     h = hmac.new(ApiSecret.encode('utf8'), sig.encode('utf8'), hashlib.sha384)
#     sig = h.hexdigest()

#     auth = {
#             "bfx-nonce": nonce,
#             "bfx-apikey": ApiKey,
#             "bfx-signature": sig,
#             "content-type": "application/json"
#             }

#     response = requests.post(BASE_URL + path, headers=auth, data=json.dumps(body), verify=True)

#     print(json.dumps(response.json(),indent=2))
#     print("")
#     print("")
#     print("")

# ########### Upbit buy api##########
# def upbitbuy():
#     print("Upbit")
#     access_key = os.environ['UPBIT_OPEN_API_ACCESS_KEY']
#     secret_key = os.environ['UPBIT_OPEN_API_SECRET_KEY']
#     server_url = os.environ['UPBIT_OPEN_API_SERVER_URL']

#     params = {
#     'market': 'KRW-BTC',
#     'side': 'bid',
#     'ord_type': 'limit',
#     'price': '100.0',
#     'volume': '0.01'
#     }
#     query_string = unquote(urlencode(params, doseq=True)).encode("utf-8")

#     m = hashlib.sha512()
#     m.update(query_string)
#     query_hash = m.hexdigest()

#     payload = {
#         'access_key': access_key,
#         'nonce': str(uuid.uuid4()),
#         'query_hash': query_hash,
#         'query_hash_alg': 'SHA512',
#     }

#     jwt_token = jwt.encode(payload, secret_key)
#     authorization = 'Bearer {}'.format(jwt_token)
#     headers = {
#     'Authorization': authorization,
#     }

#     res = requests.post(server_url + '/v1/orders', json=params, headers=headers)
#     res.json()
#     print("")
#     print("")
#     print("")





# ######## CoinoneBalance ######## 
# def coinonebal():

#     ACCESS_TOKEN = os.environ['COINONE_ACCESS_TOKEN'] # api key
#     SECRET_KEY = bytes(os.environ['COINONE_SECRET_KEY'], 'utf-8') # secret key


#     def get_encoded_payload(payload):
#         payload['nonce'] = str(uuid.uuid4())

#         dumped_json = json.dumps(payload)
#         encoded_json = base64.b64encode(bytes(dumped_json, 'utf-8'))
#         return encoded_json


#     def get_signature(encoded_payload):
#         signature = hmac.new(SECRET_KEY, encoded_payload, hashlib.sha512)
#         return signature.hexdigest()


#     def get_response(action, payload):
#         url = '{}{}'.format('https://api.coinone.co.kr', action)

#         encoded_payload = get_encoded_payload(payload)

#         headers = {
#             'Content-type': 'application/json',
#             'X-COINONE-PAYLOAD': encoded_payload,
#             'X-COINONE-SIGNATURE': get_signature(encoded_payload),
#         }

#         http = httplib2.Http()
#         response, content = http.request(url, 'POST', headers=headers)

#         return content
    
#     print(get_response(action='/v2.1/account/balance/all', payload={
#         'access_token': ACCESS_TOKEN,
#     }))

# ######### KrakenBalance #########
# def krakenbal():
#     api_key = os.environ['KRAKEN_API_KEY']
#     api_secret = base64.b64decode(os.environ['KRAKEN_API_SECRET'])

#     api_domain = "https://api.kraken.com"
#     api_path = "/0/private/"

#     #TODO: UPDATE WITH YOUR ENDPOINT & PARAMETERS :)
#     api_endpoint = "Balance" #{"error":[]} IS SUCCESS-EMPTY BALANCE
#     api_parameters = "" 

#     api_nonce = str(int(time.time()*1000))

#     api_postdata = api_parameters + "&nonce=" + api_nonce
#     api_postdata = api_postdata.encode('utf-8')

#     api_sha256Data = api_nonce.encode('utf-8') + api_postdata
#     api_sha256 = hashlib.sha256(api_sha256Data).digest()

#     api_hmacSha512Data = api_path.encode('utf-8') + api_endpoint.encode('utf-8') + api_sha256
#     api_hmacsha512 = hmac.new(api_secret, api_hmacSha512Data, hashlib.sha512)

#     api_sig = base64.b64encode(api_hmacsha512.digest())

#     api_url = api_domain + api_path + api_endpoint
#     api_request = urllib2.Request(api_url, api_postdata)
#     api_request.add_header("API-Key", api_key)
#     api_request.add_header("API-Sign", api_sig)
#     api_request.add_header("User-Agent", "Kraken REST API")

#     print("DEBUG DATA     : ")
#     print("api_url        : " + api_url)
#     print("api_endpoint   : " + api_endpoint)
#     #print("api_parameters : " + api_parameters)
#     print("api_postdata   : " + api_parameters + "&nonce=" + api_nonce)
#     #print("api_domain    : " + api_domain)
#     #print("api_path      : " + api_path)
#     #print("api_nonce     : " + api_nonce)
#     #print("api_sig       : " + str(api_sig))

#     api_reply = urllib2.urlopen(api_request).read()
#     api_reply = api_reply.decode()

#     print("API JSON DATA:")
#     print(api_reply)

# ######### BitexenBalance ###########
# def bitexenbal():
#     url = "https://www.bitexen.com/api/v1/balance/Main/"

#     headers = {
#         'ACCESS-USER': os.environ['BITEXEN_ACCESS_USER'],
#         'ACCESS-PASSPHRASE': os.environ['BITEXEN_ACCESS_PASSPHRASE'],
#         'ACCESS-TIMESTAMP': timestamp,
#         'ACCESS-SIGN': sign_request(os.environ['BITEXEN_ACCESS_KEY'], os.environ['BITEXEN_SECRET_KEY'], os.environ['BITEXEN_ACCESS_USER'], os.environ['BITEXEN_ACCESS_PASSPHRASE'], timestamp, None),
#         'ACCESS-KEY': os.environ['BITEXEN_ACCESS_KEY'],
#         'content-type': "application/json"
#         }

#     response = requests.request("GET", url, headers=headers)

#     print(response.text)

# ########### UpbitBalance ###########
# def upbitbal():
#     access_key = os.environ['UPBIT_OPEN_API_ACCESS_KEY']
#     secret_key = os.environ['UPBIT_OPEN_API_SECRET_KEY']
#     server_url = os.environ['UPBIT_OPEN_API_SERVER_URL']

#     payload = {
#         'access_key': access_key,
#         'nonce': str(uuid.uuid4()),
#     }

#     jwt_token = jwt.encode(payload, secret_key).decode('utf-8')
#     authorize_token = 'Bearer {}'.format(jwt_token)
#     headers = {"Authorization": authorize_token}

#     res = requests.get(server_url + "/v1/accounts", headers=headers)

#     print(res.json())

# ########## CoinbaseBalance##########
# def CoinbaseBTCbalance():
#     conn = http.client.HTTPSConnection("api.coinbase.com")
#     timestamp = str(int(time.time())) 
#     secretKey = os.environ['COINBASE_API_SECRET']
#     payload = ""
#     message = timestamp + "GET" + "/api/v3/brokerage/accounts/f2973d88-dd5a-56fe-896b-2eb8ee29f475" + payload
#     signature = hmac.new(secretKey.encode('utf-8'), message.encode('utf-8'), digestmod=hashlib.sha256).digest()
#     signature = signature.hex()
#     headers = {
#         'accept': 'application/json',
#         'CB-ACCESS-KEY': os.environ['COINBASE_API_KEY'],
#         'CB-ACCESS-SIGN': signature,
#         'CB-ACCESS-TIMESTAMP': timestamp,
#         "content-type": "application/json"
#     }
#     conn.request("GET", "/api/v3/brokerage/accounts/f2973d88-dd5a-56fe-896b-2eb8ee29f475",payload, headers)
#     res = conn.getresponse()
#     data = res.read()
#     jsondataBTC = json.loads(data.decode("utf-8"))
#     print(jsondataBTC["account"]["currency"])
#     print(jsondataBTC["account"]["available_balance"]["value"])
	
# ########## CoinbaseBalance############
# def CoinbaseGBPbalance():
#     conn = http.client.HTTPSConnection("api.coinbase.com")
#     timestamp = str(int(time.time())) 
#     secretKey = os.environ['COINBASE_API_SECRET']
#     payload = ""
#     message = timestamp + "GET" + "/api/v3/brokerage/accounts/d916bc97-f682-53fa-af8b-7efca772f5d2" + payload
#     signature = hmac.new(secretKey.encode('utf-8'), message.encode('utf-8'), digestmod=hashlib.sha256).digest()
#     signature = signature.hex()
#     headers = {
#         'accept': 'application/json',
#         'CB-ACCESS-KEY': os.environ['COINBASE_API_KEY'],
#         'CB-ACCESS-SIGN': signature,
#         'CB-ACCESS-TIMESTAMP': timestamp,
#         "content-type": "application/json"
#     }
#     conn.request("GET", "/api/v3/brokerage/accounts/d916bc97-f682-53fa-af8b-7efca772f5d2",payload, headers)
#     res = conn.getresponse()
#     data = res.read()
#     jsonGBPCoin = (json.loads(data.decode("utf-8")))
#     print(jsonGBPCoin["account"]["currency"])
#     print(jsonGBPCoin["account"]["available_balance"]["value"])

# """
# Buy on the ASK
# then transfer
# to the BID account and convert there to tether or USD coin 
# Then transfer stable coin to the next ASK 
# buy more ASK 
# at the money in the account then 
# transfer to the BID and sell there.
# """

# for i in range(1):
# 	Coinbaseprice()
# 	Krakenprice()
# 	Cryptoprice()
# 	Binanceprice()
# 	Finexprice()
# 	Upbitkrwprice()
# 	cexprice()
# 	idrupbitprice()
# 	coinoneprice()
# 	Bitexenprice()

# 	print(current_price)
# 	sort_ask_orders = sorted(prices_ask.items(), key=lambda x: x[1])
# 	print(sort_ask_orders)
# 	sort_bid_orders = sorted(prices_bid.items(), key=lambda x: x[1])
# 	print(sort_bid_orders)


# 	arbitrage = int(sort_bid_orders[9][1]) - int(sort_ask_orders[0][1])
# 	print(sort_ask_orders[0],"-", sort_bid_orders[9], '= $' , arbitrage)

# 	for item in sort_ask_orders:
# 		askitem = item #making the program cycle through the different ask options and determine the most profit. 

	
# 	if sort_ask_orders[0][0] == "Crypto_ask":
# 		fees_taker = crypto_taker
# 		transferfee = 0.0005
# 		price = current_price['Crypto_price']
# 		print("c")
# 	elif sort_ask_orders[0][0] == "Coinbase_ask":
# 		fees_taker = coinbase_taker
# 		transferfee = 0.00002
# 		price = current_price['Coinbase_price']
# 		print("coin")
# 	elif sort_ask_orders[0][0] == "Binance_ask":
# 		fees_taker = binance_taker
# 		transferfee = 0.0002
# 		price = current_price['Binance_price']
# 		print("bin")
# 	elif sort_ask_orders[0][0] == "Upbit_ask":
# 		fees_taker = upbit_taker
# 		transferfee = 0.0005
# 		price = current_price['Upbit_price']
# 		print("upbit")
# 	elif sort_ask_orders[0][0] == "BitFinex_ask":
# 		fees_taker = finex_taker
# 		transferfee = 0.0004
# 		price = current_price['BitFinex_price']
# 		print("finex")
# 		price = current_price['Crypto_price']
# 	elif sort_ask_orders[0][0] == "KRW_ask":
# 		fees_taker = upbit_taker
# 		transferfee = 0.0005
# 		price = current_price['Upbitkrw_price']
# 		print("krw")
# 	elif sort_ask_orders[0][0] == "CEX_ask":
# 		transferfee = 0.0005
# 		fees_taker = cex_taker
# 		price = current_price["CEX_price"]
# 		print("Cex")
# 	elif sort_ask_orders[0][0] == "Wazir_ask":
# 		print("Waz")
# 		transferfee = 0.0006
# 		fees_taker = wazir_taker
# 		price = current_price['Wazir_price']
# 	elif sort_ask_orders[0][0] == "idrupbit_ask":
# 		print("idr")
# 		transferfee = 0.0005
# 		fees_taker = upbit_taker
# 		price = current_price['Idrupbit_price']
# 	elif sort_ask_orders[0][0] == "Coinone_ask":
# 		print("one")
# 		transferfee = 0.0015
# 		fees_taker = one_taker
# 		price = current_price["Coinone_price"]
# 	else:
# 		fees_taker = kraken_taker
# 		print("k")
# 		transferfee = 0.00001
# 		price = current_price['Kraken_price']

	
# 	if sort_bid_orders[9][0] == "Crypto_bid":
# 		fees_maker = crypto_maker
# 		secondtransferfee = 0.0005
# 		currentpricebid = current_price['Crypto_price']
# 		print("cry")
# 	elif sort_bid_orders[9][0] == "Coinbase_bid":
# 		fees_maker = coinbase_maker
# 		secondtransferfee = 0.00002
# 		currentpricebid = current_price['Coinbase_price']
# 		print("c")
# 	elif sort_bid_orders[9][0] == "Binance_bid":
# 		fees_maker = binance_maker
# 		secondtransferfee = 0.0002
# 		currentpricebid = current_price['Binance_price']
# 		print("b")
# 	elif sort_bid_orders[9][0] == "Upbit_bid":
# 		fees_maker = upbit_maker
# 		secondtransferfee = 0.0005
# 		currentpricebid = current_price['Upbit_price']
# 		print("u")
# 	elif sort_bid_orders[9][0] == "BitFinex_bid":
# 		fees_maker = finex_maker
# 		secondtransferfee = 0.0004
# 		currentpricebid = current_price['BitFinex_price']
# 		print("bf")
# 	elif sort_bid_orders[9][0] == "Kraken_bid":
# 		fees_maker = kraken_maker
# 		secondtransferfee = 0.00001
# 		currentpricebid = current_price['Kraken_price']
# 		print("k")
# 	elif sort_bid_orders[9][0] == "CEX_bid":
# 		print("Cex")
# 		fees_maker = kraken_maker
# 		secondtransferfee = 0.0005
# 		currentpricebid = current_price['CEX_price']
# 	elif sort_bid_orders[9][0] == "Wazir_bid":
# 		print("Waz")
# 		secondtransferfee = 0.0006
# 		fees_maker = wazir_maker
# 		currentpricebid = current_price['Wazir_price']
# 	elif sort_bid_orders[9][0] == "idrupbit_bid":
# 		print("idr")
# 		secondtransferfee = 0.0005
# 		fees_maker = upbit_maker
# 		currentpricebid = current_price['Idrupbit_price']
# 	elif sort_bid_orders[9][0] == "Coinone_bid":
# 		print("one")
# 		secondtransferfee = 0.0015
# 		fees_maker = one_maker
# 		currentpricebid = current_price['Coinone_price']
# 	else:
# 		secondtransferfee = 0.0005
# 		currentpricebid = current_price['Upbitkrw_price']
# 		fees_maker = upbit_maker
# 		print("krw")

# 	firstfees = ((money_invested - (money_invested * fees_taker)) - (transferfee * float(price)))
# 	totalarbitrage = ((firstfees / int(sort_ask_orders[0][1])) * arbitrage)
# 	totalprofit = (totalarbitrage + firstfees)
# 	afterfeesprofit = (totalprofit * (1 - fees_maker) - firstfees) - (transferfee * currentpricebid)
# 	if afterfeesprofit > 5:
# 		print("Possible $", round(afterfeesprofit,3))
# 	else:
# 		print("Too low $", round(afterfeesprofit,3))

# et = time.time()
# elapsed_time = et - st
# print('Execution time:', elapsed_time, 'seconds')
# if elapsed_time > 8:
# 	print('Took too long')
# else:
# 	print('In time')

# # COINBASE IS MUCH LOWER FEES THAT BITFINEX, REMOVE FINEX AND TRY THE OTHER EXCHANGES









# """
# elif sort_ask_orders[0][0] == "Bitexen_ask":
# 	print("exe")
# 	transferfee = 
# 	fees_taker = exen_taker
# 	price = current_price["Bitexen_price"]

# elif sort_bid_orders[9][0] == "Bitexen_bid":
# 	print("exe")
# 	secondtransferfee = 
# 	fees_maker = exen_maker
# 	currentpricebid = current_price['Bitexen_price']





# #Coinbase	Verified
# #Kraken		Verified
# #Binance	Verified
# #Crypto.com Verified
# #Bitexen 
# #Coinone
# #Bitfinex
# #IDRupbit

# """

# #Coinbase transfer to another crypto adress
# def coinbasetransfer():
#     conn = http.client.HTTPSConnection("api.exchange.coinbase.com")
#     payload = ''
#     headers = {
#     'Content-Type': 'application/json'
#     }
#     conn.request("POST", "/withdrawals/crypto", payload, headers)
#     res = conn.getresponse()
#     data = res.read()
#     print(data.decode("utf-8"))
#     #https://docs.cloud.coinbase.com/exchange/reference/exchangerestapi_postwithdrawcrypto


# #Coinbase transfer tether into bitcoin
# def coinbasecurrconvert():
#     conn = http.client.HTTPSConnection("api.exchange.coinbase.com")
#     payload = json.dumps({
#     "from": "USDT",
#     "to": "BTC",
#     "amount": "all",
#     "profile_id": "main"
#     })
#     headers = {
#     'Content-Type': 'application/json'
#     }
#     conn.request("POST", "/conversions", payload, headers)
#     res = conn.getresponse()
#     data = res.read()
#     print(data.decode("utf-8"))


# #Bitexen BTC to TRY sell
# def bitexenBTCtoTRY():
#     url = "https://www.bitexen.com/api/v1/orders/"

#     headers = {
#         'ACCESS-USER': os.environ['BITEXEN_ACCESS_USER'],
#         'ACCESS-PASSPHRASE': os.environ['BITEXEN_ACCESS_PASSPHRASE'],
#         'ACCESS-TIMESTAMP': timestamp,
#         'ACCESS-SIGN': sign_request(os.environ['BITEXEN_ACCESS_KEY'], os.environ['BITEXEN_SECRET_KEY'], os.environ['BITEXEN_ACCESS_USER'], os.environ['BITEXEN_ACCESS_PASSPHRASE'], timestamp, None),
#         'ACCESS-KEY': os.environ['BITEXEN_ACCESS_KEY'],
#         'content-type': "application/json"
#         }

#     payload = {
#         'order_type': "market",
#         'market_code': "BTCTRY",
#         'volume': "0.05", # volume of bitcoin I have(my money / current price)
#         'buy_sell': "S",
#         'price': "0",# market order
#         'client_id': 0,
#         'post_only': False,
#         'account_name': "Main"
#         }

#     response = requests.request("POST", url, data=payload, headers=headers)

#     print(response.text)


# #Bitexen buy tether with TRY
# def bitexenTRYtoUSDT():

#     url = "https://www.bitexen.com/api/v1/orders/"

#     headers = {
#         'ACCESS-USER': os.environ['BITEXEN_ACCESS_USER'],
#         'ACCESS-PASSPHRASE': os.environ['BITEXEN_ACCESS_PASSPHRASE'],
#         'ACCESS-TIMESTAMP': timestamp,
#         'ACCESS-SIGN': sign_request(os.environ['BITEXEN_ACCESS_KEY'], os.environ['BITEXEN_SECRET_KEY'], os.environ['BITEXEN_ACCESS_USER'], os.environ['BITEXEN_ACCESS_PASSPHRASE'], timestamp, None),
#         'ACCESS-KEY': os.environ['BITEXEN_ACCESS_KEY'],
#         'content-type': "application/json"
#         }

#     payload = {
#         'order_type': "market",
#         'market_code': "USDTTRY",
#         'volume': "10000", # how much TRY I have
#         'buy_sell': "B",
#         'price': "0",
#         'client_id': 0,
#         'post_only': False,
#         'account_name': "Main"
#         }

#     response = requests.request("POST", url, data=payload, headers=headers)

#     print(response.text)





url = "https://api.exchange.coinbase.com/products/btc-usd/ticker"
headers = {"accept": "application/json"}
response = json.loads(requests.get(url, headers=headers).text)
price = response['price']
ask = response['ask']
bid = response['bid']
current_price['Coinbase_price'] = float(price)
prices_ask['Coinbase_ask'] = float(ask)
prices_bid['Coinbase_bid'] = float(bid)


bitexen = requests.get('https://www.bitexen.com/api/v1/order_book/BTCTRY/')
tryurl = 'https://finance.yahoo.com/quote/TRY=X/'
trypage = requests.get(tryurl, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"})
trysoup = BeautifulSoup(trypage.text, 'html.parser')
tryprice = "34.74" #trysoup.find('fin-streamer', {'class': 'Fw(b) Fz(36px) Mb(-4px) D(ib)'}).text
tryfloat = float(tryprice.replace('' , ''))
prices_bid["Bitexen_bid"] = round((float(bitexen.json()["data"]["ticker"]["bid"]) / tryfloat),2)
prices_ask["Bitexen_ask"] = round((float(bitexen.json()["data"]["ticker"]["ask"]) / tryfloat),2)
current_price["Bitexen_price"] = round((float(bitexen.json()["data"]["ticker"]["last_price"]) / tryfloat),2)


fees_taker = coinbase_taker
transferfee = 0.00002
price = current_price['Coinbase_price']

secondtransferfee = 0.0005
fees_maker = exen_maker
currentpricebid = current_price['Bitexen_price']

print(price - currentpricebid)


#coinbasebuy()
#bitexenbuy()

#CoinbaseBTCbalance()
#CoinbaseGBPbalance()

#bitexenbal()







def startalgo(startingmoney):
    fees_taker = coinbase_taker
    transferfee = 0.00002
    price = current_price['Coinbase_price']

    secondtransferfee = 0.0005
    fees_maker = exen_maker
    currentpricebid = current_price['Bitexen_price']

    url = "https://api.exchange.coinbase.com/products/btc-usd/ticker"
    headers = {"accept": "application/json"}
    response = json.loads(requests.get(url, headers=headers).text)
    coinbaseprice = response['price']
    coinbaseask = response['ask']
    coinbasebid = response['bid']

    bitexen = requests.get('https://www.bitexen.com/api/v1/order_book/BTCTRY/')
    tryurl = 'https://finance.yahoo.com/quote/TRY=X/'
    trypage = requests.get(tryurl, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36"})
    trysoup = BeautifulSoup(trypage.text, 'html.parser')
    tryprice = trysoup.find('fin-streamer', {'class': 'Fw(b) Fz(36px) Mb(-4px) D(ib)'}).text
    tryfloat = float(tryprice.replace(',' , ''))
    bitexenbid = round((float(bitexen.json()["data"]["ticker"]["bid"]) / tryfloat),2)
    bitexenask = round((float(bitexen.json()["data"]["ticker"]["ask"]) / tryfloat),2)
    bitexenprice = round((float(bitexen.json()["data"]["ticker"]["last_price"]) / tryfloat),2)

    buyoncoinbase = startingmoney * (1 - fees_taker) # money after purchasing on coinbase
    transfertobitexen = buyoncoinbase * (1 - fees_maker) # money after transfering to bitexen






	
