const API_URL = 'http://localhost:5000';

window.onload = loadNews;

async function loadNews() {
    try {
        const res = await fetch(`${API_URL}/news`);
        const data = await res.json();
        
        const container = document.getElementById('news-list');
        container.innerHTML = '';
        
        data.articles.forEach(news => {
            const card = document.createElement('div');
            card.className = 'card';
            card.onclick = () => viewDetails(news.news_id);
            card.innerHTML = `
                <h4>${news.title}</h4>
                <span class="tag">${news.category}</span>
                <span class="tag">${news.subcategory}</span>
            `;
            container.appendChild(card);
        });
    } catch (err) {
        console.error(err);
    }
}

async function viewDetails(newsId) {
    try {
        // 1. Get Details
        const res = await fetch(`${API_URL}/news/${newsId}`);
        const news = await res.json();
        
        const details = document.getElementById('details-panel');
        details.classList.remove('hidden');
        
        document.getElementById('news-content').innerHTML = `
            <h2>${news.title}</h2>
            <div style="margin-bottom:10px">
                <span class="tag">${news.category}</span>
            </div>
            <p>${news.abstract}</p>
            <a href="${news.url}" target="_blank">Read original source</a>
        `;
        
        // 2. Get Recommendations
        getRecommendations(newsId);
        
    } catch (err) {
        alert("Error loading news details");
    }
}

async function getRecommendations(newsId) {
    const list = document.getElementById('rec-list');
    list.innerHTML = 'Loading...';
    
    try {
        const res = await fetch(`${API_URL}/recommend?news_id=${newsId}`);
        const data = await res.json();
        
        list.innerHTML = '';
        if(data.recommendations) {
            data.recommendations.forEach(rec => {
                const item = document.createElement('div');
                item.className = 'rec-item';
                item.onclick = () => viewDetails(rec.news_id);
                item.innerHTML = `
                    <div>${rec.title}</div>
                    <div class="score">${(rec.score * 100).toFixed(0)}% Match</div>
                `;
                list.appendChild(item);
            });
        }
    } catch (err) {
        list.innerHTML = 'Failed to load recommendations';
    }
}

function closeDetails() {
    document.getElementById('details-panel').classList.add('hidden');
}