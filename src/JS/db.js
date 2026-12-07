
import pg from 'pg';
import dotenv from 'dotenv';
import path from 'node:path';

dotenv.config({
    path: './db.env'
});
console.log("Working directory:", process.cwd());
console.log("Env path:", path.resolve('../../db.env'));

const { Pool } = pg;

const pool = new Pool({
    host: process.env.DB_HOST,
    port: process.env.DB_PORT,
    database: process.env.DB_NAME,
    user: process.env.DB_USER,
    password: process.env.DB_PASSWORD
});

export {pool};
