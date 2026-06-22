document.getElementById('synthesize-button').addEventListener('click', async () => {
    const userInput = document.getElementById('user-input').value;
    const intensity = document.getElementById('intensity-select').value;
    const scentOutputDiv = document.getElementById('scent-output');
    const fullScentOutputDiv = document.getElementById('full-scent-output');

    scentOutputDiv.innerHTML = '<p>Synthesizing...</p>';
    fullScentOutputDiv.innerHTML = '<p></p>';

    try {
        const response = await fetch('/synthesize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                text: userInput,
                intensity: intensity
            })
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        scentOutputDiv.innerHTML = `<p>${data.scent_description}</p>`;
        fullScentOutputDiv.innerHTML = `<p>${data.full_output}</p>`;

    } catch (error) {
        console.error('Error synthesizing scent:', error);
        scentOutputDiv.innerHTML = '<p>Error generating scent. Please try again.</p>';
        fullScentOutputDiv.innerHTML = '<p></p>';
    }
});
