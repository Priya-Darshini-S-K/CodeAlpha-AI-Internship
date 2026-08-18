async function translateText() {

    const inputText = document.getElementById("inputText").value.trim();

    const sourceLanguage =
        document.getElementById("sourceLanguage").value;

    const targetLanguage =
        document.getElementById("targetLanguage").value;

    const outputText =
        document.getElementById("outputText");

    const status =
        document.getElementById("status");


    // Check input
    if (inputText === "") {

        status.textContent = "Please enter some text.";

        outputText.value = "";

        return;
    }


    // Check same language
    if (sourceLanguage === targetLanguage) {

        outputText.value = inputText;

        status.textContent = "Source and target languages are the same.";

        return;
    }


    status.textContent = "Translating...";


    try {

        const url =
            `https://api.mymemory.translated.net/get?q=${encodeURIComponent(inputText)}&langpair=${sourceLanguage}|${targetLanguage}`;


        const response = await fetch(url);


        if (!response.ok) {
            throw new Error("Translation request failed.");
        }


        const data = await response.json();


        if (
            data.responseData &&
            data.responseData.translatedText
        ) {

            outputText.value =
                data.responseData.translatedText;

            status.textContent =
                "Translation completed successfully.";

        } else {

            throw new Error("Translation not available.");

        }

    } catch (error) {

        console.error(error);

        outputText.value = "";

        status.textContent =
            "Unable to translate. Please try again.";

    }
}


function copyText() {

    const outputText =
        document.getElementById("outputText");

    const status =
        document.getElementById("status");


    if (outputText.value.trim() === "") {

        status.textContent =
            "There is no translation to copy.";

        return;
    }


    navigator.clipboard.writeText(outputText.value)
        .then(() => {

            status.textContent =
                "Translation copied successfully.";

        })
        .catch(() => {

            status.textContent =
                "Unable to copy translation.";

        });
}