function fetchNews() {
    const interests = document.getElementById('interests').value;

    if (!interests) {
        alert('Please enter at least one interest!');
        return;
    }

    fetch('/get_news', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({interests})
    })
    .then(response => response.json())
    .then(data => {
        const container = document.getElementById('news-container');
        container.innerHTML = '';

        if (data.status === 'success') {
            data.articles.forEach(article => {
                const div = document.createElement('div');
                div.className = 'article';
                div.innerHTML = `
                    <h3><a href="${article.url}" target="_blank">${article.title}</a></h3>
                    <p>${article.description || ''}</p>
                `;
                container.appendChild(div);
            });
        } else {
            container.innerHTML = '<p>Failed to fetch news. Try again later.</p>';
        }
    });
}
