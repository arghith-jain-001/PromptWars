document.addEventListener('DOMContentLoaded', () => {
    const decodeBtn = document.getElementById('decode-btn');
    const resetBtn = document.getElementById('reset-btn');
    const alertInput = document.getElementById('alert-input');
    
    const inputView = document.getElementById('input-view');
    const loadingView = document.getElementById('loading-view');
    const resultsView = document.getElementById('results-view');
    const markdownOutput = document.getElementById('markdown-output');

    decodeBtn.addEventListener('click', async () => {
        const alertText = alertInput.value.trim();
        if (!alertText) return;

        // Hide input, show loading
        inputView.style.display = 'none';
        loadingView.style.display = 'block';

        try {
            const response = await fetch('http://localhost:8000/api/decode-alert', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ transit_alert: alertText })
            });

            const data = await response.json();
            
            // Hide loading, show results
            loadingView.style.display = 'none';
            resultsView.style.display = 'flex';
            
            // Parse and display markdown
            if (data.markdown) {
                markdownOutput.innerHTML = marked.parse(data.markdown);
            } else {
                markdownOutput.innerHTML = '<p>Error: Invalid response format</p>';
            }

        } catch (error) {
            loadingView.style.display = 'none';
            resultsView.style.display = 'flex';
            markdownOutput.innerHTML = `<p>Error connecting to the dispatcher: ${error.message}</p>`;
        }
    });

    resetBtn.addEventListener('click', () => {
        resultsView.style.display = 'none';
        inputView.style.display = 'flex';
        alertInput.value = '';
        alertInput.focus();
    });
});
