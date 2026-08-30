const audio = document.getElementById("audio");
const playButton = document.getElementById("play");

playButton.addEventListener("click", function () {
    if (audio.paused) {
        audio.play();
        playButton.textContent = "⏸";
    } else {
        audio.pause();
        playButton.textContent = "▶";
    }
});

audio.addEventListener("ended", function () {
    playButton.textContent = "▶";
});