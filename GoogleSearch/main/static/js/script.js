
document.addEventListener("DOMContentLoaded", function () {
    const micBtn = document.getElementById("micBtn");
    const searchInput = document.getElementById("searchInput");

    const SpeechRecognition =
        window.SpeechRecognition || window.webkitSpeechRecognition;

    if (!SpeechRecognition) {
        alert("Speech recognition is not supported in this browser.");
        return;
    }

    const recognition = new SpeechRecognition();
    recognition.lang = "en-US";
    recognition.continuous = false;
    recognition.interimResults = false;

    micBtn.addEventListener("click", function () {
        console.log("Mic clicked");
        recognition.start();
    });

    recognition.onstart = function () {
        console.log("Recognition started");
    };

    recognition.onresult = function (event) {
        console.log("Result received:", event);
        const text = event.results[0][0].transcript;
        searchInput.value = text;
        console.log("Input updated:", text);
    };

    recognition.onerror = function (event) {
        console.error("Speech recognition error:", event.error);
        alert("Speech error: " + event.error);
    };

    recognition.onend = function () {
        console.log("Recognition ended");
    };
});
