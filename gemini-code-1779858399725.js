async function loadAnalysis(ticker) {
    try {
        const response = await fetch(`http://127.0.0.1:8000/api/analyze/${ticker}`);
        const data = await response.json();
        
        // Update Unified Summary
        document.querySelector('.text-2xl.font-bold').innerText = `Fundamental Synthesis Matrix: ${ticker}`;
        document.querySelector('.text-emerald-400').innerText = data.ai_signal;
        document.querySelector('.text-blue-400.font-mono').innerText = `${data.confidence_score}%`;
        document.querySelector('p.text-slate-300').innerHTML = `<strong class="text-white">Synthesized Thesis:</strong> ${data.unified_thesis}`;
        
        // Example Update: Vector 1 (Earnings Call)
        // Repeat this query selector pattern for all 7 card elements dynamically
        const earningsCard = document.querySelector('h3:contains("1. Earnings Calls")').parentElement;
        earningsCard.querySelector('p').innerText = data.earnings_calls.extraction_summary;
        earningsCard.nextElementSibling.querySelector('span:last-child').innerText = data.earnings_calls.status_tag;
        
    } catch (error) {
        console.error("Error loading synthesis matrix:", error);
    }
}

// Trigger analysis on window load
window.onload = () => {
    lucide.createIcons();
    loadAnalysis('NVDA');
};