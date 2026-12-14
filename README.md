This is the back and frontend to a web based stock analysis application

it runs on node.js, uses vue.js and uses AI models with pytorch

to run, install all rquired modules and type

```bash
npm start
```

to run the server, and 

```bash
python PyToJS.py
```
Alterntively, you can run start_all.bat to do it in windows.
# getting an API 
get an API key from alphavantage.co and create the file:
```json 
{"APIKEY":"your key"}
```
, this should be stored in src/python

# adding Postgres
install Postgress and create a .env file inside your main folder. call it "db.env"
