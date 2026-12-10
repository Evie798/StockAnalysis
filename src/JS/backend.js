import http from 'node:http';
import { createServer as createViteServer } from 'vite';
import {getStockInfo, getPrediction} from "./pythonWrapper.js";
import {pool} from '../JS/db.js';
import { json } from 'node:stream/consumers';
import {isClean} from './security.js'

// check for existing connection to Database
console.log("Backend DB_PASSWORD exists:",
    typeof process.env.DB_PASSWORD === 'string'
);

console.log("Backend DB_NAME:",
    process.env.DB_NAME
);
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
        
if (url.pathname === '/db/stocklist') {
    const query = url.searchParams.get('query');
    
    

    try {
        let result;

        if (!query || !isClean(query)) {
            result = await pool.query(
                'SELECT * FROM stocks'
            );
        } else {
            result = await pool.query(
                `SELECT * FROM stocks
                 WHERE company_name ILIKE $1
                 OR ticker ILIKE $1`,
                [`%${query}%`]
            );
        }

        res.writeHead(200, {
            'Content-Type': 'application/json'
        });

        res.end(JSON.stringify(result.rows));
        return;

    } catch (error) {
        console.error(error);

        res.writeHead(500, {
            'Content-Type': 'application/json'
        });

        res.end(JSON.stringify({
            error: 'Database error'
        }));

        return;
    }
}
if (url.pathname === '/db/model') {
    const query = url.searchParams.get('model');
    
    

    try {
        let result;

        if (isClean(query)) {
            result = await pool.query(
                'SELECT * FROM Models'
            );
        } else {
            return;
        }

        res.writeHead(200, {
            'Content-Type': 'application/json'
        });

        res.end(JSON.stringify(result.rows));
        return;

    } catch (error) {
        console.error(error);

        res.writeHead(500, {
            'Content-Type': 'application/json'
        });

        res.end(JSON.stringify({
            error: 'Database error'
        }));

        return;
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
