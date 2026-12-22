const express = require('express');
const fs = require('fs/promises');
const path = require('path');

const app = express();

app.get('/health', (req,res) => {
    res.json({status : 'ok'});
});

app.get('/vessels', async (req,res) => {
    try {
        const vesselsData = process.env.vesselsData ||
        path.join(__dirname, '..','..','..','week2','day1-python-basics','data','vessels.csv');

        const RawCSV = await fs.readFile(vesselsData,'utf8');
        res.type('text/plain').send(RawCSV);
 
    } catch (error) {
        res.status(500).json({error:'Failed to read csv file'});
    }

});

const PORT = process.env.PORT || 8080;
app.listen(PORT, () =>{
    console.log(`Server is running on http://localhost:${PORT}`);
});




