import http from 'node:http';
import { createServer as createViteServer } from 'vite';
import {getStockInfo} from "./src/pythonWrapper.js"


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
