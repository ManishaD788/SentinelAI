const BASE_URL = "https://sentinelai-a5g6.onrender.com";

export async function analyzePrompt(prompt) {
    const response = await fetch(`${BASE_URL}/prompt`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            text: prompt,
        }),
    });

    return await response.json();
}

export async function analyzeURL(url) {
    const response = await fetch(`${BASE_URL}/phishing`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            url: url,
        }),
    });

    return await response.json();
}