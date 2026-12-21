const express = require('express');
const fs = require('fs/promises');
const path = require('path');


const app = express();

app.get('/health',(req,res) => {
    res.json({status : 'ok'});
});

app.get('/vessels' , async (req,res) => {
    try{
        const Vesselsdata = process.env.VesselsData || 
        path.join(__dirname, '..','..','..','week2','day1-python-basics','data','vessels.csv')

        const rawCSV = await fs.readFile(Vesselsdata, 'utf8');
        res.type('text/plain').send(rawCSV);

    } catch (err){
        res.status(500).json({error:'Failed to read CSV file'}); 
    }
});


const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on http://localhost:${PORT}`)
})







