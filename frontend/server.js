const express = require('express');
const axios = require('axios');
const cors = require('cors');
const path = require('path');

const app = express();
const PORT = 3000;
const BACKEND_URL = 'http://localhost:8000';

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

// Proxy endpoint to FastAPI backend
app.post('/api/movie', async (req, res) => {
    try {
        const { query } = req.body;
        
        if (!query || query.trim() === '') {
            return res.status(400).json({ 
                success: false, 
                response: 'Please enter a movie name' 
            });
        }

        const response = await axios.post(`${BACKEND_URL}/movie`, {
            query: query
        });

        res.json(response.data);
    } catch (error) {
        console.error('Error calling backend:', error.message);
        res.status(500).json({ 
            success: false, 
            response: 'Failed to fetch movie info. Is the backend running?' 
        });
    }
});

// Health check
app.get('/api/health', async (req, res) => {
    try {
        const response = await axios.get(`${BACKEND_URL}/health`);
        res.json({ frontend: 'ok', backend: response.data.status });
    } catch (error) {
        res.json({ frontend: 'ok', backend: 'unreachable' });
    }
});

app.listen(PORT, () => {
    console.log(`Frontend server running at http://localhost:${PORT}`);
});