const express = require("express")
const { exec } = require("child_process")
const fs = require("fs");
const axios = require("axios");
const app = express()
const port = Number(process.env.PORT) || 3000;


const VStorage_file_path = process.env.VSTORAGE_PATH || "../vstorage"
const storage_url = process.env.STORAGE_URL || 'http://127.0.0.1:5000/log'


const getRootFreeMb = () => {
    return new Promise((resolve, reject) => {
        exec("df -kP /", (err, stdout) => {
            if (err) return reject(err);
            const lines = stdout.trim().split("\n");
            const parts = lines[lines.length - 1].split(/\s+/);
            const availableKB = parseInt(parts[3], 10);
            const freeMB = Math.floor(availableKB / 1024);
            resolve(freeMB);
        })
    })
}

app.get('/', (req, res) => {
    res.send("Hello world!")
})

app.get("/status", async (req, res) => {
    try {
        const freeMb = await getRootFreeMb()
        const uptime = process.uptime() / 3600
        const timestamp = new Date().toISOString()
        record = `${timestamp}: uptime ${Number(uptime.toFixed(2))} hours, free disk in root: ${freeMb} MBytes`

        axios.post(storage_url, record, {
            headers: {"Content-Type": "text/plain"}
        })
        .then(() => console.log("Record posted successfully"))
        .catch(err => console.error("Error posting record:", err.message));

        fs.appendFile(VStorage_file_path, record + "\n", (err) => {
            if (err) console.error("Error writing to file:", err.message);
            else console.log(`Record appended to ${VStorage_file_path}`);
        });

        res.type('text/plain')
        res.send(record)
    } catch (e) {
        res.status(500).json({ error: e.message });
    }
})

app.listen(port, () => {
    console.log('Example app started and listening')
})