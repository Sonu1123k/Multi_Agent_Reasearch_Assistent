// PDF Export Configuration
const pdfOptions = {
    margin: 1,
    image: { type: 'jpeg', quality: 0.98 },
    html2canvas: { scale: 2, useCORS: true },
    jsPDF: { unit: 'in', format: 'letter', orientation: 'portrait' }
};

// Button Click Handlers for PDF Generation
function downloadReport() {
    // Target the specific box containing the rendered HTML
    const element = document.getElementById('reportBox');
    
    // Set the filename and trigger the download
    const opt = { ...pdfOptions, filename: 'AI_Research_Report.pdf' };
    html2pdf().set(opt).from(element).save();
}

function downloadCritique() {
    // Target the specific box containing the rendered HTML
    const element = document.getElementById('critiqueBox');
    
    // Set the filename and trigger the download
    const opt = { ...pdfOptions, filename: 'AI_Critique_Report.pdf' };
    html2pdf().set(opt).from(element).save();
}

async function startResearch() {
    const topicInput = document.getElementById("topicInput");
    const runBtn = document.getElementById("runBtn");
    const loader = document.getElementById("loader");
    const resultsPanel = document.getElementById("resultsPanel");
    const statusText = document.getElementById("statusText");

    const topic = topicInput.value.trim();
    if (!topic) {
        alert("Please submit a specific analytical research request.");
        return;
    }

    // Lock UI and show initial state
    runBtn.disabled = true;
    loader.classList.remove("hidden");
    resultsPanel.classList.add("hidden");
    
    // Hide download buttons on new run
    document.getElementById("downloadReportBtn").classList.add("hidden");
    document.getElementById("downloadCritiqueBtn").classList.add("hidden");

    // Dynamic timeline feedback mock
    const stages = [
        "Deploying Search Agent to scan live digital signals...",
        "Parser Agent extracting clean document matrices...",
        "Writer Chain formulating multi-point intelligence report..."
    ];
    
    let stageIdx = 0;
    statusText.innerText = stages[stageIdx];
    const statusInterval = setInterval(() => {
        if (stageIdx < stages.length - 1) {
            stageIdx++;
            statusText.innerText = stages[stageIdx];
        }
    }, 4500);

    try {
        // --- STAGE 1: DRAFT THE REPORT ---
        const draftResponse = await fetch("/api/draft", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ topic: topic })
        });

        if (!draftResponse.ok) throw new Error(`Draft error: ${draftResponse.statusText}`);
        const draftData = await draftResponse.json();

        // Show the download button
        document.getElementById("downloadReportBtn").classList.remove("hidden");

        // Render the HTML using Marked.js
        document.getElementById("reportBox").innerHTML = marked.parse(draftData.report || "No analysis compiled.");
        
        // Handle telemetry rendering (fixes [object Object] issue)
        document.getElementById("scrapedBox").innerText = draftData.scraped_content || "No secondary textual components extracted.";
        const searchData = draftData.search_result;
        document.getElementById("searchBox").innerText = typeof searchData === 'object' 
            ? JSON.stringify(searchData, null, 2) 
            : searchData || "No foundational logs.";
        
        // Put a temporary placeholder in the critique box
        document.getElementById("critiqueBox").innerHTML = "<p style='color: var(--text-muted); font-style: italic;'>Critic Agent is currently vetting this draft...</p>";
        
        // Reveal the UI (Loader stays spinning at the top)
        resultsPanel.classList.remove("hidden");

        // --- STAGE 2: GET CRITIQUE ---
        statusText.innerText = "Vetting final draft against Critic agent parameters...";
        
        const critiqueResponse = await fetch("/api/critique", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ report: draftData.report })
        });

        if (!critiqueResponse.ok) throw new Error(`Critique error: ${critiqueResponse.statusText}`);
        const critiqueData = await critiqueResponse.json();

        // Show the download button
        document.getElementById("downloadCritiqueBtn").classList.remove("hidden");

        // Update the critique box with the final result
        document.getElementById("critiqueBox").innerHTML = marked.parse(critiqueData.critique || "Critique failed to evaluate.");

    } catch (error) {
        console.error(error);
        alert(`Pipeline failed: ${error.message}`);
    } finally {
        // Only hide the loader when BOTH stages are done (or if it fails)
        clearInterval(statusInterval);
        loader.classList.add("hidden");
        runBtn.disabled = false;
    }
}