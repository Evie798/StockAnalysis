import http from 'node:http';
import { createServer as createViteServer } from 'vite';
import {getStockInfo, getPrediction} from "./pythonWrapper.js";
import {pool} from '../JS/db.js';
import { json } from 'node:stream/consumers';

async function startServer() {

  
    const vite = await createViteServer({
        server: {
            middlewareMode: true
        },
        appType: 'spa'
    });

    const server = http.createServer(async (req, res) => {

        const url = new URL(req.url, 'http://localhost');

        // --------------------------------
        // Backend API routes
        // --------------------------------

        if (url.pathname === '/api/stock') {

            const ticker = url.searchParams.get('stock');

            res.writeHead(200, {
                'Content-Type': 'application/json'
            });
            const result = await getStockInfo(ticker);


            res.end(JSON.stringify(
                result
            ));

            return;
        }
        if (url.pathname === '/api/stock/model'){
            const ticker = url.searchParams.get('stock');
            const model = url.searchParams.get('model');
            res.writeHead(200, {
                'Content-Type': 'application/json'
            });
            const result = await getPrediction(ticker, model);

            res.end(JSON.stringify(
                result
            ));

            return;
        }
        if (url.pathname === '/db/stocklist'){
            const query = url.searchParams.get('query');
            try{
            if (!query){
                result = await pool.query("SELECT * FROM Stocks");
            }
            else{
               result = await pool.query("SELECT * FROM Stocks WHERE Name Contains "+query+"OR Ticker CONTAINS "+ query); 
            }
            return JSON.stringify(result.rows);
        }
        catch (error) {
            console.error(error);
            res.status(500).json({ error: 'Database error' });
    }
        }

        

        vite.middlewares(req, res, (error) => {
            if (error) {
                console.error(error);
                res.writeHead(500);
                res.end('Internal Server Error');
            }
        });

    });

    server.listen(80, '127.0.0.1', () => {
        console.log('Server running on http://127.0.0.1');
    });
}

startServer();
